"""Exact controls for bridge.py, using five segments per route."""
import numpy as np
from bridge import simulate, exposure, BUDGET

for name, c, g in [
    ('100 and 110 m, equal costs per fifth', [[20]*5]*2, [1,1]),
    ('reversed segment costs', [[40,30,15,10,5],[5,10,15,30,40]], [1,1]),
    ('different local response', [[20]*5]*2, [.8,1.2])]:
    c = np.array(c, float)
    g = np.broadcast_to(np.array(g)[:,None],c.shape)
    t, drift, mismatch = simulate(c,g,BUDGET)
    d = exposure(c,g).sum(1)
    print(name,t, 'gap',np.ptp(t)/max(t),'sampled fuel fraction gap',mismatch)
    assert drift < 1e-10
    assert np.isclose(t[0],t[1]) == np.isclose(d[0],d[1])
    if name.startswith('100'):
        assert mismatch < 1e-10
    elif name.startswith('reversed'):
        # Each segment spans a fifth of the route. At 40 units consumed
        # both agents have the same fuel fraction but different distances.
        progress = [np.interp(40,np.r_[0,row.cumsum()],np.linspace(0,1,6)) for row in c]
        print('distance fractions',progress)
        assert mismatch < 1e-10 and np.ptp(progress) > .4
    else:
        assert mismatch > .1
