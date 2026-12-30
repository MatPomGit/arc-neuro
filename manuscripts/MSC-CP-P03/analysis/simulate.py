"""Paired finite-horizon perturbations under a fixed physical scale."""
import numpy as np
from scipy.optimize import linear_sum_assignment


def matrix(r, delay):
    m = np.zeros((2*(delay+1), 2*(delay+1)))
    m[:2, :2] = .5*np.eye(2)
    m[0, 2*delay+1] += .25*np.exp(r)
    m[1, 2*delay] += .25*np.exp(-r)
    m[2:, :-2] = np.eye(2*delay)
    return m


def gain(r, delay, horizon=30):
    m = matrix(r, delay)
    b = np.eye(len(m))[:, :2]
    return float(max(np.linalg.norm((np.linalg.matrix_power(m, t)@b)[:2], 2)
                     for t in range(horizon+1)))


def rollout(r, delay, impulse, noise, nonlinear=False, asymmetry=0.):
    history = np.zeros((delay+1, 2))
    history[0] = impulse
    states = [impulse.copy()]
    c = .25*np.exp([r, -r])
    for u in noise:
        old = history[0]
        delayed = history[-1, ::-1]
        if nonlinear:
            damping = .5+np.sign(old)*asymmetry/2
            new = (1-damping)*old+c*np.tanh(delayed)+u
        else:
            new = .5*old+c*delayed+u
        history[1:] = history[:-1].copy()
        history[0] = new
        states.append(new)
    return np.asarray(states)


def endpoints(states):
    excess = np.max(np.abs(states), axis=1) > .2
    return int(excess[21:31].sum() >= 8), int(excess[30])


