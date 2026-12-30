"""Numerical checks and figure for Two Runners, One Turning Time."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

omega = np.pi / 22
initial = omega * np.array([110., 100.])
# Potential per unit mass = omega^2 (sum d_i x_i^2 / 2
# + alpha (x.x)^2 / 4 + beta sum x_i^4 / 4).
models = [
    ("Harmonic", 1., 0., 0.),
    ("Central quartic", 1., .2/22100, 0.),
    ("Separate quartics", 1., 0., .2/10000),
    ("Detuned", 1.01, 0., 0.)
]


def turn_a(t, y):
    return y[2]


def turn_b(t, y):
    return y[3]


def solve(model, velocity):
    name, ratio, alpha, beta = model
    d = np.array([1., ratio**2])

    def rhs(t, y):
        x = y[:2]
        return np.r_[y[2:], -omega**2*x*(d+alpha*(x@x)+beta*x**2)]

    sol = solve_ivp(rhs, (0, 13), np.r_[0., 0., velocity],
                    events=(turn_a, turn_b), dense_output=True,
                    rtol=1e-12, atol=1e-13, max_step=.05)
    assert sol.success and all(len(t) == 1 for t in sol.t_events)
    times = np.array([e[0] for e in sol.t_events])
    lengths = np.array([e[0,i] for i,e in enumerate(sol.y_events)])
    x, v = sol.y[:2], sol.y[2:]
    e = (v*v).sum(0)/2 + omega**2*((d@(x*x))/2 +
            (alpha*(x*x).sum(0)**2 + beta*(x**4).sum(0))/4)
    drift = max(abs(e/e[0]-1))
    q = max(abs(x[0]*v[1]-x[1]*v[0]))
    assert drift < 1e-10
    if ratio == 1 and beta == 0:
        assert q < 1e-8 and np.ptp(times) < 1e-9
        assert np.isclose(lengths[0]/lengths[1], velocity[0]/velocity[1])
    else:
        assert np.ptp(times) > .1 and q > 1
    print(name, lengths, times, 'relative energy drift', drift, 'max |Q|', q)
    return sol, lengths, times


def main():
    runs = [solve(m, initial) for m in models]
    assert np.allclose(runs[0][1], [110, 100]) and np.allclose(runs[0][2], 11)
    # Launch twice as fast with the same force parameters.
    fast = solve(models[1], 2*initial)
    assert fast[2][0] < runs[1][2][0]
    plt.rcParams.update({'font.size':9, 'pdf.fonttype':42, 'axes.spines.top':False,
                         'axes.spines.right':False, 'axes.edgecolor':'#8796a1'})
    fig,(a,b) = plt.subplots(1,2,figsize=(6.45,2.35),layout='constrained')
    t = np.linspace(0,11,301)
    for y,c,label in zip(runs[0][0].sol(t)[:2], ['#172e48','#b24520'], ['A','B']):
        a.plot(t,y,color=c,label=label)
        a.plot(11,y[-1],'o',ms=4,color=c)
    a.set(xlabel='Time (s)',ylabel='Distance (m)',xticks=[0,3,6,9,11])
    a.legend(frameon=False)
    for i,c,ls in [(0,'#172e48','-'),(1,'#007c79','--'),(2,'#b24520','-'),(3,'#75509a',':')]:
        sol, lengths, times = runs[i]
        t = np.linspace(0,min(times),301)
        s = sol.sol(t)[:2]/lengths[:,None]
        b.plot(t,100*(s[0]-s[1]),ls,color=c,label=models[i][0])
    b.set(xlabel='Time (s)',ylabel='Progress gap (percentage points)')
    b.legend(frameon=False, fontsize=7, loc='lower center', ncol=2,
             bbox_to_anchor=(.5, 1), columnspacing=1)
    for ax in (a,b):
        ax.grid(axis='y',color='#dee5ed')
        ax.set_axisbelow(True)
    fig.savefig(Path(__file__).with_name('turning-points-figure.pdf'))


if __name__ == '__main__':
    main()
