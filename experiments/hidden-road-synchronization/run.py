"""Synthetic hidden-geometry experiment, using topology and node arrival times."""
from pathlib import Path
from itertools import product
import json
import platform
import numpy as np
import scipy
from scipy.special import ellipk
from scipy.optimize import least_squares
from scipy.integrate import quad
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
SEEDS = range(12)
TRAIN_ENERGIES = np.array([1.5, 2.5, 4., 6.])
INTERPOLATION = np.array([1.8, 3.2, 5.])
EXTRAPOLATION = np.array([.99, 8.])
NOISE = .01
GAUSS_X, GAUSS_W = np.polynomial.legendre.leggauss(64)
GAUSS_S = (GAUSS_X + 1)/2


def actual_time(energy, length, barrier, shape=2):
    if shape == 2:
        return edge_time(energy, length, barrier)
    energy, length, barrier = np.broadcast_arrays(energy, length, barrier)
    profile = np.sin(np.pi*GAUSS_S)**shape
    return length * np.sum((GAUSS_W/2) / np.sqrt(
        2*(energy[..., None]-barrier[..., None]*profile)), axis=-1)


def edge_time(energy, length, barrier):
    """Unit mass, U(s)=barrier*sin(pi*s)^2, ds_phys=length*ds."""
    return length * (2 / np.pi) * ellipk(barrier / energy) / np.sqrt(2 * energy)


def network():
    layers = [[0]] + [list(range(1+4*k, 5+4*k)) for k in range(4)] + [[17]]
    edges = [(a, b) for left, right in zip(layers[:-1], layers[1:])
             for a in left for b in right]
    lookup = {edge: j for j, edge in enumerate(edges)}
    routes = []
    for middle in product(*layers[1:-1]):
        nodes = (0,) + middle + (17,)
        routes.append([lookup[(a, b)] for a, b in zip(nodes[:-1], nodes[1:])])
    return edges, np.array(routes)


def basis(energy):
    energy = np.asarray(energy)
    return np.column_stack([energy**(-.5-k) for k in range(3)])


def fit_models(route_ids, routes, edge_count, true_lengths, true_barriers, rng,
               shape=2, noise=NOISE):
    observed = [[] for _ in range(edge_count)]
    # Recorded node timestamps give edge transit times by differencing.
    for route in routes[route_ids]:
        for energy in TRAIN_ENERGIES:
            times = actual_time(energy, true_lengths[route], true_barriers[route], shape)
            increments = times * (1 + rng.normal(0, noise, len(route)))
            for edge, dt in zip(route, increments):
                observed[edge].append((energy, dt))
    constant, speed, poly, lengths, barriers = [], [], [], [], []
    for obs in observed:
        obs = np.array(obs)
        assert len(obs) > 0
        e, y = obs.T
        constant.append(y.mean())
        f = 1 / np.sqrt(2*e)
        speed.append(np.dot(f, y)/np.dot(f, f))
        poly.append(np.linalg.lstsq(basis(e), y, rcond=None)[0])
        scale = np.median(y)
        initial_length = np.median(y*np.sqrt(2*e))
        def residual(p):
            return (edge_time(e, p[0], p[1])-y)/scale
        fit = least_squares(residual, [initial_length, .4],
                            bounds=([.001, 0], [1000, 1.45]),
                            ftol=1e-9, xtol=1e-9, gtol=1e-9)
        assert fit.success
        lengths.append(fit.x[0])
        barriers.append(fit.x[1])
    return dict(constant=np.array(constant), speed=np.array(speed),
                poly=np.array(poly), lengths=np.array(lengths), barriers=np.array(barriers))


def predict(models, routes, energies):
    ee, rr = np.meshgrid(energies, np.arange(len(routes)), indexing="ij")
    e = ee.ravel()
    r = routes[rr.ravel()]
    truth_keys = (e, r)
    physics = edge_time(e[:, None], models["lengths"][r], models["barriers"][r]).sum(axis=1)
    # A fitted barrier above the test energy predicts no forward passage.
    physics[~np.isfinite(physics)] = np.inf
    empirical_edges = basis(e) @ models["poly"].T
    empirical = np.take_along_axis(empirical_edges, r, axis=1).sum(axis=1)
    return truth_keys, {
        "topology_edge_means": models["constant"][r].sum(axis=1),
        "speed_only": models["speed"][r].sum(axis=1)/np.sqrt(2*e),
        "data_driven_energy_basis": empirical,
        "conservative_hidden_geometry": physics}


