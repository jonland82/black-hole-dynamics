"""Outward-rounded bound for five equal minimum-radius balls on a unit S^3."""
import mpmath as mp
iv = mp.iv
iv.dps = 40
pi = iv.pi
end = iv.mpf(912)/1000
# H(eta,chi) decreases with chi. Each trial phase gives an upper
# bound for 1/H_* over the entire cell from the right endpoint.
def upper(n):
    phases = [2*pi*j/256 for j in range(1,256)]
    trials = []
    for j,eta in enumerate(phases,1):
        q = (eta-iv.sin(eta))/(1-iv.cos(eta))
        D = 1-q/iv.tan(eta/2) if j != 128 else iv.mpf(1)
        trials.append((q,D))
    total = iv.mpf(0)
    for i in range(1,n+1):
        z = iv.tan(end*i/n)
        q,D = max(trials,key=lambda pair: float(pair[0].mid)-float(z.mid)*float(pair[1].mid))
        H = q-z*D
        assert H > 0
        total += end/(n*H)
    return total
value = upper(128)
print(value,iv.ln(2),iv.cos(2*end))
assert value < iv.ln(2)
assert iv.cos(2*end)<-iv.mpf(1)/4
# Use increasing q and D to bound H from above on every phase cell.
# Convert interval endpoints to float64 with outward guard steps.
import numpy as np

def down(x):
    return np.nextafter(x,-np.inf)

def up(x):
    return np.nextafter(x,np.inf)

def lower(n=512, steps=4096):
    start=iv.mpf(1)/10
    stop=iv.mpf(93)/100
    de=(2*pi-2*start)/steps
    qhi=[]
    dlo=[down(1/3)]
    for j in range(1,steps+1):
        e=de*j
        q=(e-iv.sin(e))/(1-iv.cos(e))
        D=1-q*iv.cos(e/2)/iv.sin(e/2)
        qhi.append(up(float(q.b)))
        dlo.append(down(float(D.a)))
    qhi=np.array(qhi)
    dlo=np.array(dlo[:-1])
    assert dlo.min()>0
    result=iv.mpf(0)
    for j in range(n):
        z=down(float(iv.tan(start+(stop-start)*j/n).a))
        bound=up(qhi-down(z*dlo)).max()
        assert bound>0
        result+=(stop-start)/(n*iv.mpf(float(bound)))
    return result

v=lower()
print("lower integral bound at 0.93",v)
assert v>iv.ln(2)
assert iv.cos(iv.mpf(186)/100)>-iv.mpf(1)/3
