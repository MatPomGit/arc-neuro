"""Counterfactual policy rollout with shared exogenous random numbers."""
import numpy as np
from scipy.special import expit

FAMILIES = {"transfer": (.16, 0), "substitution": (0, .04), "lost_practice": (0, 0),
            "mixture": (.16, .04), "selection": (0, 0)}
POLICIES = ("never", "always", "random", "stress")


def draws(cell, replica, rng):
    process = rng(3303, 4, cell, replica, 0)
    obs = rng(3303, 4, cell, replica, 1)
    test = rng(3303, 4, cell, replica, 4)
    return process.beta(3,3), process.gamma(2,.5,40), obs.random((3,40)), test.gamma(2,.5), test.random()


def rollout(family, policy, exog):
    s, z, uniforms, probe, test_uniform = exog
    tau, kappa = FAMILIES[family]
    states, uses, successes = [s], [], []
    for j in range(len(z)):
        available = {"never": False, "always": True, "random": uniforms[0,j]<.5,
                     "stress": z[j]>=1}[policy]
        a = int(available and uniforms[1,j] < expit(-.5+z[j]-1.5*s))
        p0 = expit(-.5+3*s-z[j])
        y = int(uniforms[2,j] < expit(-.5+3*s-z[j]+a))
        y0 = int(uniforms[2,j] < p0)
        if family == "selection":
            s = np.clip(.98*s+.08*y0*(1-s),0,1)
        else:
            s = np.clip(.98*s+.08*(1-a)*y*(1-s)+tau*a*y*(1-s)-kappa*a*s,0,1)
        states.append(s); uses.append(a); successes.append(y)
    p = expit(-.5+3*s-probe)
    return dict(probability=float(p), success=int(test_uniform<p), states=np.asarray(states),
                uptake=float(np.mean(uses)), immediate=float(np.mean(successes)))


def pilot(n, rng, summarize):
    cells = {}
    for cell,family in enumerate(FAMILIES):
        contrasts = {p: [] for p in POLICIES[1:]}
        secondary = {p: [] for p in POLICIES[1:]}
        max_null = 0.
        for i in range(n):
            exog = draws(cell,i,rng)
            ref = rollout(family,"never",exog)
            for policy in POLICIES[1:]:
                row = rollout(family,policy,exog)
                contrasts[policy].append(row["probability"]-ref["probability"])
                secondary[policy].append([row["success"]-ref["success"],
                                          row["immediate"]-ref["immediate"],
                                          row["uptake"],row["states"][-1]-ref["states"][-1]])
                if family == "selection":
                    max_null = max(max_null,float(np.max(np.abs(row["states"]-ref["states"]))))
        cells[family] = dict(contrasts={p:summarize(v) for p,v in contrasts.items()},
                             secondary_mean={p:dict(zip(("success_difference","immediate_difference",
                                                        "uptake","latent_difference"),
                                                        np.mean(v,axis=0).tolist()))
                                             for p,v in secondary.items()},
                             max_structural_null_error=max_null if family=="selection" else None)
    return dict(configuration=dict(episodes=40, probe="independent gamma(2,.5)",
                                   families=FAMILIES, policies=POLICIES),
                cells=cells, failures=0,
                limitations=["Nominal parameter sets only; heterogeneity, delayed probe, observation-based "
                             "family recovery and sensitivity grid not qualified."])


def batch_exog(n,length,root,cell,rng):
    rows=[]
    for i in range(n):
        p=rng(root,4,cell,i,0); o=rng(root,4,cell,i,1); t=rng(root,4,cell,i,4)
        rows.append((p.beta(3,3),p.gamma(2,.5,length+10),o.random((3,length+10)),
                     t.gamma(2,.5,2),t.random(2),p.normal()))
    return tuple(np.stack(a) for a in zip(*rows))


