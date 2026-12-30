"""Autonomous resource occupation, conservation controls and sparse learning."""
from pathlib import Path
import json
import platform
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
import scipy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
THRESHOLD = .9


def library(r, own, other):
    return np.array([np.ones_like(r),r,own,r*own,other,r*other,r*r,own*own]).T


def simulate(capacity, initial, reservoir, kind="closed", coefficients=None):
    capacity = np.asarray(capacity)
    weights = capacity/capacity.sum()
    n = len(capacity)
    kappa = np.linspace(.8,1.2,n) if kind=="heterogeneous" else np.ones(n)
    def rhs(t,y):
        r,s = y[0],y[1:]
        if coefficients is None:
            ds = kappa*r*(1-s)
            if kind=="nonextensive":
                ds *= capacity.mean()/capacity
        else:
            other = (s.sum()-s)/(n-1)
            ds = library(np.full(n,r),s,other)@coefficients
        dr = 0 if kind=="open" else -np.dot(weights,ds)
        return np.r_[dr,ds]
    events = []
    for i in range(n):
        def crossing(t,y,index=i):
            return y[index+1]-THRESHOLD
        crossing.direction = 1
        crossing.terminal = False
        events.append(crossing)
    solution=solve_ivp(rhs,(0,30),np.r_[reservoir,initial],
                       rtol=1e-8,atol=1e-10,dense_output=True,
                       max_step=.2,events=events)
    assert solution.success
    finish=np.array([x[0] if len(x) else np.nan for x in solution.t_events])
    y=solution.sol(np.linspace(0,30,151))
    aggregate=y[0]+weights@y[1:]
    finish_all=bool(np.isfinite(finish).all())
    spread=float(np.ptp(finish)/finish.max()) if finish_all else None
    return solution,dict(
        finish_times=[float(t) if np.isfinite(t) else None for t in finish],
        all_finish=finish_all,relative_finish_spread=spread,
        max_aggregate_drift=float(np.max(abs(aggregate-aggregate[0]))),
        initial_progress_spread=float(np.ptp(initial)),
        progress_spread_at_t5=float(np.ptp(solution.sol(5)[1:])),
        final_reservoir=float(y[0,-1]))


def deterministic():
    trials=[]
    for seed in range(12):
        rng=np.random.default_rng(seed)
        for n in [2,8]:
            capacity=rng.uniform(.2,2,n)
            for kind in ["closed","heterogeneous","nonextensive","open","insufficient"]:
                initial=np.zeros(n)
                reservoir=.6 if kind=="insufficient" else 1.5
                sol,metrics=simulate(capacity,initial,reservoir,kind)
                trials.append(dict(seed=seed,agents=n,condition=kind,**metrics))
            initial=np.linspace(0,.15,n)
            sol,metrics=simulate(capacity,initial,1.5)
            trials.append(dict(seed=seed,agents=n,condition="perturbed",**metrics))
            # The exact contraction solution for equal local kinetic constants.
            grid=np.linspace(0,5,1001)
            y=sol.sol(grid)
            expected=(initial[-1]-initial[0])*np.exp(
                -np.trapezoid(y[0],grid))
            assert abs(expected-(y[-1,-1]-y[1,-1]))<1e-6
    summary={}
    for n in [2,8]:
        for kind in ["closed","heterogeneous","nonextensive","open","insufficient","perturbed"]:
            rows=[r for r in trials if r["agents"]==n and r["condition"]==kind]
            gaps=[r["relative_finish_spread"] for r in rows if r["all_finish"]]
            summary[f"{kind}_{n}"]=dict(
                fraction_all_finish=float(np.mean([r["all_finish"] for r in rows])),
                mean_relative_finish_spread=float(np.mean(gaps)) if gaps else None,
                mean_progress_spread_at_t5=float(np.mean([r["progress_spread_at_t5"] for r in rows])),
                max_aggregate_drift=max(r["max_aggregate_drift"] for r in rows))
    assert summary["closed_2"]["mean_relative_finish_spread"]<1e-8
    assert summary["closed_8"]["mean_relative_finish_spread"]<1e-8
    assert summary["insufficient_2"]["fraction_all_finish"]==0
    return trials,summary


