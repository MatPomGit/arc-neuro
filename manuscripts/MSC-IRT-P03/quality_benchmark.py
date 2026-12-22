"""Exploratory quality-aware IRT benchmark with independent synthetic calibration.

Run OPENBLAS_NUM_THREADS=1 python quality_benchmark.py.
No real participant or gaze data. Generative item parameters treated as known.
"""
import csv
import sys
import numpy as np
from scipy.special import expit, gammaln, logsumexp

SCENARIOS = {
    # corruption prevalence, count loading, true corrupt multiplier, missing rate, invert q
    "nominal": (.15, .65, 3., 0., False),
    "clean": (0., .65, 3., 0., False),
    "high_corruption": (.40, .65, 3., 0., False),
    "zero_loading": (.15, 0., 3., 0., False),
    "missing_mcar": (.15, .65, 3., .30, False),
    "inverted_quality": (.15, .65, 3., 0., True),
    "under_count": (.15, .65, .25, 0., False),
}
POLICIES = ("response", "response_time", "ungated", "hard", "gated", "oracle")
KAPPA = 4.


def nb_logpmf(count, mean):
    return (gammaln(count+KAPPA)-gammaln(KAPPA)-gammaln(count+1)
            +KAPPA*(np.log(KAPPA)-np.log(KAPPA+mean))
            +count*(np.log(mean)-np.log(KAPPA+mean)))


def log_mix(signal, noise, q):
    q=np.asarray(q,dtype=float)
    with np.errstate(divide="ignore"):
        return np.logaddexp(np.log(q)+signal, np.log1p(-q)+noise)


def calibration(seed, corruption):
    if corruption == 0:
        return np.ones(2)
    rng = np.random.default_rng(seed)
    clean = rng.random(6000)>=corruption
    flag = np.where(rng.random(6000)<.9, clean, ~clean)
    # Independent calibration using two flag strata and Laplace smoothing.
    return np.array([(clean[flag==f].sum()+1)/((flag==f).sum()+2) for f in (False,True)])


def generate(seed, scenario, n=240, length=20):
    corruption, loading, wrong_noise, missing, invert = SCENARIOS[scenario]
    rng = np.random.default_rng(seed)
    a = rng.uniform(.7,1.8,120)
    b = rng.uniform(-2.5,2.5,120)
    log_rate = rng.uniform(np.log(1.5),np.log(3.0),120)
    tau = rng.uniform(.6,1.2,120)
    order = rng.permutation(120)[:length]
    a,b,log_rate,tau = [x[order] for x in (a,b,log_rate,tau)]
    theta = rng.normal(size=n)
    speed = .4*theta+np.sqrt(.84)*rng.normal(size=n)
    h = rng.normal(size=n)
    y = rng.random((n,length))<expit(a*(theta[:,None]-b))
    logtime = tau-speed[:,None]+rng.normal(0,.5,(n,length))
    clean=rng.random((n,length))>=corruption
    flag=np.where(rng.random((n,length))<.9,clean,~clean)
    q_cal = calibration(seed+100000,corruption)
    q=q_cal[flag.astype(int)]
    if invert:
        q=1-q
    mean_clean=np.exp(log_rate+loading*theta[:,None]+.45*h[:,None]+logtime)
    mean_noise=wrong_noise*np.exp(log_rate+logtime)
    mu=np.where(clean,mean_clean,mean_noise)
    count=rng.negative_binomial(KAPPA,KAPPA/(KAPPA+mu))
    observed=rng.random((n,length))>=missing
    return a,b,log_rate,tau,theta,y,logtime,count,observed,clean,q,q_cal,loading