def batch_rollout(family,policy,exog,length=40,omega=1.,alpha=.08,tau=None,kappa=None,
                  phi=.02,eta_s=1.5,heterogeneity=0.,return_observed=False):
    s,z,uniforms,probes,test_u,latent=exog
    s=s.copy()
    tau0,kappa0=FAMILIES[family]
    tau=tau0 if tau is None else tau
    kappa=kappa0 if kappa is None else kappa
    latent=heterogeneity*latent
    use=[]; success=[]
    for j in range(length+10):
        available={"never":False,"always":True,"random":uniforms[:,0,j]<.5,
                   "stress":z[:,j]>=1}[policy] if j<length else False
        a=np.asarray(available & (uniforms[:,1,j]<expit(-.5+z[:,j]-eta_s*s+latent)),dtype=int)
        logit=-.5+3*s-z[:,j]-latent
        y=(uniforms[:,2,j]<expit(logit+omega*a)).astype(int)
        y0=(uniforms[:,2,j]<expit(logit)).astype(int)
        s=np.clip((1-phi)*s+(alpha*y0*(1-s) if family=="selection" else
            alpha*(1-a)*y*(1-s)+tau*a*y*(1-s)-kappa*a*s),0,1)
        if j<length:
            use.append(a); success.append(y)
        if j==length-1:
            p=expit(-.5+3*s-probes[:,0]-latent)
            immediate_state=s.copy()
    delayed=expit(-.5+3*s-probes[:,1]-latent)
    use,success=np.array(use).T,np.array(success).T
    # Only observables, never latent skill, susceptibility, or conditional probabilities.
    features=np.column_stack([z[:,:length].mean(axis=1),use.mean(axis=1),success.mean(axis=1),
        use[:,:length//2].mean(axis=1),use[:,length//2:].mean(axis=1),
        success[:,:length//2].mean(axis=1),success[:,length//2:].mean(axis=1),
        probes[:,0],(test_u[:,0]<p).astype(int)])
    result=dict(p=p,delayed=delayed,features=features,state=immediate_state,delayed_state=s)
    if return_observed:
        # Logs of the observed arm only: stress, uptake and realized success.
        result["events"]=np.stack((z[:,:length],use,success),axis=-1)
        result["probe"]=np.column_stack((probes[:,0],(test_u[:,0]<p).astype(int)))
    return result


def sensitivity(n,rng,summarize):
    rows=[]
    defaults=dict(length=40,omega=1.,alpha=.08,phi=.02,eta_s=1.5,heterogeneity=0.)
    ranges=dict(length=[20,40,80],omega=[0,.5,1,2],alpha=[0,.04,.08,.16],
                tau=[0,.04,.08,.16],kappa=[0,.02,.04,.08],phi=[0,.02,.05],
                eta_s=[0,1.5,3],heterogeneity=[0,.5])
    for family,(tau,kappa) in FAMILIES.items():
        base=dict(defaults,tau=tau,kappa=kappa)
        scenarios=[("base",base)]
        for field,levels in ranges.items():
            for value in levels:
                if value!=base[field]:
                    scenarios.append((field,dict(base,**{field:value})))
        if family=="mixture":
            for t in ranges["tau"]:
                for k in ranges["kappa"]:
                    if t!=tau and k!=kappa:
                        scenarios.append(("tau_x_kappa",dict(base,tau=t,kappa=k)))
            for eta in ranges["eta_s"]:
                for omega in ranges["omega"]:
                    if eta!=base["eta_s"] and omega!=base["omega"]:
                        scenarios.append(("eta_s_x_omega",dict(base,eta_s=eta,omega=omega)))
        for name,params in scenarios:
            cell=100+len(rows)
            x=batch_exog(n,params["length"],3303,cell,rng)
            a=batch_rollout(family,"always",x,**params)
            b=batch_rollout(family,"never",x,**params)
            rows.append(dict(family=family,scenario=name,cell=cell,params=params,
                             immediate=summarize(a["p"]-b["p"]),
                             delayed=summarize(a["delayed"]-b["delayed"]),
                             max_state_difference=float(np.max(np.abs(a["state"]-b["state"])))))
    # Mechanism classification on one observed rollout per individual (random availability),
    # development-fitted standardized nearest-centroid benchmark, independent pilot cells.
    X=[]; Y=[]; Xt=[]; Yt=[]
    for j,family in enumerate(FAMILIES):
        for root,cell,size,dest,labels in ((2202,500+j,1000,X,Y),(3303,600+j,n,Xt,Yt)):
            exog=batch_exog(size,40,root,cell,rng)
            dest.append(batch_rollout(family,"random",exog)["features"])
            labels.extend([j]*size)
    X,Y,Xt,Yt=np.concatenate(X),np.array(Y),np.concatenate(Xt),np.array(Yt)
    mu=X.mean(axis=0); sd=X.std(axis=0); sd[sd==0]=1
    centroids=np.stack([((X[Y==j]-mu)/sd).mean(axis=0) for j in range(len(FAMILIES))])
    pred=np.argmin(np.sum((((Xt-mu)/sd)[:,None,:]-centroids)**2,axis=2),axis=1)
    confusion=np.zeros((len(FAMILIES),len(FAMILIES)),int)
    np.add.at(confusion,(Yt,pred),1)
    return dict(cells=rows,classification=dict(families=list(FAMILIES),confusion=confusion.tolist(),
          accuracy=float(np.mean(pred==Yt)),chance=.2,train_per_family=1000,test_per_family=n,
          method="nearest centroid; one random-availability observed rollout, nine summary features",
          feature_exclusions="latent skill, susceptibility, conditional probabilities, unobserved policies"),
          limitations=["Heterogeneity SD .5 is an engineering choice, not a population estimate.",
                       "Interaction grids evaluated in mixture family only; missingness not evaluated.",
                       "Classifier is exploratory and not a likelihood-based parameter recovery method."])


def observed_features(row,exog,root,cell,rng,missing="none"):
    """Mask observed summaries without using latent skill or conditional success."""
    x=row["features"].copy()
    # Hide the probe outcome and training summaries independently; MNAR depends
    # on the underlying binary observed probe outcome before it goes missing.
    masks=[]
    for i in range(len(x)):
        random=rng(root,4,cell,i,7)
        probability={"none":0.,"mcar10":.1,"mcar30":.3,"mnar":.1+.4*(1-x[i,-1])}[missing]
        masks.append(random.random(x.shape[1])<probability)
    mask=np.array(masks)
    # NaN is a missing observable; imputation learned on development data only.
    x[mask]=np.nan
    return x,mask


def nearest_fit_predict(X,Y,Xt,M,Mt):
    mean=np.nanmean(X,axis=0)
    mean=np.where(np.isfinite(mean),mean,0)
    X=np.where(np.isnan(X),mean,X);Xt=np.where(np.isnan(Xt),mean,Xt)
    X=np.column_stack((X,M));Xt=np.column_stack((Xt,Mt))
    mu=X.mean(0);sd=X.std(0);sd[sd==0]=1
    cent=np.stack([((X[Y==j]-mu)/sd).mean(0) for j in range(len(FAMILIES))])
    return np.argmin(np.sum((((Xt-mu)/sd)[:,None,:]-cent)**2,axis=2),axis=1)


def recovery_diagnostics(n,rng):
    """Independent observed-only benchmarks, individual and randomized cohorts."""
    results=[]
    for scenario,missing in enumerate(("none","mcar10","mcar30","mnar")):
        data=[]
        for root,size,offset in ((2202,1000,700),(3303,n,800)):
            X=[];M=[];Y=[]
            for j,family in enumerate(FAMILIES):
                cell=offset+10*scenario+j
                exog=batch_exog(size,40,root,cell,rng)
                row=batch_rollout(family,"random",exog)
                features,mask=observed_features(row,exog,root,cell,rng,missing)
                X.append(features);M.append(mask);Y.extend([j]*size)
            data.append((np.concatenate(X),np.concatenate(M),np.array(Y)))
        X,M,Y=data[0];Xt,Mt,Yt=data[1]
        pred=nearest_fit_predict(X,Y,Xt,M,Mt);conf=np.zeros((5,5),int);np.add.at(conf,(Yt,pred),1)
        results.append(dict(scenario=missing,accuracy=float(np.mean(pred==Yt)),confusion=conf.tolist(),
                            actual_missing=float(Mt.mean()),n_per_family=n))
    # Cohort benchmark: disjoint synthetic individuals, randomized policy arms.
    # Observable summaries (including actual Bernoulli probe), never paired latent states.
    groups=[]
    for root,cohorts,offset in ((2202,100,900),(3303,n,1000)):
        X=[]; Y=[]
        for j,family in enumerate(FAMILIES):
            arm_features=[]
            for arm,policy in enumerate(("never","always")):
                exog=batch_exog(cohorts*20,40,root,offset+2*j+arm,rng)
                f=batch_rollout(family,policy,exog)["features"].reshape(cohorts,20,9)
                arm_features.append(f.mean(axis=1))
            X.append(np.column_stack([*arm_features,arm_features[1]-arm_features[0]]))
            Y.extend([j]*cohorts)
        groups.append((np.concatenate(X),np.array(Y)))
    X,Y=groups[0];Xt,Yt=groups[1]
    pred=nearest_fit_predict(X,Y,Xt,np.zeros_like(X),np.zeros_like(Xt))
    conf=np.zeros((5,5),int);np.add.at(conf,(Yt,pred),1)
    return dict(individual=results,cohort=dict(n_per_family=n,development_per_family=100,
                 individuals_per_arm=20,accuracy=float(np.mean(pred==Yt)),confusion=conf.tolist()),
                chance=.2,limitations=["Missingness operates on summary features, not a fully modeled event-level mechanism.",
                  "Randomized cohorts have 40 persons each; accuracy is not directly comparable to individual accuracy.",
                  "Nearest-centroid benchmark does not establish latent parameter identification."])
