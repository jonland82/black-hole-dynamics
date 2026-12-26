"""Profile the Pantheon+ SN-only likelihood for three expansion histories."""
from hashlib import sha256
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
REV = "82af1443540fa9e046c317545c9b93cbbad573f8"
BASE = f"https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/{REV}/Pantheon+_Data/4_DISTANCES_AND_COVAR/"
HASHES = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
}


def source(name):
    path = ROOT / "data" / name
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        with urlopen(BASE + name, timeout=120) as response:
            data = response.read()
        if sha256(data).hexdigest() != HASHES[name]:
            raise ValueError(f"Unexpected download for {name}")
        path.write_bytes(data)
    if sha256(path.read_bytes()).hexdigest() != HASHES[name]:
        raise ValueError(f"Checksum failure for {name}")
    return path


def distances(z, om, curvature, order=40):
    # curvature is -Omega_k, positive for the closed model.
    nodes, weights = np.polynomial.legendre.leggauss(order)
    u = 1 + z[:, None] * (1 + nodes) / 2
    e2 = 1 + om * (u**3 - 1) - curvature * (u**2 - 1)
    radial = z * ((1 / np.sqrt(e2)) @ weights) / 2
    return radial * np.sinc(np.sqrt(curvature) * radial / np.pi)


def dust(z, y):
    # Mattig transverse distance divided by y=Omega_m^(-1/2).
    # The free magnitude offset absorbs this scale, including as y -> 0.
    s = np.sqrt(y*y + z)
    return 2*z*(1 + y*(s-y)) / ((s+y)*(1+z))


def residual_plot(z, obs, cov, whiten, result):
    """Show residuals to the fitted closed model. Fits use unbinned data."""
    norm = whiten(np.ones(len(z)))
    precision = norm @ norm

    def intercept(dm):
        return norm @ whiten(obs - 5*np.log10(dm)) / precision

    om = result["closed"]["Omega_m"]
    dm = distances(z, om, 0.001)
    offset = intercept(dm)
    residual = obs - offset - 5*np.log10(dm)
    bins = np.geomspace(.01, 2.3, 18)
    idx = np.digitize(z, bins)
    weights = (idx == np.unique(idx)[:, None]).astype(float)
    weights /= weights.sum(axis=1, keepdims=True)
    errors = np.sqrt(np.diag(weights @ cov @ weights.T) - 1 / precision)
    x = np.geomspace(z.min(), z.max(), 301)
    dust_curve = (5*np.log10(dust(x, 1.) / distances(x, om, 0.001))
                  + intercept(dust(z, 1.)) - offset)
    fig, ax = plt.subplots(figsize=(6.4, 2.25), layout="constrained")
    ax.axhline(0, color="#087875", lw=1.8, label="Both closed futures")
    ax.plot(x, dust_curve, color="#b04a15", lw=1.6, label="Dust (flat limit)")
    ax.errorbar(np.exp(weights @ np.log(z)), weights @ residual, errors, fmt="o",
                ms=3.5, capsize=2, color="#1a2f48", label="Pantheon+")
    ax.set(xscale="log", xlabel="Redshift", ylabel="Residual (mag)", xlim=(.01, 2.35))
    ax.set_xticks([.01, .03, .1, .3, 1, 2], ["0.01", "0.03", "0.1", "0.3", "1", "2"])
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    fig.savefig(ROOT / "residuals.pdf", metadata={"CreationDate": None})
    plt.close(fig)


def main():
    table, matrix = map(source, HASHES)
    z, hel, mag = np.loadtxt(table, skiprows=1, usecols=(2, 6, 8), unpack=True)
    raw = np.fromfile(matrix, sep=" ")
    assert raw[0] == len(z)
    keep = z > 0.01
    cov = raw[1:].reshape(len(z), len(z))[np.ix_(keep, keep)]
    assert np.max(np.abs(cov-cov.T)) < 1e-7
    chol = cholesky((cov + cov.T)/2, lower=True)
    z, hel, mag = z[keep], hel[keep], mag[keep]
    n = len(z)

    def whiten(v):
        return solve_triangular(chol, v, lower=True, check_finite=False)

    unit = whiten(np.ones(n))
    unit /= np.linalg.norm(unit)
    obs = mag - 5*np.log10(1+hel)

    def score(dm):
        v = whiten(obs[:, None] - 5*np.log10(dm.reshape(n, -1)))
        v -= unit[:, None] * (unit @ v)
        return np.sum(v*v, axis=0)

    result = dict(release=BASE, sha256=HASHES, rows=n, z_range=[z.min(), z.max()])
    for label, curvature in [("flat", 0.), ("closed", 0.001)]:
        def objective(om):
            return score(distances(z, om, curvature))[0]
        opt = minimize_scalar(objective, bounds=(0.05, 0.95), method="bounded",
                              options={"xatol": 1e-10})
        assert opt.success
        om = opt.x
        def edge(x):
            return objective(x) - opt.fun - 1
        result[label] = dict(Omega_k=-curvature, Omega_m=om, chi2=opt.fun, dof=n-2,
                             profile_interval=[brentq(edge, .05, om), brentq(edge, om, .95)])
        assert np.allclose(distances(z, om, curvature), distances(z, om, curvature, 80),
                           atol=0, rtol=1e-11)

    for y in [0.1, 0.5, 0.9, 1.]:
        assert np.allclose(y*dust(z, y), distances(z, y**-2, y**-2-1, 160),
                           atol=0, rtol=1e-10)
    grid = np.linspace(0, 1, 4001)
    scores = np.concatenate([score(dust(z[:, None], chunk))
                             for chunk in np.array_split(grid, 32)])
    assert scores.argmin() == len(grid)-1
    result["dust"] = dict(grid_size=len(grid), best_y=grid[-1], chi2=scores[-1],
                          delta_vs_flat=scores[-1]-result["flat"]["chi2"],
                          fixed_EdS_dof=n-1, fixed_EdS_tail=chi2.sf(scores[-1], n-1))
    residual_plot(z, obs, cov, whiten, result)
    output = json.dumps(result, indent=2, allow_nan=False)
    (ROOT / "results.json").write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    with threadpool_limits(limits=1, user_api="blas"):
        main()
