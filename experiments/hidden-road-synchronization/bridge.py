"""Autonomous motion on hidden roads. Predict pairs without steering them."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from fuel import network

M = 800.0  # same uptake capacity for every vehicle, above 5*100*1.5
BUDGET = 900.0


def exposure(c, g):
    # Consumption b grows locally as db/dt = g_e R (1-b/M).
    b = np.cumsum(c, axis=-1)
    return M * np.log1p(c / (M-b)) / g


def simulate(c, g, budget):
    """Independent clock-time integration, switching edges at crossings."""
    ends = c.cumsum(axis=1)
    idx = np.zeros(2, int)
    t, state = 0., np.array([0., 0., budget])
    times = np.zeros(2)
    error = mismatch = 0.
    while min(idx) < 5:
        active = np.where(idx < 5)[0]
        rates = np.zeros(2)
        rates[active] = g[active, idx[active]]

        def rhs(_, y):
            db = rates * (y[2]/BUDGET) * (1-y[:2]/M)
            return [*db, -sum(db)]

        events = []
        for i in active:
            def crossing(_, y, i=i):
                return y[i]-ends[i, idx[i]]
            crossing.terminal = True
            events.append(crossing)
        sol = solve_ivp(rhs, (t, 1e6), state, events=events,
                        rtol=1e-10, atol=1e-11, method="DOP853")
        assert sol.status == 1
        error = max(error, abs(sol.y.sum(axis=0)-budget).max()/budget)
        frac = sol.y[:2]/ends[:, -1, None]
        mismatch = max(mismatch, abs(frac[0]-frac[1]).max())
        t, state = sol.t[-1], sol.y[:, -1]
        for i in active:
            if abs(state[i]-ends[i, idx[i]]) < 1e-7:
                idx[i] += 1
                if idx[i] == 5:
                    times[i] = t
    return times, error, mismatch


def pairs(score, eligible):
    """One nearest eligible partner for each query, ties by route index."""
    dist = abs(score[:, None]-score)
    assert eligible.any(axis=1).all()
    return np.column_stack((np.arange(len(score)), np.where(eligible, dist, np.inf).argmin(1)))


def main():
    routes, x = network()
    rows, checks = [], []
    for seed in range(12):
        rng = np.random.default_rng(1000+seed)
        length = rng.uniform(20,100,x.shape[1])
        cost = length*rng.uniform(.3,1.5,x.shape[1])
        train, test = np.split(rng.permutation(len(routes)), [160])
        gain = rng.uniform(.6,1.4,len(cost))
        tr, te = routes[train], routes[test]
        assert len(np.unique(tr)) == len(cost)
        c, g = cost[te], gain[te]
        total = c.sum(1)
        d = exposure(c,g).sum(1)
        lengths = length[te].sum(1)
        # Eligibility uses only topology. No shared edges within a pair.
        eligible = (x[test] @ x[test].T == 0)
        random = np.column_stack((np.arange(len(te)),
                                  [rng.choice(np.where(e)[0]) for e in eligible]))
        for noise in [0., .01, .05]:
            obs_c = cost[tr]*(1+rng.normal(0,noise,tr.shape))
            obs_a = exposure(cost[tr],gain[tr])*(1+rng.normal(0,noise,tr.shape))
            # Regress observed resource increments and transformed increments
            # against edge indicators, with measured clock exposure as regressor.
            def pool(y):
                return np.bincount(tr.ravel(), weights=y.ravel())
            chat = pool(obs_c)/pool(np.ones_like(obs_c))
            ghat = pool(obs_a*exposure(obs_c,1))/pool(obs_a**2)
            predicted = exposure(chat[te],ghat[te]).sum(1)
            if noise == 0:
                assert np.allclose(predicted,d,rtol=1e-12)
            for method, ids in [('random',random), ('fuel',pairs(chat[te].sum(1),eligible)),
                                ('local',pairs(predicted,eligible)), ('oracle',pairs(d,eligible))]:
                a,b = ids.T
                # Fixed inventory, no filtering on actual completion in selection.
                ok = total[a]+total[b] < BUDGET
                gap = abs(d[a]-d[b])/np.maximum(d[a],d[b])
                dl = abs(lengths[a]-lengths[b])/np.maximum(lengths[a],lengths[b])
                rows.append(dict(seed=seed,noise=noise,method=method,
                    exposure_mae=float(np.mean(abs(predicted/d-1))),
                    feasible=float(ok.mean()), within1=float((ok & (gap<=.01)).mean()),
                    mean_gap=float(gap.mean()), length_gap=float(dl.mean())))
                if noise != .01 or method == 'oracle':
                    continue
                # Integrate all distinct unordered nominations per method.
                for i,j in np.unique(np.sort(ids[ok],axis=1),axis=0):
                    pair = [i,j]
                    for budget in [BUDGET, 2*BUDGET]:
                        times,err,mismatch = simulate(c[pair],g[pair],budget)
                        assert err < 1e-10 and np.argmin(times)==np.argmin(d[pair])
                        checks.append(dict(seed=seed,method=method,budget=budget,
                            routes=test[pair].tolist(),lengths=lengths[pair].tolist(),
                            fuel=total[pair].tolist(),exposure=d[pair].tolist(),
                            times=times.tolist(),gap=float(np.ptp(times)/max(times)),
                            mismatch=float(mismatch),drift=float(err)))
    summary = {}
    for noise in [0.,.01,.05]:
        for method in ['random','fuel','local','oracle']:
            group = [r for r in rows if r['noise']==noise and r['method']==method]
            summary[f'{noise}_{method}'] = {k:float(np.mean([r[k] for r in group]))
                for k in ['exposure_mae','feasible','within1','mean_gap','length_gap']}
    for budget in [BUDGET,2*BUDGET]:
        for method in ['random','fuel','local']:
            group = [r for r in checks if r['method']==method and r['budget']==budget]
            gaps = np.array([r['gap'] for r in group])
            summary[f'clock_{budget}_{method}'] = dict(n=len(group),mean=float(gaps.mean()),
                within1=float((gaps<=.01).mean()),drift=max(r['drift'] for r in group),
                mismatch=float(np.mean([r['mismatch'] for r in group])))
    print(json.dumps(summary,indent=2))
    Path(__file__).with_name('bridge-results.json').write_text(
        json.dumps(dict(summary=summary,networks=rows,checks=checks),allow_nan=False))

if __name__ == '__main__':
    main()
