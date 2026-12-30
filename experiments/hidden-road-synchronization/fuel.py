"""One global fuel inventory, with explicit allocation-policy controls."""
from pathlib import Path
from itertools import product
import json
import numpy as np
import scipy
from scipy.optimize import nnls
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent


def network():
    layers = [[0]] + [list(range(1+4*k, 5+4*k)) for k in range(4)] + [[17]]
    edges = [(a,b) for left,right in zip(layers[:-1],layers[1:])
             for a in left for b in right]
    lookup = {e:j for j,e in enumerate(edges)}
    routes = []
    for mid in product(*layers[1:-1]):
        nodes = (0,)+mid+(17,)
        routes.append([lookup[e] for e in zip(nodes[:-1],nodes[1:])])
    incidence = np.zeros((len(routes),len(edges)))
    for i,r in enumerate(routes):
        incidence[i,r] = 1
    return np.array(routes), incidence


def race(costs, weights, snapshots=False):
    """Fuel flow=1; redistribute remaining fixed weights after each finish."""
    costs = np.asarray(costs, float)
    weights = np.asarray(weights, float)
    assert (costs>0).all() and (weights>0).all()
    burned = np.zeros(len(costs))
    finish = np.zeros(len(costs))
    t, events, residual = 0., [(0., burned.copy())], 0.
    active = np.ones(len(costs), bool)
    initial_tank = costs.sum()
    tank = initial_tank
    while active.any():
        rates = weights*active
        rates /= rates.sum()
        dt = np.min((costs[active]-burned[active])/rates[active])
        burned += rates*dt
        tank -= dt
        t += dt
        done = active & (costs-burned < 1e-8)
        assert done.any()
        finish[done] = t
        active[done] = False
        residual = max(residual, abs(tank+burned.sum()-initial_tank))
        events.append((t,burned.copy()))
    assert np.allclose(burned,costs)
    assert np.isclose(t,initial_tank)
    gap = (finish.max()-finish.min())/finish.max()
    return gap, residual/initial_tank, events if snapshots else None


def main():
    routes, x = network()
    trials = []
    sample = None
    for seed in range(12):
        rng = np.random.default_rng(1000+seed)
        length = rng.uniform(20,100,x.shape[1])
        burn_per_meter = rng.uniform(.3,1.5,x.shape[1])
        edge_cost = length*burn_per_meter
        cost = x@edge_cost
        order = rng.permutation(len(routes))
        train, test = order[:160], order[160:]
        assert not set(train).intersection(test)
        for noise in [0., .01, .05]:
            # Only total fuel use for training routes is observed.
            y = cost[train]*(1+rng.normal(0,noise,len(train)))
            fitted,_ = nnls(x[train],y)
            predicted = np.maximum(x[test]@fitted,1e-6)
            conditions = {
                "equal_allocation": np.ones(len(test)),
                "learned_route_fuel": predicted,
                "oracle_route_fuel": cost[test]}
            row = dict(seed=seed, measurement_noise=noise,
                       route_cost_relative_mae=float(np.mean(abs(predicted/cost[test]-1))),
                       models={})
            for count in [2,8]:
                selections = np.array([rng.choice(len(test), count, replace=False)
                                       for _ in range(300)])
                for name, values in conditions.items():
                    gaps, residuals = [],[]
                    for ids in selections:
                        costs = cost[test[ids]]
                        gap,residual,_ = race(costs, values[ids])
                        gaps.append(gap)
                        residuals.append(residual)
                    row["models"][f"{name}_{count}_agents"] = dict(
                        mean_relative_finish_gap=float(np.mean(gaps)),
                        median_relative_finish_gap=float(np.median(gaps)),
                        fraction_within_one_percent=float(np.mean(np.array(gaps)<=.01)),
                        fraction_within_five_percent=float(np.mean(np.array(gaps)<=.05)),
                        max_relative_fuel_invariant_residual=float(max(residuals)))
            if seed==0 and noise==.01:
                ids = np.array([0,1])
                sample = dict(costs=cost[test[ids]].tolist(),events={})
                for name,values in conditions.items():
                    _,_,ev = race(cost[test[ids]],values[ids],True)
                    sample["events"][name] = [(t,b.tolist()) for t,b in ev]
            trials.append(row)
    summary = {}
    for noise in [0.,.01,.05]:
        subset = [r for r in trials if r["measurement_noise"]==noise]
        summary[str(noise)] = dict(
            mean_route_cost_relative_mae=float(np.mean([r["route_cost_relative_mae"] for r in subset])),
            models={name:{key:float(np.mean([r["models"][name][key] for r in subset]))
                          for key in subset[0]["models"][name]}
                    for name in subset[0]["models"]})
    # Same topology, one start/end pair: edge costs have a node-potential gauge.
    train_matrix = x[train]
    rank = int(np.linalg.matrix_rank(train_matrix))
    record = dict(
        aggregate="remaining fuel + total fuel consumed = initial fuel",
        settings=dict(seeds=12, nodes=18, edges=56, routes=256, train_routes=160,
                      test_routes=96, races_per_trial_and_agent_count=300,
                      flow_rate=1, numpy=np.__version__, scipy=scipy.__version__),
        summary=summary, trials=trials, sample=sample,
        edge_identifiability=dict(edge_parameters=56, training_matrix_rank=rank,
                                  warning="Route costs can be identified without uniquely recovering individual edge costs."),
        assumptions=["Ideal fuel cost per unit distance is fixed on each edge.",
                     "Fuel delivery rate determines speed through that edge cost.",
                     "A controller allocates one shared fuel flow between agents.",
                     "Tank starts with the sum of actual required route costs.",
                     "Equal, learned and oracle conditions all conserve the same aggregate.",
                     "Learned proportional allocations are held fixed until an agent finishes.",
                     "Completion frees that allocation for unfinished agents.",
                     "No frictional transients, communication delays or fuel-rate limits."])
    (ROOT/"fuel-results.json").write_text(json.dumps(record,indent=2,allow_nan=False))
    fig,axes = plt.subplots(1,3,figsize=(13,4))
    names=["equal_allocation","learned_route_fuel","oracle_route_fuel"]
    labels=["Equal allocation","Learned route fuel","Known route fuel"]
    for name,label in zip(names,labels):
        ev=sample["events"][name]
        axes[0].plot([t/sum(sample["costs"]) for t,b in ev],
                     [b[0]/sample["costs"][0] for t,b in ev],label=label+" / A")
        axes[0].plot([t/sum(sample["costs"]) for t,b in ev],
                     [b[1]/sample["costs"][1] for t,b in ev],linestyle="--",label=label+" / B")
    axes[0].set(xlabel="Time / total completion time",ylabel="Fuel progress",title="One pair, three policies")
    axes[0].legend(fontsize=6)
    positions=np.arange(3)
    for ax,count in zip(axes[1:],[2,8]):
        for offset,noise in zip([-.24,0,.24],[0.,.01,.05]):
            vals=[summary[str(noise)]["models"][f"{name}_{count}_agents"]["mean_relative_finish_gap"]*100 for name in names]
            ax.bar(positions+offset,vals,.24,label=f"{noise*100:g}% training noise")
        ax.set_xticks(positions,["Equal","Learned","Known"])
        ax.set(ylabel="Mean finish spread / last finish (%)",title=f"{count} agents")
        ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(ROOT/"fuel-results.png",dpi=180)
    plt.close(fig)
    print(json.dumps(summary,indent=2))
    print("Route matrix rank:",rank)


if __name__=="__main__":
    main()
