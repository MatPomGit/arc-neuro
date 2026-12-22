"""Finite synthetic selection counterexamples for recovery timing agreement.

No clinical/device data. Full-trace target is defined only for the designed
case in which every eligible episode has two potential observed times.
"""
from itertools import product
import json
import math
from fractions import Fraction
from replay import weighted_quantile


def bounds(blocks, e):
    """Each tuple is a feasible [lo, hi] absolute error interval.
    Equal participant mass, equal mass across all target episodes within person.
    """
    if not blocks or any(not b for b in blocks):
        raise ValueError("empty target cohort")
    if any(not (0 <= lo <= hi) for b in blocks for lo,hi in b):
        raise ValueError("invalid discrepancy interval")
    return {
        "median_ms": [weighted_quantile([[x[k] for x in b] for b in blocks],.5)
                      for k in (0,1)],
        "share_in_margin": [
            float(sum(Fraction(sum(x[k]<=e for x in b),len(b)) for b in blocks)/len(blocks))
            for k in (1,0)],
    }


def scenario(delayed, remove, n=20, episodes=25):
    """Both latent tracks observed, A entry=5000 ms, B entry=5000 or 6000.
    Up to two targeted losses per actor; all observed times have a valid
    confirmation two grid steps later, inside the common horizon.
    """
    truth=[1000]*delayed+[0]*(episodes-delayed)
    if remove=="delay":
        masked=set(range(2))
    elif remove=="stable":
        masked=set(range(delayed,delayed+2))
    elif remove=="none":
        masked=set()
    else:
        raise ValueError(remove)
    assert max(masked,default=-1)<episodes
    observed=[v for j,v in enumerate(truth) if j not in masked]
    # With A=5000 and a possible B in [1000,18000], max |B-A| is 13000.
    intervals=[(0,13000) if j in masked else (v,v) for j,v in enumerate(truth)]
    e=500
    truth_m=weighted_quantile([truth]*n,.5)
    observed_m=weighted_quantile([observed]*n,.5)
    share=lambda b:sum(v<=e for v in b)/len(b)
    return {
        "n_blocks": n,"episodes_per_context": n*episodes,
        "true_mobile_median_ms": truth_m, "observed_mobile_median_ms": observed_m,
        "full_trace_D_ms": truth_m,"complete_pair_D_ms":observed_m,
        "mobile_availability": len(observed)/episodes,
        "mobile_status_disagreement": 0.0,
        "true_mobile_share": share(truth),"complete_pair_mobile_share":share(observed),
        "full_trace_bounds": bounds([intervals]*n,e),
    }


def enumerate_masks(episodes=25,max_missing=5):
    """Enumerate all distinct count configurations, not probabilities.
    Replicating the same block composition preserves the weighted median.
    The control context has complete, zero differences throughout.
    """
    if not 0 <= max_missing < episodes:
        raise ValueError("invalid finite-grid missingness limit")
    summaries={}
    for m in range(max_missing+1):
        cases=hidden=exaggerated=false_agreement=median_ambiguous=0
        for delayed in range(episodes+1):
            truth=[1000]*delayed+[0]*(episodes-delayed)
            truth_m=weighted_quantile([truth],.5)
            truth_share=Fraction(episodes-delayed,episodes)
            for x in range(max(0,m-(episodes-delayed)),min(m,delayed)+1):
                observed=[1000]*(delayed-x)+[0]*(episodes-delayed-(m-x))
                bm=bounds([[(v,v) for v in observed]+[(0,13000)]*m],500)
                observed_m=weighted_quantile([observed],.5)
                observed_share=Fraction(sum(v<=500 for v in observed),len(observed))
                # Known truth must be inside the partial-identification interval.
                assert bm["median_ms"][0]<=truth_m<=bm["median_ms"][1]
                assert bm["share_in_margin"][0]<=float(truth_share)<=bm["share_in_margin"][1]
                cases+=1
                hidden+=int(truth_m==1000 and observed_m==0)
                exaggerated+=int(truth_m==0 and observed_m==1000)
                false_agreement+=int(observed_share>=Fraction(95,100)>truth_share)
                median_ambiguous+=int(bm["median_ms"][0]!=bm["median_ms"][1])
        summaries[str(m)]={"availability":(episodes-m)/episodes,
                           "count_configurations":cases,"hidden_median":hidden,
                           "exaggerated_median":exaggerated,
                           "false_margin_point_estimate":false_agreement,
                           "median_not_identified":median_ambiguous}
    return summaries


def tests():
    # Exhaustively verify monotonic endpoint bounds, including unequal block sizes.
    intervals=[[(0,1000),(0,0)],[(0,1000)],[(1000,1000),(0,1000),(0,0)]]
    e=500
    b=bounds(intervals,e)
    med=[];shares=[]
    for seq in product((0,1000),repeat=3):
        q=iter(seq)
        vals=[[next(q) if lo!=hi else lo for lo,hi in block] for block in intervals]
        med.append(weighted_quantile(vals,.5))
        shares.append(float(sum(Fraction(sum(v<=e for v in block),len(block)) for block in vals)/len(vals)))
    assert b["median_ms"]==[min(med),max(med)]
    assert b["share_in_margin"]==[min(shares),max(shares)]
    masked=scenario(13,"delay")
    assert masked["mobile_availability"]==.92 and masked["complete_pair_D_ms"]==0
    assert masked["full_trace_D_ms"]==1000
    assert masked["full_trace_bounds"]["median_ms"]==[0,1000]
    rare=scenario(2,"delay")
    assert rare["complete_pair_mobile_share"]==1 and rare["true_mobile_share"]==.92
    assert rare["full_trace_bounds"]["share_in_margin"]==[.92,1.0]
    assert scenario(13,"stable")["full_trace_bounds"]["median_ms"]==[1000,1000]
    grid=enumerate_masks()
    assert grid["0"]["count_configurations"]==26
    assert grid["0"]["hidden_median"]==grid["0"]["exaggerated_median"]==0
    assert grid["2"]["hidden_median"]>0 and grid["2"]["false_margin_point_estimate"]>0
    assert all(v["count_configurations"]==(int(k)+1)*(26-int(k)) for k,v in grid.items())
    assert sum(v["count_configurations"] for v in grid.values())==476


def main():
    tests()
    n_hoeff=math.ceil(math.log(40)/(2*.05**2))
    n_exact=math.ceil(math.log(.05)/math.log(.95))
    report={"definition":"synthetic full trace: all target times observed absent masking",
            "counterexamples":{
                "complete":scenario(13,"none"),
                "mask_delayed":scenario(13,"delay"),
                "mask_stable":scenario(13,"stable"),
                "rare_masked_disagreement":scenario(2,"delay")},
            "finite_mask_grid":enumerate_masks(),
            "engineering_binary_all_success_example":{
                "hoeffding_two_sided_fractional_mean_n_at_all_success":n_hoeff,
                "exact_one_sided_binary_all_success_n":n_exact,
                "lower_exact_at_n":.05**(1/n_exact),
                "lower_exact_at_n_minus_1":.05**(1/(n_exact-1)),
                "note":"Different estimand: every planned episode in independent block succeeds; not replacement for fractional participant mean or a recommended human sample size."}}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