def stochastic():
    rng=np.random.default_rng(2468)
    rows=[]
    # Gillespie sampling of R + vacant site -> occupied site.
    for scale in [50,500,5000]:
        capacity=np.array([scale,2*scale])
        total=capacity.sum()
        for rep in range(100):
            occupied=np.zeros(2,dtype=int)
            reservoir=2*total
            t=0.
            finish=np.full(2,np.nan)
            while not np.isfinite(finish).all():
                vacant=capacity-occupied
                propensity=(reservoir/total)*vacant.sum()
                t+=rng.exponential(1/propensity)
                i=0 if rng.random()*vacant.sum()<vacant[0] else 1
                occupied[i]+=1
                reservoir-=1
                if np.isnan(finish[i]) and occupied[i]>=np.ceil(THRESHOLD*capacity[i]):
                    finish[i]=t
                assert reservoir+occupied.sum()==2*total
            rows.append(dict(scale=scale,rep=rep,spread=float(np.ptp(finish)/finish.max())))
    return {str(scale):dict(
        mean_relative_finish_spread=float(np.mean([r["spread"] for r in rows if r["scale"]==scale])),
        p95_relative_finish_spread=float(np.quantile([r["spread"] for r in rows if r["scale"]==scale],.95)))
        for scale in [50,500,5000]},rows


def learn():
    rng=np.random.default_rng(5678)
    design,targets=[],[]
    # Diverse initial states are essential to distinguish own and other progress.
    for _ in range(40):
        capacity=rng.uniform(.2,2,2)
        initial=rng.uniform(0,.4,2)
        reservoir=rng.uniform(1.2,2,1)[0]
        sol,_=simulate(capacity,initial,reservoir)
        grid=np.linspace(0,4,81)
        observed=sol.sol(grid)+rng.normal(0,.002,(3,len(grid)))
        for i in range(2):
            phi=library(observed[0],observed[i+1],observed[2-i])
            integrals=cumulative_trapezoid(phi,grid,axis=0,initial=0)
            for j in range(0,71,5):
                design.append(integrals[j+10]-integrals[j])
                targets.append(observed[i+1,j+10]-observed[i+1,j])
    x=np.array(design);target=np.array(targets)
    # Sequential thresholded least squares, fixed threshold, no test tuning.
    coef=np.linalg.lstsq(x,target,rcond=None)[0]
    for _ in range(10):
        keep=abs(coef)>=.02
        coef[:]=0
        coef[keep]=np.linalg.lstsq(x[:,keep],target,rcond=None)[0]
    tests=[]
    for n in [2,8]:
        for matched in [True,False]:
            for rep in range(20):
                capacity=rng.uniform(.2,2,n)
                initial=np.zeros(n) if matched else rng.uniform(0,.3,n)
                reservoir=rng.uniform(1.05,3)
                truth,tmetrics=simulate(capacity,initial,reservoir)
                learned,pmetrics=simulate(capacity,initial,reservoir,coefficients=coef)
                assert tmetrics["all_finish"] and pmetrics["all_finish"]
                actual=np.array(tmetrics["finish_times"])
                predicted=np.array(pmetrics["finish_times"])
                baseline=(THRESHOLD-initial)/(reservoir*(1-initial))
                tests.append(dict(agents=n,matched=matched,
                    learned_relative_time_mae=float(np.mean(abs(predicted/actual-1))),
                    constant_initial_rate_relative_time_mae=float(np.mean(abs(baseline/actual-1)))))
    return dict(features=["1","R","s_i","R*s_i","mean_other_s","R*mean_other_s","R^2","s_i^2"],
                coefficients=coef.tolist(),training_systems=40,training_noise_std=.002,
                training_initial_reservoir_range=[1.2,2],
                test_initial_reservoir_range=[1.05,3],test_systems=80,
                learned_relative_time_mae=float(np.mean([r["learned_relative_time_mae"] for r in tests])),
                constant_initial_rate_relative_time_mae=float(np.mean([r["constant_initial_rate_relative_time_mae"] for r in tests])),
                trials=tests)


