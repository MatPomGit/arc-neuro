"""Independent exploratory stress test of score-fidelity guard.

Run OPENBLAS_NUM_THREADS=1 python anchor_replication.py.
The guard thresholds are illustrative, fixed before running; no human data.
"""
import csv
import sys
import numpy as np
from scipy.special import expit
from calibration_benchmark import (
    fit, predict, choose_tau, quadrature, score_grid, posterior, METHODS,
)

# Predicted benefit in nats/item; tolerated deterioration on standardized trait scale.
MIN_GAIN = .002
MAX_RMSE_INCREASE = .02
MAX_ABS_BIAS_INCREASE = .05
SEEDS = tuple(range(91001, 91009))
SCENARIOS = {
    # nominal anchor fraction contaminated; sign pattern; imperfect 2D reference
    "clean": (0., "positive", False),
    "pos25": (.25, "positive", False),
    "pos50": (.5, "positive", False),
    "pos100": (1., "positive", False),
    "neg50": (.5, "negative", False),
    "neg100": (1., "negative", False),
    "balanced100": (1., "balanced", False),
    "ref_error_clean": (0., "positive", True),
    "ref_error_pos50": (.5, "positive", True),
}


def generate(seed, scenario):
    fraction,sign,ref_error=SCENARIOS[scenario]
    rng=np.random.default_rng(seed)
    a=rng.uniform(.7,1.8,80)
    b=rng.uniform(-2.5,2.5,80)
    anchor_order=rng.permutation(80)[:16]
    anchors=np.zeros(80,dtype=bool)
    anchors[anchor_order]=True
    order=np.array([rng.permutation(x) for x in np.argsort(b).reshape(4,20)])
    context=order[:,:5].ravel()
    target=order[:,5:10].ravel()
    ref_form=order[:,10:15].ravel()
    z=rng.normal(size=80)
    # Half of independent bank families have a difficulty-dependent shift.
    family="difficulty_related" if seed in SEEDS[4:] else "independent"
    if family=="difficulty_related":
        z=.6*(b-b.mean())/b.std()+.8*z
    delta=np.zeros(80)
    delta[~anchors]=.4*z[~anchors]
    contaminated=anchor_order[:round(16*fraction)]
    if sign=="positive":
        delta[contaminated]=.6
    elif sign=="negative":
        delta[contaminated]=-.6
    else:
        delta[contaminated[::2]]=.6
        delta[contaminated[1::2]]=-.6
    # Draw errors separately from responses and apply only to the fitted bank.
    perturb=np.random.default_rng(seed+300000)
    if ref_error:
        fitted_a=a*np.exp(perturb.normal(0,.1,80))
        fitted_b=b+perturb.normal(0,.2,80)
    else:
        fitted_a=a.copy()
        fitted_b=b.copy()

    def sample(offset,n):
        draw=np.random.default_rng(seed+offset)
        theta=draw.normal(size=n)
        y=(draw.random((n,80))<expit((theta[:,None]-b-delta)*a)).astype(float)
        return theta,y

    _,cal=sample(100000,100)
    theta,test=sample(200000,320)
    # Same latent persons, independent 2D response noise, disjoint third form.
    reference_rng=np.random.default_rng(seed+400000)
    reference=(reference_rng.random((len(theta),20))<
               expit((theta[:,None]-b[ref_form])*a[ref_form])).astype(float)
    return (family,a,b,fitted_a,fitted_b,anchors,context,target,ref_form,
            delta,cal,theta,test,reference)


def reference_score(y, a,b,form,nodes,logprior):
    logits=(nodes[:,None]-b[form])*a[form]
    weights,_=posterior(y,logits,logprior)
    return weights@nodes


def errors(score, truth):
    d=score-truth
    return np.sqrt(np.mean(d**2)), float(np.mean(d))


def is_harmful(rmse,bias,base_rmse,base_bias):
    return ((rmse-base_rmse)>MAX_RMSE_INCREASE or
            (abs(bias)-abs(base_bias))>MAX_ABS_BIAS_INCREASE)