def balanced_summary(values, summarize):
    result = summarize(values)
    candidate = result["candidate_final_n"]
    # A degenerate pilot cannot qualify the variance-based replication count.
    result["candidate_final_n"] = None if result["sd"] == 0 else 8*((candidate+7)//8)
    return result


def pilot(n, rng, summarize):
    if n % 8:
        raise ValueError("n must balance orientation, partner and sign")
    differences, endpoint, hits = [], [], [0, 0]
    for i in range(n):
        r = (1 if i%2 else -1)*np.log(4)
        impulse = np.zeros(2)
        impulse[(i//2)%2] = 1 if (i//4)%2 else -1
        noise = rng(3303, 3, 0, i, 0).normal(0, .025, (30, 2))
        a = endpoints(rollout(r, 1, impulse, noise))
        b = endpoints(rollout(0, 1, impulse, noise))
        differences.append(a[0]-b[0]); endpoint.append(a[1]-b[1])
        hits[0] += a[0]; hits[1] += b[0]
    checks = []
    for d in (0, 1, 3, 6):
        base = np.linalg.eigvals(matrix(0, d))
        for r in (-np.log(4), -np.log(2), np.log(2), np.log(4)):
            eig = np.linalg.eigvals(matrix(r, d))
            delta = np.abs(base[:, None]-eig)
            row, col = linear_sum_assignment(delta)
            checks.append(dict(delay=d,r=float(r),spectrum_error=float(delta[row,col].max()),
                               rho=float(np.abs(eig).max()),gain=gain(r,d)))
    return dict(configuration=dict(delay=1, amplitude=1, sigma=.025, H=30, delta=.2,
                                    balanced_orientation_sign_partner=True),
                contrast=balanced_summary(differences,summarize), secondary_endpoint=balanced_summary(endpoint,summarize),
                persistent_hits_asymmetric=hits[0], persistent_hits_symmetric=hits[1],
                spectral_checks=checks, failures=0,
                limitations=["Nominal risk cell only; source-specific sequential reproduction, "
                             "nonlinear sensitivity and remaining endpoints not qualified.",
                             "Zero pilot variance does not prove a zero population risk."])


def forys_control(alpha,beta):
    """Foryś (2018), eqs. (4)–(7), Proposition 3.1, p. 184."""
    A=C=.5; f=g=.25
    def step(state):
        x,y,previous=state
        nx=A*x+f*(alpha*previous+(1-alpha)*y)
        ny=C*y+g*(beta*x+(1-beta)*nx)
        return np.array([nx,ny,y])
    J=np.column_stack([step(e) for e in np.eye(3)])
    polynomial=np.array([1,-(A+C+(1-alpha)*(1-beta)*f*g),
                         A*C-(alpha*(1-beta)+beta*(1-alpha))*f*g,
                         -alpha*beta*f*g])
    return dict(alpha=alpha,beta=beta,rho=float(np.max(np.abs(np.linalg.eigvals(J)))),
                polynomial_error=float(np.max(np.abs(np.poly(J)-polynomial))))


def extended_endpoints(states):
    peak=np.max(np.abs(states),axis=1)
    excess=peak>.2
    hits=np.flatnonzero(np.convolve((~excess).astype(int),np.ones(5,dtype=int),mode="valid")==5)
    return np.array([int(excess[21:31].sum()>=8),int(excess[-1]),
                     np.maximum(peak-.2,0).sum(),hits[0] if len(hits) else 31,int(not len(hits))])


def sensitivity(n,rng,summarize):
    from itertools import product
    if n%8: raise ValueError("balanced allocation")
    rows=[]
    for cell,(mag,d,amp,sigma,nonlinear,asymmetry) in enumerate(
        list(product((np.log(2),np.log(4)),(0,1,3,6),(.5,1.),(0.,.025,.1),(False,),(0.,)))+
        list(product((np.log(4),),(0,1,3,6),(.5,1.),(0.,.025,.1),(True,),(-.2,0.,.2)))):
        a,b=[],[]
        for i in range(n):
            r=(1 if i%2 else -1)*mag
            impulse=np.zeros(2); impulse[(i//2)%2]=amp*(1 if (i//4)%2 else -1)
            noise=rng(3303,3,100+cell,i,0).normal(0,sigma,(30,2))
            a.append(extended_endpoints(rollout(r,d,impulse,noise,nonlinear,asymmetry)))
            b.append(extended_endpoints(rollout(0,d,impulse,noise,nonlinear,asymmetry)))
        a,b=np.array(a),np.array(b)
        row=dict(cell=100+cell,ratio=float(np.exp(mag)),delay=d,amp=amp,sigma=sigma,
                 nonlinear=nonlinear,asymmetry=asymmetry,
                 persistent=balanced_summary(a[:,0]-b[:,0],summarize),hits=[int(a[:,0].sum()),int(b[:,0].sum())],
                 endpoint=balanced_summary(a[:,1]-b[:,1],summarize),excess_area_mean_difference=float(np.mean(a[:,2]-b[:,2])),
                 restricted_return_index_mean_difference=float(np.mean(a[:,3]-b[:,3])),
                 no_return=balanced_summary(a[:,4]-b[:,4],summarize),
                 zero_event_upper_95=[float(1-.05**(1/n)) if x[:,0].sum()==0 else None for x in (a,b)])
        # Variance-based sample size is unqualified when no event occurs.
        if not any(row["hits"]):
            row["persistent"]["candidate_final_n"]=None
        rows.append(row)
    checks=[forys_control(a,b) for a,b in product((0.,.5,1.),repeat=2)]
    return dict(cells=rows,source_control=checks,n=n,source_gate=all(
        c["rho"]<1 and c["polynomial_error"]<1e-10 for c in checks),
        limitations=["Nonlinear cells not asserted to be isospectral; no final inference.",
                     "Zero-event intervals are one-sided binomial bounds per arm/cell, not simultaneous."])


def recovery_diagnostics(n,rng):
    """Directional local derivatives and rare-event bound for the fixed nominal cell."""
    from itertools import product
    from scipy.special import ndtr
    rows=[]
    for r,d,asym in product((-np.log(4),0.,np.log(4)),(0,1,3,6),(-.2,0.,.2)):
        comparison=matrix(r,d)
        comparison[:2,:2]+=(abs(asym)/2)*np.eye(2)
        rho=float(np.max(np.abs(np.linalg.eigvals(comparison))))
        for signs in product((-1,1),repeat=2):
            J=matrix(r,d)
            J[:2,:2]-=np.diag(np.array(signs)*asym/2)
            # Directional derivative in the prescribed orthant, including history.
            v=np.r_[np.array(signs)*np.array([.7,.4]),np.ones(2*d)*.3]
            eps=1e-6
            current=eps*v[:2]
            delayed=eps*v[2*d:2*d+2][::-1]
            actual=(.5-np.sign(current)*asym/2)*current+.25*np.exp([r,-r])*np.tanh(delayed)
            error=float(np.max(np.abs(actual/eps-(J@v)[:2])))
            rows.append(dict(r=float(r),delay=d,asymmetry=asym,signs=list(signs),
                             directional_error=error,local_rho=float(np.max(np.abs(np.linalg.eigvals(J)))),
                             comparison_rho=rho))
    bounds=[]
    for r in (-np.log(4),0.,np.log(4)):
        M=matrix(r,1);B=np.eye(4)[:,:2]
        for partner,sign in product((0,1),(-1,1)):
            state=B[:,partner]*sign
            covariance=np.zeros((4,4)); marginal=[]
            for t in range(1,31):
                state=M@state
                covariance=M@covariance@M.T+.025**2*(B@B.T)
                if t>=21:
                    sd=np.sqrt(np.diag(covariance)[:2])
                    p=ndtr((-.2-state[:2])/sd)+ndtr((state[:2]-.2)/sd)
                    marginal.append(float(min(1,p.sum())))
            bounds.append(dict(r=float(r),partner=partner,sign=sign,
                               bound=min(1.,sum(marginal)/8),marginal_upper=marginal))
    return dict(directional_cases=rows,maximum_error=max(r["directional_error"] for r in rows),
                maximum_comparison_rho=max(r["comparison_rho"] for r in rows),
                nominal_rare_event_bounds=bounds,
                symmetric_mean_bound=float(np.mean([r["bound"] for r in bounds if r["r"]==0])),
                asymmetric_mean_bound=float(np.mean([r["bound"] for r in bounds if r["r"]!=0])),
                explanation="Gaussian marginal union bound plus Markov count/8; no independence across time assumed.",
                limitation="Upper bounds are not risk estimates, and no new primary endpoint or final R is selected.")