def main():
    trials,summary=deterministic()
    stochastic_summary,stochastic_trials=stochastic()
    learned=learn()
    result=dict(
        aggregate="R + sum_i(w_i*s_i) = H; w_i=C_i/sum_j C_j",
        local_law="ds_i/dt = R*(1-s_i)",
        assumptions=["Shared well-mixed finite resource, with identical per-site binding rates.",
                     "Resource occupation is conserved; this is not literal combustible fuel.",
                     "Capacity is an extensive count of identical sites.",
                     "Completion is the fixed 90% occupation threshold and does not halt reactions.",
                     "Physical distance is x_i=L_i*s_i/0.9, with arbitrary L_i.",
                     "The shared reservoir is a dynamical interaction.",
                     "Initial progress is equal in matched tests; disturbed tests start unequal.",
                     "Learning is given the aggregate balance, candidate library and observed states.",
                     "No controller uses route requirements or finish times."],
        versions=dict(numpy=np.__version__,scipy=scipy.__version__,python=platform.python_version()),
        deterministic_summary=summary,deterministic_trials=trials,
        stochastic_summary=stochastic_summary,stochastic_trials=stochastic_trials,
        learning=learned)
    (ROOT/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False))
    fig,axes=plt.subplots(1,3,figsize=(13,4))
    for kind,label in [("closed","Identical local kinetics"),("heterogeneous","Different local kinetics"),
                       ("nonextensive","Nonextensive uptake")]:
        sol,_=simulate(np.array([1.,2.]),np.zeros(2),1.5,kind)
        t=np.linspace(0,8,200);y=sol.sol(t)
        axes[0].plot(t,y[1],label=label+" / A")
        axes[0].plot(t,y[2],linestyle="--",label=label+" / B")
    axes[0].axhline(.9,color="black",lw=.6)
    axes[0].set(xlabel="Time (model units)",ylabel="Fraction occupied",title="Same aggregate, different dynamics")
    axes[0].legend(fontsize=6)
    for kind in ["closed","open"]:
        sol,_=simulate(np.array([1.,2.]),np.array([0.,.15]),1.5,kind)
        t=np.linspace(0,8,200);y=sol.sol(t)
        axes[1].semilogy(t,abs(y[1]-y[2]),label=kind)
    axes[1].set(xlabel="Time (model units)",ylabel="Progress difference",title="Recovery from unequal starts")
    axes[1].legend()
    scales=np.array([50,500,5000])
    errors=np.array([stochastic_summary[str(s)]["mean_relative_finish_spread"] for s in scales])
    axes[2].loglog(scales,errors,"o-",label="Stochastic experiment")
    axes[2].loglog(scales,errors[0]*np.sqrt(scales[0]/scales),"--",label="Inverse square root reference")
    axes[2].set(xlabel="A capacity (B has twice as many sites)",ylabel="Mean relative finish spread",title="Finite-resource noise")
    axes[2].legend(fontsize=7)
    fig.tight_layout();fig.savefig(ROOT/"results.png",dpi=180);plt.close(fig)
    print(json.dumps(summary,indent=2))
    print("STOCHASTIC",json.dumps(stochastic_summary,indent=2))
    print("LEARNED COEFFICIENTS",learned["coefficients"])
    print("TEST relative arrival error",learned["learned_relative_time_mae"],
          "baseline",learned["constant_initial_rate_relative_time_mae"])


if __name__=="__main__":
    main()