def self_checks():
    s=generate(SEEDS[0],"pos50")
    _,a,b,aa,bb,anchors,context,target,ref_form,delta,cal,theta,test,ref=s
    assert len(set(context)|set(target)|set(ref_form))==60
    assert anchors.sum()==16 and np.count_nonzero(delta[anchors])==8
    negative=generate(SEEDS[0],"neg50")
    np.testing.assert_array_equal(delta[anchors],-negative[9][anchors])
    balanced=generate(SEEDS[0],"balanced100")
    assert balanced[9][anchors].sum()==0
    known=generate(SEEDS[0],"ref_error_clean")
    assert not np.array_equal(known[3],a) and not np.array_equal(known[4],b)
    np.testing.assert_array_equal(known[1],a)
    # Reference response generator does not receive XR scores or targets.
    np.testing.assert_array_equal(s[-1],negative[-1])
    nodes,lp=score_grid()
    base=reference_score(ref,aa,bb,ref_form,nodes,lp)
    changed=1-ref
    alternate=reference_score(changed,aa,bb,ref_form,nodes,lp)
    assert np.max(np.abs(base-alternate))>0
    # Guard computations: unchanged score is safe; worsened RMSE or absolute bias is flagged.
    assert not is_harmful(.4,-.01,.4,-.01)
    assert is_harmful(.43,0,.4,0)
    assert is_harmful(.4,-.06,.4,0)
    assert not is_harmful(.4,0,.4,-.06)
    print("PASS disjoint reference form, anchor sign/fraction, reference uncertainty,"
          " paired reference invariance across XR scenarios, guard boundaries",file=sys.stderr)


def main():
    self_checks()
    q,qlp=quadrature()
    nodes,lp=score_grid()
    w=csv.writer(sys.stdout,lineterminator="\n")
    w.writerow(["scenario","bank_seed","bank_family","n_cal","n_test","method","tau",
                "fallback","tuning_failures","bound_count","logloss","theta_rmse",
                "theta_bias","coverage95","pair_rmse","pair_bias","reference_rmse",
                "reference_bias","gain_vs_shared","rmse_change","abs_bias_change",
                "pair_rmse_change","pair_abs_bias_change","predictive_gain_gate",
                "truth_harm_gate","paired_harm_gate"])
    for seed in SEEDS:
        for scenario in SCENARIOS:
            (family,a,b,aa,bb,anchor,context,target,ref_form,truth,cal,theta,test,ref)=generate(seed,scenario)
            r=reference_score(ref,aa,bb,ref_form,nodes,lp)
            ref_rmse,ref_bias=errors(r,theta)
            tau,tune_fail=choose_tau(cal,aa,bb,anchor,context,target,q,qlp,nodes,lp)
            fits={"shared":(aa,bb,np.zeros_like(aa),0,0),
                  "oracle":(a,b,truth,0,0)}
            for k,reg,common in (("common",None,True),("unregularized",None,False),
                                  ("partial",tau,False)):
                delta,flag,bound=fit(cal,aa,bb,anchor,q,qlp,tau=reg,common=common)
                fits[k]=(aa,bb,delta,flag,bound)
            predictions={k:predict(test,v[0],v[1],v[2],context,target,nodes,lp)
                         for k,v in fits.items()}
            s_loss,s_score,*_=predictions["shared"]
            s_rmse,s_bias=errors(s_score,theta)
            s_pair_rmse,s_pair_bias=errors(s_score,r)
            for k in METHODS:
                loss,score,lo,hi,_=predictions[k]
                rmse,bias=errors(score,theta)
                pair_rmse,pair_bias=errors(score,r)
                gain=float((s_loss-loss).mean())
                _,_,_,flag,bound=fits[k]
                numbers=[loss.mean(),rmse,bias,((theta>=lo)&(theta<=hi)).mean(),
                         pair_rmse,pair_bias,ref_rmse,ref_bias,gain,rmse-s_rmse,
                         abs(bias)-abs(s_bias),pair_rmse-s_pair_rmse,
                         abs(pair_bias)-abs(s_pair_bias)]
                gates=[int(gain>=MIN_GAIN),
                       int(is_harmful(rmse,bias,s_rmse,s_bias)),
                       int(is_harmful(pair_rmse,pair_bias,s_pair_rmse,s_pair_bias))]
                w.writerow([scenario,seed,family,len(cal),len(theta),k,tau if k=="partial" else "",
                            flag,tune_fail if k=="partial" else 0,bound]+
                           [f"{v:.8f}" for v in numbers]+gates)


if __name__=="__main__":
    main()