def infer(a,b,base,tau,y,logtime,count,observed,clean,q,loading,refine=1):
    n,length=y.shape
    grid=np.linspace(-4,4,32*refine+1)
    h=np.linspace(-4,4,24*refine+1)
    logprior_t=-.5*grid**2
    logprior_h=-.5*h**2
    logits=a[None,:]*(grid[:,None]-b[None,:])
    log_y=-np.logaddexp(0,-logits)
    log_not=-np.logaddexp(0,logits)
    resp=logprior_t[None,:]+y@log_y.T+(~y)@log_not.T
    speed_proxy=(tau[None,:]-logtime).mean(axis=1)
    # Exact likelihood of the sufficient mean after integrating stable speed.
    joint=resp-.5*(speed_proxy[:,None]-.4*grid[None,:])**2/(.84+.25/length)
    base_joint=joint[:,:,None]+logprior_h[None,None,:]
    terms={k:np.zeros((n,len(grid),len(h))) for k in POLICIES[2:]}
    for i in range(length):
        g=count[:,i,None,None]
        mu=np.exp(base[i]+logtime[:,i,None,None]+loading*grid[None,:,None]+.45*h[None,None,:])
        noise_mu=3*np.exp(base[i]+logtime[:,i,None,None])
        signal=nb_logpmf(g,mu)
        noise=nb_logpmf(g,noise_mu)
        avail=observed[:,i,None,None]
        qual=q[:,i,None,None]
        # All policies ignore unobserved counts, even if a stored placeholder is zero.
        terms["ungated"]+=np.where(avail,signal,0)
        terms["hard"]+=np.where(avail&(qual>=.5),signal,0)
        terms["gated"]+=np.where(avail,log_mix(signal,noise,qual),0)
        terms["oracle"]+=np.where(avail,log_mix(signal,noise,clean[:,i,None,None]),0)
    post={"response":resp, "response_time":joint}
    for k in terms:
        post[k]=logsumexp(base_joint+terms[k],axis=2)
    result={}
    for k,p in post.items():
        p=np.exp(p-logsumexp(p,axis=1,keepdims=True))
        assert np.allclose(p.sum(axis=1),1)
        cdf=p.cumsum(axis=1)
        result[k]=(p@grid,grid[(cdf>=.025).argmax(axis=1)],grid[(cdf>=.975).argmax(axis=1)])
    return result


def self_checks():
    k=np.arange(1000)
    for mean in (1.,8.,25.):
        assert abs(np.exp(nb_logpmf(k,mean)).sum()-1)<1e-12
    signal=nb_logpmf(k,4.)
    noise=nb_logpmf(k,12.)
    np.testing.assert_array_equal(log_mix(signal,noise,0.),noise)
    np.testing.assert_array_equal(log_mix(signal,noise,1.),signal)
    assert abs(np.exp(log_mix(signal,noise,.7)).sum()-1)<1e-12
    a,b,base,tau,theta,y,lt,g,obs,c,q,_,loading=generate(19,"nominal",n=8,length=20)
    old=infer(a,b,base,tau,y,lt,g,obs,c,q,loading)
    refined=infer(a,b,base,tau,y,lt,g,obs,c,q,loading,refine=2)
    delta=max(np.max(np.abs(old[k][0]-refined[k][0])) for k in POLICIES)
    assert delta<.03,delta
    null=infer(a,b,base,tau,y,lt,g,np.zeros_like(obs),c,q,loading)
    for k in POLICIES[2:]:
        np.testing.assert_allclose(null[k][0],null["response_time"][0],atol=1e-12)
    zero=infer(a,b,base,tau,y,lt,g,obs,c,q,0.)
    for k in POLICIES[2:]:
        np.testing.assert_allclose(zero[k][0],zero["response_time"][0],atol=1e-12)
    print(f"PASS NB normalization, mixture endpoints, all-missing, zero loading; max grid mean difference {delta:.8f}",file=sys.stderr)


def main():
    self_checks()
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["scenario","bank_seed","policy","n","items","corruption_fraction","observed_fraction",
                     "q_low_cal","q_high_cal","brier_observed","theta_rmse","bias","coverage95","interval_width",
                     "paired_delta_vs_ungated","paired_mc_se","paired_delta_vs_hard","paired_mc_se_vs_hard"])
    for scenario in SCENARIOS:
        for seed in range(20261222,20261225):
            a,b,base,tau,theta,y,lt,g,obs,c,q,q_cal,loading=generate(seed,scenario)
            result=infer(a,b,base,tau,y,lt,g,obs,c,q,loading)
            ref=(result["ungated"][0]-theta)**2
            r0=np.sqrt(ref.mean())
            hard_ref=(result["hard"][0]-theta)**2
            rh=np.sqrt(hard_ref.mean())
            for k,(estimate,lo,hi) in result.items():
                err=estimate-theta
                rmse=np.sqrt((err**2).mean())
                delta=rmse-r0
                paired=err**2/(2*rmse)-ref/(2*r0)
                paired_hard=err**2/(2*rmse)-hard_ref/(2*rh)
                data=[scenario,seed,k,len(theta),y.shape[1],1-c.mean(),obs.mean(),q_cal[0],q_cal[1],
                      ((q[obs]-c[obs])**2).mean(),rmse,err.mean(),((theta>=lo)&(theta<=hi)).mean(),
                      (hi-lo).mean(),delta,paired.std(ddof=1)/np.sqrt(len(theta)),rmse-rh,paired_hard.std(ddof=1)/np.sqrt(len(theta))]
                writer.writerow(data[:5]+[f"{v:.8f}" for v in data[5:]])


if __name__=="__main__":
    main()
