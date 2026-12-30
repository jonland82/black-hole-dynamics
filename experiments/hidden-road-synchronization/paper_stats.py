"""Recompute manuscript tables from the two experiments' saved trials."""
import json
from pathlib import Path
import numpy as np
from bridge_score import scores, data

root = Path(__file__).resolve().parent
lane = json.loads((root.parent/'autonomous-aggregate'/'results.json').read_text())
print(lane['versions'])
for n in (2,8):
    for matched in (True,False):
        trials = [r for r in lane['learning']['trials'] if r['agents']==n and r['matched']==matched]
        assert len(trials)==20
        vals = 100*np.array([[r['learned_relative_time_mae'],r['constant_initial_rate_relative_time_mae']] for r in trials])
        print(n,matched,vals.mean(0), vals.std(0,ddof=1))
rates = np.array(scores)*100/96
print('network means, SD',rates.mean(0),rates.std(0,ddof=1))
diff = rates[:,2]-rates[:,1]
idx = np.random.default_rng(31415).integers(0,len(diff),(20000,len(diff)))
print('paired gain, min, max, percentile interval',diff.mean(),diff.min(),diff.max(),np.quantile(diff[idx].mean(1),[.025,.975]))
for noise in [0.,.01,.05]:
    print(noise, [data['summary'][f'{noise}_{key}']['within1']*100 for key in ['random','fuel','local','oracle']])
    print('MARE',data['summary'][f'{noise}_local']['exposure_mae']*100)
