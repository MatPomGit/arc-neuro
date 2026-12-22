"""Finite synthetic audit checks; no empirical claims, coders or images."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


def posterior(prior, sensitivity, false_positive):
    numerator = prior * sensitivity
    denominator = numerator + (1 - prior) * false_positive
    return numerator / denominator if denominator else None


def audit_grid():
    """Equal-count configurations, not a probability distribution of studies."""
    priors = [F(x, 100) for x in (1, 5, 10, 25, 50)]
    sensitivities = [F(x, 100) for x in (50, 80, 90, 95)]
    false_positives = [F(x, 100) for x in (1, 5, 10, 25, 50)]
    threshold = F(4, 5)
    counts = []
    for prior in priors:
        results = Counter()
        for sensitivity, false_positive in product(sensitivities, false_positives):
            p = posterior(prior, sensitivity, false_positive)
            results['cases'] += 1
            naive = sensitivity >= threshold
            qualified = p >= threshold
            results['naive_support'] += naive
            results['posterior_support'] += qualified
            results['unsupported_naive'] += naive and not qualified
            results['missed_naive'] += qualified and not naive
            assert (p >= threshold) == (prior*sensitivity >= 4*(1-prior)*false_positive)
        counts.append({'prior': float(prior), **dict(results)})
    return counts


def interval_grid():
    """Illustrative bounded calibration uncertainty, not confidence intervals."""
    threshold = F(4, 5)
    results = Counter()
    for p,s,f in product((1,5,10,25,50),(50,80,90,95),(1,5,10,25,50)):
        p,s,f = (F(x,100) for x in (p,s,f))
        # Deliberately keep p>0, s>0; denominator is positive at all corners.
        pl,pu = max(F(1,1000),p-F(2,100)),min(F(1),p+F(2,100))
        sl,su = max(F(1,1000),s-F(5,100)),min(F(1),s+F(5,100))
        fl,fu = max(F(0),f-F(5,100)),min(F(1),f+F(5,100))
        lower,upper = posterior(pl,sl,fu),posterior(pu,su,fl)
        center = posterior(p,s,f)
        assert lower <= center <= upper
        corners = [posterior(a,b,c) for a,b,c in product((pl,pu),(sl,su),(fl,fu))]
        assert (lower,upper) == (min(corners),max(corners))
        label = 'supported' if lower>=threshold else 'refuted' if upper<threshold else 'unresolved'
        results[label] += 1
        results['center_supported'] += center>=threshold
        results['center_supported_but_unresolved'] += center>=threshold and label=='unresolved'
        results['center_refuted_but_unresolved'] += center<threshold and label=='unresolved'
    return dict(results)


def alpha(rows):
    """Nominal alpha: exclude units with fewer than two observed ratings."""
    margins = Counter()
    observed = F(0)
    for row in rows:
        counts = Counter(x for x in row if x is not None)
        m = sum(counts.values())
        if m < 2:
            continue
        margins.update(counts)
        observed += F(m*m - sum(v*v for v in counts.values()), m-1)
    n = sum(margins.values())
    if n < 2:
        return None
    expected = F(n*n - sum(v*v for v in margins.values()), n-1)
    return 1 - observed/expected if expected else None


def metrics(rows, key):
    if len(rows) != len(key) or not rows or any(len(r) != 4 for r in rows):
        raise ValueError('expected 4 planned ratings per fragment')
    n = len(rows)*4
    observed = sum(x is not None for r in rows for x in r)
    correct = sum(x == k for r,k in zip(rows,key) for x in r)
    a = alpha(rows)
    return {
        'alpha': float(a) if a is not None else None,
        'accuracy_all_planned': correct/n,
        'accuracy_available': correct/observed if observed else None,
        'coverage': observed/n,
        'pairable_units': sum(sum(x is not None for x in r)>=2 for r in rows),
    }


def agreement_grid():
    result = []
    for name, counts in [('balanced',(20,20,20,20,20)),('skewed',(60,20,10,5,5))]:
        key = [c for c,n in enumerate(counts) for _ in range(n)]
        for hard_count in (0,5,10,20,40):
            # Spread hard fragments throughout the 100-unit fixed corpus.
            hard = {i*len(key)//hard_count for i in range(hard_count)}
            rows = [[k,k,k,(k+1)%5 if i in hard else k] for i,k in enumerate(key)]
            permuted = [[(x+1)%5 for x in r] for r in rows]
            masked = [[None]*4 if i in hard else r for i,r in enumerate(rows)]
            for mode,data in [('reference',rows),('shared_permutation',permuted),('mask_hard',masked)]:
                result.append({'distribution':name,'hard_fragments':hard_count,'mode':mode,
                               **metrics(data,key)})
            assert alpha(rows)==alpha(permuted)
    return result


def main():
    report = {
        'scope':'synthetic finite stress tests; no human coders or empirical neuroimaging',
        'bayes_threshold':0.8,
        'bayes_grid':audit_grid(),
        'agreement_grid':agreement_grid(),
        'interval_grid':interval_grid(),
        'all_one_category':metrics([[0]*4 for _ in range(100)],[i//20 for i in range(100)]),
    }
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))


if __name__ == '__main__':
    main()
