"""Planning only: school clustering, consent and paired-form pilot."""
from math import floor, sqrt, ceil
from scipy.stats import nct, t, norm


def main_power(schools, classes, consent, loss, rho, school_loss=0, delta=.25):
    if not (schools >= 2 and classes >= 1 and 0 < consent <= 1 and
            0 <= loss < 1 and 0 <= rho <= 1 and 0 <= school_loss < 1):
        raise ValueError('invalid design')
    active = floor(schools * (1-school_loss))
    enrolled = floor(24 * consent)
    n = floor((enrolled // 2) * (1-loss))
    if active < 2 or n < 2:
        return 0.0
    # T02 reference residual and total class-specific treatment slope variance.
    v = .9 * (1-.5**2)
    s2 = .2**2
    var = (2*v/n + s2*(1+(classes-1)*rho)) / (active*classes)
    df = 2*active-2
    c = t.ppf(.975, df)
    lam = abs(delta)/sqrt(2*var)
    return float(nct.sf(c, df, lam) + nct.cdf(-c, df, lam))


def minimum_schools(classes, consent, loss, rho, school_loss=0):
    for s in range(2, 501):
        if main_power(s, classes, consent, loss, rho, school_loss) >= .8:
            return s
    raise ValueError('no solution within 500 schools per stage')


def pilot_power(schools, classes, consent, loss, corr, icc):
    # Normal TOST approximation at true form difference zero, pooled SD=1.
    if not (schools >= 1 and classes >= 1 and 0 < consent <= 1 and
            0 <= loss < 1 and 0 <= corr < 1 and 0 <= icc < 1):
        raise ValueError('invalid pilot')
    m = floor(floor(24*consent)*(1-loss))
    if m < 2:
        return 0.0, 0
    # Conservative common school-level ICC of paired differences.
    n = schools*classes*m
    de = 1+(classes*m-1)*icc
    se = sqrt(2*(1-corr)*de/n)
    p = max(0., 2*norm.cdf(.2/se-norm.ppf(.95))-1)
    return float(p*p), n


def pilot_minimum(classes, consent, loss, corr, icc):
    for s in range(12, 501):
        p, n = pilot_power(s, classes, consent, loss, corr, icc)
        if p >= .8 and n >= 320:
            return s, n, p
    raise ValueError('no pilot solution')


SCENARIOS = [('optimistic', 2, .9, .1, 0., 0.),
             ('reference', 3, .75, .15, .2, .05),
             ('adverse', 4, .6, .25, .5, .1)]


def report():
    print('main,scenario,schools_per_stage,classes_invited_total,pupils_invited_total,power')
    for name, c, q, loss, rho, sl in SCENARIOS:
        s = minimum_schools(c, q, loss, rho, sl)
        print(f'main,{name},{s},{2*s*c},{2*s*c*24},{main_power(s,c,q,loss,rho,sl):.6f}')
    print('pilot,scenario,schools_per_stage,complete_per_stage,invited_total,joint_power')
    for name, corr, icc in [('optimistic', .7, .01), ('reference', .5, .03), ('adverse', .3, .05)]:
        s, n, p = pilot_minimum(2, .75, .15, corr, icc)
        print(f'pilot,{name},{s},{n},{2*s*2*24},{p:.6f}')


def self_test():
    assert abs(main_power(45,1,1,.15,0)-.800584) < 1e-6
    assert main_power(30,3,.75,.15,.5) < main_power(30,3,.75,.15,0)
    assert main_power(30,3,.6,.15,.2) < main_power(30,3,.9,.15,.2)
    assert main_power(30,3,.75,.25,.2) < main_power(30,3,.75,.1,.2)
    assert main_power(30,3,.75,.15,.2,.1) < main_power(30,3,.75,.15,.2,0)
    for _, c, q, l, rho, sl in SCENARIOS:
        s = minimum_schools(c,q,l,rho,sl)
        assert main_power(s,c,q,l,rho,sl) >= .8 > main_power(s-1,c,q,l,rho,sl)
    assert pilot_power(20,2,.75,.15,.5,.05)[0] < pilot_power(20,2,.75,.15,.5,.01)[0]
    for corr, icc in [(.7,.01),(.5,.03),(.3,.05)]:
        s,n,p = pilot_minimum(2,.75,.15,corr,icc)
        assert n >= 320 and p >= .8
        prev_p,prev_n = pilot_power(s-1,2,.75,.15,corr,icc)
        assert s == 12 or prev_p < .8 or prev_n < 320


if __name__ == '__main__':
    self_test()
    report()
