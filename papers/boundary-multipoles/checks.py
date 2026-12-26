"""Check the paper's identities and rebuild both plots. No strain data used."""
from pathlib import Path
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent


def verify():
    # m = d^3 avoids fractional powers in the complex sixth root.
    d, a, r, theta = sp.symbols("d a r theta", positive=True)
    m = d**3
    rho2 = r*r + a*a*sp.cos(theta)**2
    delta = r*r - 2*m*r + a*a
    x, y = r/d, a*sp.cos(theta)/d

    def norm(f):
        return (delta*sp.diff(f, r)**2 + sp.diff(f, theta)**2)/rho2

    D = x*x + y*y
    p, q = D*norm(x), D*norm(y)
    h = sp.simplify(D/(p-q+2*x))
    assert sp.simplify(h-d**2) == 0
    assert sp.simplify(h*h*q + h*y*y - a*a) == 0

    # Intrinsic curvature of the horizon in mu=cos(theta) coordinates.
    mu, rp = sp.symbols("mu rp", real=True)
    A = rp**2 + a**2
    G = A**2*(1-mu**2)/(rp**2+a**2*mu**2)
    curvature = -sp.diff(G, mu, 2)/(2*A**2)
    assert sp.factor(curvature-A*(rp**2-3*a**2*mu**2)/(rp**2+a**2*mu**2)**3) == 0
    # The integral over the sphere is 4*pi (Gauss-Bonnet).
    slope = sp.diff(G, mu)
    assert sp.factor((slope.subs(mu, -1)-slope.subs(mu, 1))/A - 4) == 0

    # Evaluate the unreduced aligned-spin 2PN correction before cancelling masses.
    m1, m2, c1, c2, b, v = sp.symbols("m1 m2 c1 c2 b v", positive=True)
    total = m1 + m2
    eta = m1*m2/total**2
    dk = -50*sum((mi/total)**2 * ci**2 * b/mi**2
                 for mi, ci in [(m1, c1), (m2, c2)])
    phase = 3*dk/(128*eta*v)
    assert sp.simplify(phase + 75*b*(c1*c1+c2*c2)/(64*m1*m2*v)) == 0
    symmetric = (b/m1**2 + b/m2**2)/2
    antisymmetric = (b/m1**2 - b/m2**2)/2
    ratio = m2/m1
    assert sp.simplify((1+ratio**2)*antisymmetric + (1-ratio**2)*symmetric) == 0


def finish(fig, ax, filename):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=.22)
    ax.legend(frameon=False, fontsize=9)
    fig.savefig(ROOT / filename, metadata={"CreationDate": None})
    plt.close(fig)


def plots():
    colors = ["#425670", "#007875", "#b34c18"]
    fig, ax = plt.subplots(figsize=(6.35, 2.6), layout="constrained")
    lat = np.linspace(0, 90, 301)
    mu = np.sin(np.radians(lat))
    for chi, color in zip([0, .78, .95], colors):
        rp = 1+np.sqrt(1-chi**2)
        A = 2*rp
        K = A*(rp**2-3*(chi*mu)**2)/(rp**2+(chi*mu)**2)**3
        ax.plot(lat, A*K, color=color, lw=2, label=rf"$|\chi|={chi}$")
    ax.axhline(0, color=".3", lw=.8, ls=":")
    ax.set(xlim=(0, 90), xticks=range(0, 91, 15),
           xlabel="Latitude from equator (degrees)", ylabel=r"$R_A^2\,\mathcal{K}$")
    finish(fig, ax, "horizon.pdf")

    fig, ax = plt.subplots(figsize=(6.35, 2.5), layout="constrained")
    mass = np.linspace(5, 50, 401)
    ax.plot(mass, 100/mass**2, color=colors[1], lw=2.2,
            label=r"Shared $b=M_\odot^2$")
    ax.axhline(1, color=colors[2], ls="--", lw=1.6, label=r"Constant $\delta\kappa=0.01$")
    ax.axhline(0, color=colors[0], lw=1.6, label="Kerr")
    ax.scatter([10], [1], color="#192738", zorder=4)
    ax.set(xlim=(5, 50), ylim=(-.17, 4.2), xlabel=r"Source component mass ($M_\odot$)",
           ylabel=r"Quadrupole excess $100\,\delta\kappa$ (%)")
    finish(fig, ax, "contrast.pdf")


if __name__ == "__main__":
    verify()
    plots()
    print("Nominal GW241011 scale example using published marginal summaries:")
    for mass in (19.6, 19.6*.30):
        print(f"m = {mass:.2f} solar masses, illustrative delta_kappa = {mass**-2:.6f}")