def synchronization_metrics(true_times, predictions, rng):
    # All pairs use the SAME energy. They are not chosen to synchronize.
    i = rng.integers(0, len(true_times), 2000)
    j = rng.integers(0, len(true_times), 2000)
    keep = i != j
    i, j = i[keep], j[keep]
    relative_gap = abs(true_times[i]-true_times[j])/((true_times[i]+true_times[j])/2)
    labels = relative_gap <= .03
    out = {}
    for name, times in predictions.items():
        predicted_gap = abs(times[i]-times[j])/((times[i]+times[j])/2)
        decision = predicted_gap <= .03
        tp = np.sum(decision & labels)
        out[name] = dict(precision=float(tp/max(1, decision.sum())),
                         recall=float(tp/max(1, labels.sum())),
                         gap_mae=float(np.mean(abs(predicted_gap-relative_gap))))
    return dict(pair_count=len(i), true_sync_fraction=float(labels.mean()),
                same_energy_always_sync_precision=float(labels.mean()), models=out)


def one_seed(seed, shape=2, noise=NOISE):
    rng = np.random.default_rng(seed)
    edges, routes = network()
    # Hidden winding determines arc length. Detailed curves are not identifiable.
    lengths = rng.uniform(20, 100, len(edges))
    barriers = rng.uniform(0, .9, len(edges))
    permutation = rng.permutation(len(routes))
    train, test = permutation[:160], permutation[160:]
    assert not set(train).intersection(test)
    models = fit_models(train, routes, len(edges), lengths, barriers, rng, shape, noise)
    result = dict(seed=seed, true_potential_shape_power=shape, timing_noise=noise,
                  edge_count=len(edges), train_routes=len(train),
                  test_routes=len(test),
                  hidden_length_relative_mae=float(np.mean(abs(models["lengths"]/lengths-1))),
                  hidden_barrier_mae=float(np.mean(abs(models["barriers"]-barriers))))
    for split, energies in [("interpolation", INTERPOLATION),
                            ("extrapolation", EXTRAPOLATION)]:
        (e, r), estimates = predict(models, routes[test], energies)
        truth = actual_time(e[:, None], lengths[r], barriers[r], shape).sum(axis=1)
        result[split] = {}
        for name, pred in estimates.items():
            finite = np.isfinite(pred)
            result[split][name] = dict(
                finite_prediction_fraction=float(finite.mean()),
                mae=float(np.mean(abs(pred[finite]-truth[finite]))),
                relative_mae=float(np.mean(abs(pred[finite]/truth[finite]-1))))
    (_, _), estimates = predict(models, routes[test], np.array([3.2]))
    truth = actual_time(3.2, lengths[routes[test]], barriers[routes[test]], shape).sum(axis=1)
    result["synchronization"] = synchronization_metrics(truth, estimates, rng)
    # Calibrate one pair to finish together at one energy, then change energy.
    ra, rb = routes[test[:2]]
    reference = 3.2
    ta = actual_time(reference, lengths[ra], barriers[ra], shape).sum()
    tb = actual_time(reference, lengths[rb], barriers[rb], shape).sum()
    factor = ta/tb
    gaps = []
    for energy in [.99, 1.8, 3.2, 8.]:
        a = actual_time(energy, lengths[ra], barriers[ra], shape).sum()
        b = actual_time(energy, lengths[rb]*factor, barriers[rb], shape).sum()
        gaps.append(dict(energy=energy, relative_gap=float(abs(a-b)/((a+b)/2))))
    result["one_energy_calibration"] = gaps
    return result


def identifiability():
    # One-energy data admit an entire family of equally exact geometries.
    e0, l0, b0 = 3.2, 60., .5
    t0 = edge_time(e0, l0, b0)
    alternatives = []
    for barrier in [0., .5, .9]:
        length = t0/edge_time(e0, 1., barrier)
        alternatives.append(dict(length=float(length), barrier=barrier,
                                 training_time=float(edge_time(e0, length, barrier)),
                                 low_energy_time=float(edge_time(.99, length, barrier))))
    return alternatives


def matched_dynamics():
    # The paper's independent runner model, with physical lane lengths 110/100.
    energy = 1.
    def time(e):
        return quad(lambda s: 1/np.sqrt(2*(e-.4*np.sin(np.pi*s)**2)), 0, 1)[0]
    t = time(energy)
    return dict(lane_lengths=[110, 100], normalized_energy=energy,
                common_time=t, independent_10_percent_energy_perturbation_time=time(1.1),
                perturbed_relative_time_difference=abs(time(1.1)-t)/t,
                reason="Same normalized equation and initial energy imply same progress; physical energies per mass scale as lane length squared.")


