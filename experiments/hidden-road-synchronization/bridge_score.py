"""Score every query, including infeasible pairs as misses."""
import json
from pathlib import Path
import numpy as np
from bridge import network, exposure, pairs, BUDGET

data = json.loads(Path(__file__).with_name('bridge-results.json').read_text())
records = [r for r in data['checks'] if r['budget']==BUDGET]
lookup = {(r['seed'],r['method'],tuple(sorted(r['routes']))):r for r in records}
routes,x = network()
scores = []
for seed in range(12):
    rng = np.random.default_rng(1000+seed)
    length = rng.uniform(20,100,x.shape[1])
    cost = length*rng.uniform(.3,1.5,x.shape[1])
    train,test = np.split(rng.permutation(len(routes)),[160])
    gain = rng.uniform(.6,1.4,len(cost))
    tr,te = routes[train],routes[test]
    eligible = x[test] @ x[test].T == 0
    random = np.column_stack((np.arange(len(te)),[rng.choice(np.where(e)[0]) for e in eligible]))
    for noise in [0.,.01]:
        c = cost[tr]*(1+rng.normal(0,noise,tr.shape))
        a = exposure(cost[tr],gain[tr])*(1+rng.normal(0,noise,tr.shape))
    def pool(y):
        return np.bincount(tr.ravel(),weights=y.ravel())
    ch = pool(c)/pool(np.ones_like(c))
    gh = pool(a*exposure(c,1))/pool(a*a)
    row = []
    for method,ids in [('random',random),('fuel',pairs(ch[te].sum(1),eligible)),
                       ('local',pairs(exposure(ch[te],gh[te]).sum(1),eligible))]:
        hits = 0
        for i,j in test[ids]:
            if cost[routes[[i,j]]].sum() >= BUDGET:
                continue
            r = lookup[seed,method,tuple(sorted([i,j]))]
            hits += r['gap'] <= .01
        row.append(hits)
    scores.append(row)
print('Hits per 96 queries (random, fuel, local)',scores)
print('Totals',np.sum(scores,0),'rates',np.mean(scores,0)/96)
print(max((r for r in records if r['method']=='local' and r['gap']<.001),
          key=lambda r:np.ptp(r['lengths'])))
