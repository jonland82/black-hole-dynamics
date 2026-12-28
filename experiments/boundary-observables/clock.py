"""Check the dust-clock lifetime bound and convert example mass scales.

The inequality is proved in the note. Optimization illustrates its sharpness.
Run with Python, SciPy, NumPy and Matplotlib. No network access required.
"""
from pathlib import Path
import csv
import json
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
PI = np.pi
C = 9/(4*PI)


def scaled_H(p, t):
    # t=tan(chi), p=t*cot(y), eta=2*pi-2*y
    y = np.arctan2(t, p)
    return (PI-y+np.sin(y)*np.cos(y))*(p*p+t*t)*(1-p)-t**3


def slope(chi):
    # H<=pi/2 on the expanding branch and H<=0 for p>=1.
    t = np.tan(chi)
    sol = minimize_scalar(lambda p: -scaled_H(p,t), bounds=(0.,1.), method="bounded",
                          options={"xatol":1.e-13})
    assert sol.success
    h = -sol.fun/t**2
    assert h > PI/2 and h >= scaled_H(2/3,t)/t**2*(1-1e-12)
    return 1/h


def envelope(t):
    chi = np.arctan(t)
    mass = np.sin(chi)**3
    I = quad(slope, 0, chi, epsabs=1e-22, epsrel=1e-10)[0]
    return -2*PI*np.expm1(-I)/mass


def remaining(chi):
    # (T-t_AH)/M, with the removable singularity evaluated by series
    if chi < 0.001:
        return 4/3+2*chi**2/5
    return (2*chi-np.sin(2*chi))/np.sin(chi)**3


def main():
    t = np.geomspace(1e-5, .2, 101)
    chi = np.arctan(t)
    peak = np.array([envelope(x) for x in t])
    necessary = -2*PI*np.expm1(-C*np.sin(chi)**3)/np.sin(chi)**3
    # Separate direct grid check of H, independent of the optimizer.
    p = np.linspace(0,1,10001)
    test = np.array([scaled_H(p,v).max() for v in t])
    assert np.allclose(test, t**2/[slope(x) for x in chi],rtol=5e-8,atol=1e-12)
    assert (peak <= necessary+1e-12).all() and (necessary <= 4.5+1e-12).all()
    assert abs(peak[0]-4.5)<1e-8
    np.savetxt(HERE/"lifetime.csv",np.c_[t,chi,peak,necessary],delimiter=",",
               header="tan_chi_b,chi_b,optimized_gap_over_M,analytic_cap_over_M",comments="")
    mb_frac = np.sin(chi[-1])**3
    ah_min = np.exp(-C*mb_frac)*(1-(2*chi[-1]-np.sin(2*chi[-1]))/(2*PI))
    with (HERE.parent/"interior-admissibility"/"remnants.csv").open() as src:
        masses = np.array([float(r["mass_solar"]) for r in csv.DictReader(src)])
    scale = 4.5 * 4.92549095e-6
    fit = json.loads((HERE.parent/"boundary-distances"/"results.json").read_text())
    print("Limiting tan chi=0.2: numeric and analytic",peak[-1],necessary[-1])
    print("T_center/T0 lower bound",np.exp(-C*mb_frac),"t_AH/T0 lower bound",ah_min)
    print("Trapping lead at small radii and at upper edge", remaining(1.e-6),remaining(chi[-1]))
    print("Seconds per solar mass",scale)
    print("If patch masses equal catalog scales (illustration only)",len(masses),
          scale*np.quantile(masses,[0,.5,1]))
    print("Pantheon rows, dust minus flat, closed minus flat",fit['rows'],
          fit["dust"]["delta_vs_flat"],fit["closed"]["chi2"]-fit["flat"]["chi2"])

    fig, ax = plt.subplots(figsize=(6.5,2.45),layout="constrained")
    ax.plot(t,necessary,label="Analytic upper bound",color="#993d1a",ls="--",lw=2)
    ax.plot(t,peak,label="Numerical slope envelope",color="#00645c",lw=2)
    ax.set(xlabel=r"Patch size $\tan\chi_b$",ylabel=r"Lifetime gap / $M_b$",
           xlim=(0,.2),ylim=(4.33,4.52),xticks=[0,.05,.1,.15,.2])
    ax.legend(frameon=False,loc="lower left",fontsize=10)
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",alpha=.25)
    fig.savefig(HERE/"clock.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
