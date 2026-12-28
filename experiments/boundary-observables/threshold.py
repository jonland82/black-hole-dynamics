"""Bracket the patch angle required for trapping before exterior turnaround."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad

PI = np.pi


def clock_margin(eta, z):
    q = (eta-np.sin(eta))/(1-np.cos(eta))
    return q - z*(1-q/np.tan(eta/2))


def slope_limit(chi):
    maximum = minimize_scalar(lambda e: -clock_margin(e,np.tan(chi)),
                              bounds=(.001,2*PI-2*chi),method='bounded',
                              options={'xatol':1.e-11})
    return -1/maximum.fun


def bracket(n=4000):
    # D and q are increasing. Bound each H using opposite endpoints.
    # Ignore chi < .02 for the lower sum; use monotonicity for the upper.
    start, end = .02, .93
    num = n*5
    eta = 2*PI-np.geomspace(2*PI,2*start,num+1)
    eta[0] = 0
    e = eta[1:]
    q = np.r_[0,(e-np.sin(e))/(1-np.cos(e))]
    D = np.r_[1/3,1-q[1:]/np.tan(e/2)]
    assert (np.diff(D)>0).all() and (np.diff(q)>0).all()
    x = np.linspace(start,end,n+1)
    dx = (end-start)/n
    h_lo = np.array([np.max(q-z*D) for z in np.tan(x)])
    h_hi = np.array([np.max(q[1:]-z*D[:-1]) for z in np.tan(x)])
    assert np.min(h_lo)>0
    lower = np.r_[0,np.cumsum(dx/h_hi[:-1])]
    upper = start/h_lo[0]+np.r_[0,np.cumsum(dx/h_lo[1:])]
    return x[upper<np.log(2)][-1], x[lower>np.log(2)][0]


if __name__ == "__main__":
    root = brentq(lambda x: quad(slope_limit,0,x,epsabs=1e-10)[0]-np.log(2),.90,.94)
    print("Optimized angle, degrees, sin^3 chi",root,np.degrees(root),np.sin(root)**3)
    for count in (2000,4000,8000):
        lo,hi = bracket(count)
        print(count,lo,hi)
        assert lo < root < hi
