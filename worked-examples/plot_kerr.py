"""Generate the three vector figures with NumPy and Matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "dejavuserif",
                     "font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.linewidth": .65})


def panel(height, ylabel, interior=True):
    fig = plt.figure(figsize=(6.48, height))
    ax = fig.add_axes([.105, .31/height, .85, 1-.45/height])
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=".86", lw=.55)
    ax.set_axisbelow(True)
    ax.text(1.04, -.14, r"$r$", transform=ax.transAxes)
    if interior:
        ax.set_xlim(0, 2)
        ax.set_xticks([0, .5, 1, 1.5, 2])
        for h in 1 + np.array([-1, 1])*np.sqrt(.75):
            ax.axvline(h, color="0.35", ls=":", lw=.9)
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / f"kerr-{name}.pdf", metadata={"CreationDate": None})
    plt.close(fig)


def interior(r, eps):
    x = 2*(r-1)
    u = np.maximum(1-x*x, 0)
    m = 1 + eps*u**4
    dm = -16*eps*x*u**3
    ddm = -32*eps*u**2*(1-7*x*x)
    return m, 2*(2*dm+r*ddm)/r**2


fig1, profile = panel(1.55, r"$m(r)$")
fig2, curvature = panel(1.75, r"$R(r,\pi/2)$")
profile.set(ylim=(.975, 1.15), yticks=[1, 1.0625, 1.125])
profile.set_yticklabels(["1", "1.0625", "1.125"])
for h, label in zip(1 + np.array([-1, 1])*np.sqrt(.75), [r"$r_-$", r"$r_+$"]):
    profile.text(h+.02, 1.125, label)
r = np.linspace(.001, 2, 2000)
for label, eps, style in [("C", 1/8, "-"), ("B", 1/16, "--"), ("A", 0, "-.")]:
    m, ricci = interior(r, eps)
    for ax, y in [(profile, m), (curvature, ricci)]:
        ax.plot(r, y, color="k", ls=style, lw=1.3, label=label)
    curvature.plot(1, -64*eps, "ko", ms=4)
profile.legend(loc="upper left", bbox_to_anchor=(.14, 1.05), frameon=False)
curvature.legend(loc="lower left", bbox_to_anchor=(.12, -.04), frameon=False)
curvature.set_yticks([-8, -4, 0, 4, 8])
save(fig1, "horizons")
save(fig2, "curvature")

fig3, ax = panel(1.52, "Exterior terms", False)
r = np.linspace(2, 8, 601)
ax.set(xlim=(2, 8), ylim=(0, 1.06), yticks=[0, .25, .5, .75, 1])
ax.plot(r, 2/r, "k-", lw=1.4, label=r"$1+g_{tt}$")
ax.plot(r, 1/r, "k--", lw=1.4, label=r"$-g_{t\phi}$")
ax.plot([4, 4], [.5, .25], "ko", ms=4)
ax.legend(loc="upper right", ncol=2, frameon=False)
save(fig3, "parameters")
