"""Run with Python, NumPy, SciPy and Matplotlib to regenerate the paper figures."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import expit

OUT = Path(__file__).resolve().parent
pi = np.pi
T0 = 11.5
TIMES = (10., 11.)
COLORS = ("#006d77", "#bc471c")
INK = "#172e48"


def step(z):
    if z <= 0:
        return 0.
    if z >= 1:
        return 1.
    return expit(1/(1-z) - 1/z)


def weight(x):
    return np.sin(x)**2/pi * step((x-.35)/.1)*step((1.50-x)/.1)


def integral(x):
    return quad(weight, 0, x, points=[.35, .45, 1.4, 1.5], epsabs=1e-12,
                epsrel=1e-12)[0]


J = integral(pi/2)
C = np.log(T0/np.array(TIMES))/J
assert 0 < min(C) <= max(C) < 1


def age(T, eta):
    return T*(eta-np.sin(eta))/(2*pi)


def ray(c, start, max_step=.005):
    def rhs(x, y):
        e = y[0]
        q = (e-np.sin(e))/(1-np.cos(e))
        return [1 + c*weight(x)*(np.tan(x)*(1-q/np.tan(e/2))-q)]
    sol = solve_ivp(rhs, (.2, pi/2), [start], rtol=1e-11, atol=1e-13,
                    max_step=max_step)
    assert sol.success and sol.y.max() < 2*pi
    return sol.t, sol.y[0]


if __name__ == "__main__":
    print(J, C, integral(1.4)-integral(.45))
    for T, c in zip(TIMES, C):
        for start in (1, 2, 2.5, 2.7):
            x, e = ray(c, start)
            print(T, start, age(T,start), e[-1], age(T0,e[-1]))
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#99acbc",
                         "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK,
                         "pdf.fonttype": 42})

    def figure(n, h):
        fig, axs = plt.subplots(1, n, figsize=(6.45, h), layout="constrained")
        for ax in fig.axes:
            ax.grid(axis="y", color="#dfe7ec", lw=.6)
            ax.set_axisbelow(True)
            ax.tick_params(length=0, pad=4)
        return fig, axs

    fig = plt.figure(figsize=(6.45, 3.25), layout="constrained")
    grid_spec = fig.add_gridspec(2, 1, height_ratios=[4.5, 1])
    ax = fig.add_subplot(grid_spec[0])
    ax.grid(axis="y", color="#dfe7ec", lw=.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=4)
    boundary = fig.add_subplot(grid_spec[1])
    boundary.set_axis_off()
    ax.axvspan(1.5, pi-1.5, color="#e8eff4")
    ax.vlines(pi/2, 2, T0, ls=":", color=INK)
    ax.text(pi/2, 6.6, "Observer", rotation=90, ha="center", va="center",
            bbox=dict(fc="#e8eff4", ec="none", pad=1))
    for i, (T, c, color) in enumerate(zip(TIMES, C, COLORS)):
        def position(x):
            return pi-x if i else x

        def lifetime(x):
            return T*np.exp(c*np.array([integral(v) for v in x]))

        grid = np.linspace(0, pi/2, 350)
        assert abs(lifetime(grid)[-1]-T0) < 1e-10
        ax.plot(position(grid), lifetime(grid), color=INK, lw=2.2)
        ax.text(position(.18), T+.24, f"{T:g} Gyr", ha="center", weight="bold")
        x, e = ray(c, 2.5)
        t = age(lifetime(x), e)
        assert abs(t[-1]-age(T0, ray(c, 2.5, .0025)[1][-1])) < 1e-8
        ax.plot(position(x), t, color=color, lw=2.2, marker="o", markevery=[0,-1])
        ax.text(position(.2), t[0]-.36, f"{'AB'[i]}   {t[0]:.3f}", color=color,
                va="top", ha="center", weight="bold")
        ax.text(pi/2+(.07 if i else -.07), t[-1]+.12, f"{t[-1]:.3f}",
                color=color, ha="left" if i else "right", weight="bold")
    ax.text(pi/2, 11.83, "Local lifetime  T(x)", ha="center", weight="bold")
    equation_box = dict(boxstyle="round,pad=.4", fc="white", ec="#dfe7ec", alpha=.96)
    ax.text(.13, 8.4, "Collapse age\n" + r"$T(x)=2\pi A(x)$",
            fontsize=10, va="top", bbox=equation_box)
    ax.text(1.88, 9.9, "Endings on one boundary\n" +
            r"$P_A\ne P_B,\quad P_A,P_B\in\mathcal{B}^{+}$",
            fontsize=10, va="top", bbox=equation_box)
    boundary.axhline(1, color="#dfe7ec", lw=.8)
    boundary.text(.5, .86, "Each ending collects its past", fontsize=9,
                  ha="center", va="top", transform=boundary.transAxes)
    boundary.text(.5, .20,
                  r"$S^3\longrightarrow\mathcal{B}^{+}\cong S^3,"
                  r"\qquad z\longmapsto P_z=\bigcup_{0<\eta<2\pi} I^{-}(\eta,z)$",
                  fontsize=12, ha="center", va="center", transform=boundary.transAxes)
    ax.set(xlim=(0, pi), ylim=(2,12.55), ylabel="Dust age  (Gyr)",
           xlabel="Angular distance from center A  (radians)",
           xticks=[0,pi/4,pi/2,3*pi/4,pi],
           xticklabels=["0", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"])
    fig.savefig(OUT/"two-signals.pdf")

    fig, (left, right) = figure(2, 2.65)
    eta = np.linspace(pi, 2*pi, 1201)
    r = (1-np.cos(eta))/2
    for T, color, name in zip(TIMES, COLORS, "AB"):
        left.plot(age(T, eta), r, color=color, lw=2, label=name)
        left.scatter(T, 0, color=color, zorder=3)
    left.legend(frameon=False)
    left.set(xlabel="Dust age  (Gyr)", ylabel="Radius / maximum radius",
             xticks=[5,6,7,8,9,10,11], title="Different ending times")
    right.plot(eta/(2*pi), r, lw=3.6, color=COLORS[0])
    right.plot(eta/(2*pi), r, lw=1.8, ls="--", color=COLORS[1])
    right.set(xlabel=r"Phase  $s=\eta/(2\pi)$", title="One radius law")
    right.text(.53,.21,"A and B coincide", fontsize=9)
    for ax in (left, right):
        ax.set_ylim(-.045,1.04)
    fig.savefig(OUT/"two-radii.pdf")

    fig, ax = figure(1, 2.45)
    x = np.linspace(0, pi/2, 600)
    ax.plot(x, np.sin(x)**2/pi, ls="--", lw=1.6, color=INK, label="Sufficient upper bound")
    for c, color, name in zip(C, COLORS, "AB"):
        ax.plot(x, c*np.array([weight(v) for v in x]), color=color, lw=2,
                label="Patch "+name)
    ax.set(xlim=(0,pi/2), xlabel="Distance from each center (radians)",
           ylabel="Logarithmic slope", ylim=(-.012,.335))
    ax.legend(frameon=False, loc="upper left")
    fig.savefig(OUT/"two-slopes.pdf")