def main():
    # Independent numerical check of the analytic edge-time expression.
    numeric = quad(lambda s: 60/np.sqrt(2*(2-.7*np.sin(np.pi*s)**2)), 0, 1)[0]
    assert np.isclose(numeric, edge_time(2, 60, .7), rtol=1e-10)
    rows = [one_seed(seed) for seed in SEEDS]
    controls = {
        "wrong_potential_shape": [one_seed(seed, shape=4) for seed in SEEDS],
        "five_percent_noise": [one_seed(seed, noise=.05) for seed in SEEDS],
        "noiseless": [one_seed(seed, noise=0) for seed in range(2)]}
    assert all(r["hidden_length_relative_mae"] < 1e-6
               for r in controls["noiseless"])
    ambiguity = identifiability()
    assert np.ptp([x["training_time"] for x in ambiguity]) < 1e-10
    names = list(rows[0]["interpolation"])
    summary = {}
    for split in ["interpolation", "extrapolation"]:
        summary[split] = {}
        for name in names:
            values = [r[split][name]["relative_mae"] for r in rows]
            summary[split][name] = dict(mean_relative_mae=float(np.mean(values)),
                                        min_relative_mae=float(min(values)),
                                        max_relative_mae=float(max(values)))
    result = dict(settings=dict(seeds=list(SEEDS), train_energies=TRAIN_ENERGIES.tolist(),
                                test_interpolation_energies=INTERPOLATION.tolist(),
                                test_extrapolation_energies=EXTRAPOLATION.tolist(),
                                timing_noise_fraction=NOISE, synchronization_tolerance=.03,
                                scipy=scipy.__version__, numpy=np.__version__,
                                python=platform.python_version()),
                  summary=summary, trials=rows, controls=controls,
                  single_energy_nonidentifiability=ambiguity,
                  matched_normalized_dynamics=matched_dynamics())
    (ROOT/"results.json").write_text(json.dumps(result, indent=2, allow_nan=False))
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.3))
    labels = ["Edge means", "Speed only", "Energy basis", "Hidden geometry"]
    for ax, split in zip(axes[:2], ["interpolation", "extrapolation"]):
        values = np.array([[r[split][name]["relative_mae"]*100 for name in names] for r in rows])
        ax.bar(range(4), values.mean(axis=0), color=["#8494a8","#647ca2","#ce9c4f","#247e83"])
        for line in values:
            ax.scatter(range(4), line, s=8, color="black", alpha=.35)
        ax.set_xticks(range(4), labels, rotation=30, ha="right")
        ax.set_ylabel("Mean absolute relative arrival error (%)")
        ax.set_title("Unseen routes / "+split)
    for r in rows:
        x = [v["energy"] for v in r["one_energy_calibration"]]
        y = [v["relative_gap"]*100 for v in r["one_energy_calibration"]]
        axes[2].plot(x, y, alpha=.5)
    axes[2].axvline(3.2, color="black", linestyle=":", label="Calibration energy")
    axes[2].set(xlabel="Conserved specific energy (model units)",
                ylabel="Relative finish-time gap (%)", title="A shared finish at one energy")
    axes[2].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(ROOT/"results.png", dpi=180)
    plt.close(fig)
    print(json.dumps(summary, indent=2))
    print("Mean hidden length error:",np.mean([r["hidden_length_relative_mae"] for r in rows]))
    print("Mean barrier error:",np.mean([r["hidden_barrier_mae"] for r in rows]))
    print("Mean same-energy synchronization prevalence:",
          np.mean([r["synchronization"]["true_sync_fraction"] for r in rows]))
    for name in names:
        print(name, "sync precision/recall:",
              np.mean([r["synchronization"]["models"][name]["precision"] for r in rows]),
              np.mean([r["synchronization"]["models"][name]["recall"] for r in rows]))
    for condition, trials in controls.items():
        print(condition)
        for name in names:
            print(name, "interpolation/extrapolation relative MAE:",
                  np.mean([r["interpolation"][name]["relative_mae"] for r in trials]),
                  np.mean([r["extrapolation"][name]["relative_mae"] for r in trials]),
                  "extrapolation finite coverage:",
                  np.mean([r["extrapolation"][name]["finite_prediction_fraction"] for r in trials]))


if __name__ == "__main__":
    main()
