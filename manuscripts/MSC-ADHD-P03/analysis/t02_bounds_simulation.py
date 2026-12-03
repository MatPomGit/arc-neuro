"""Synthetic diagnostic only; not a power calculation or participant data."""
import numpy as np

rng = np.random.default_rng(20261203)

def gen(n, mode):
    u = rng.beta(2, 3, n)
    a = np.clip(.7*u + .3*rng.beta(2, 5, n), 0, 1)
    b = np.clip(.7*u + .3*rng.beta(3, 3, n), 0, 1)
    a[rng.random(n) < .08] = 1
    b[rng.random(n) < .05] = 1
    l, h, j, k = a.copy(), a.copy(), b.copy(), b.copy()
    if mode != 'complete':
        pa = .15 if mode == 'mcar' else .05 + .45*a
        pb = .15 if mode == 'mcar' else .05 + .30*b
        ma, mb = rng.random(n) < pa, rng.random(n) < pb
        l[ma], h[ma], j[mb], k[mb] = 0, 1, 0, 1
    return a-b, l-k, h-j

def main():
    for mode in ('complete', 'mcar', 'informative'):
        d, _, _ = gen(1000000, mode)
        truth = d.mean()
        for n in (24, 60, 120):
            covered, sampleok, widths = 0, 0, []
            for _ in range(500):
                d, l, u = gen(n, mode)
                idx = rng.integers(0, n, (499, n))
                lo = np.quantile(l[idx].mean(1), .025)
                hi = np.quantile(u[idx].mean(1), .975)
                covered += lo <= truth <= hi
                sampleok += l.mean()-1e-12 <= d.mean() <= u.mean()+1e-12
                widths.append(hi-lo)
            print(mode, n, 'truth', round(truth, 5), 'coverage', covered/500,
                  'sample_bounds', sampleok, 'width', round(np.mean(widths), 4))
    # Conservative simultaneous one-sided Hoeffding margins, normalized tau=1.
    for n in (24, 60, 120):
        print('Hoeffding margin', n, np.sqrt(2*np.log(40)/n))

if __name__ == '__main__':
    main()
