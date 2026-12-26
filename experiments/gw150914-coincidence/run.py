"""Compare a known event with real-noise controls; no waveform templates.

Run from any directory: python experiments/gw150914-coincidence/run.py
The empirical ranks are descriptive, not calibrated discovery p-values.
"""

from pathlib import Path
import csv
import hashlib
import json
import platform

import h5py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import requests
import scipy
from scipy import signal


ROOT = Path(__file__).resolve().parent


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_observations(config):
    cache = ROOT / "data"
    cache.mkdir(exist_ok=True)
    metadata_path = cache / "event.json"
    if not metadata_path.exists():
        response = requests.get(config["event_api"], timeout=60)
        response.raise_for_status()
        write_json(metadata_path, response.json())
    event = next(iter(json.loads(metadata_path.read_text())["events"].values()))
    observations, provenance = {}, {}
    for detector in ("H1", "L1"):
        record, = [r for r in event["strain"] if r["detector"] == detector
                   and r["format"] == "hdf5"
                   and r["duration"] == config["duration_seconds"]
                   and r["sampling_rate"] == config["sample_rate_hz"]]
        path = cache / Path(record["url"]).name
        if not path.exists():
            print(f"Downloading measured {detector} strain", flush=True)
            response = requests.get(record["url"], timeout=60)
            response.raise_for_status()
            temporary = path.with_suffix(".part")
            temporary.write_bytes(response.content)
            temporary.replace(path)
        with h5py.File(path, "r") as handle:
            dataset = handle["strain/Strain"]
            values = dataset[:].astype(float)
            start = float(dataset.attrs["Xstart"])
            fs = 1 / float(dataset.attrs["Xspacing"])
            quality = handle["quality/simple/DQmask"][:].astype(int)
            injections = handle["quality/injections/Injmask"][:].astype(int)
        # DATA + all three burst categories; no transient hardware injections.
        if not np.all((quality & 113) == 113):
            raise ValueError(f"{detector}: data/burst quality flags fail")
        if not np.all((injections & 7) == 7):
            raise ValueError(f"{detector}: transient hardware injection flag")
        if not np.all(np.isfinite(values)) or not np.isclose(fs, config["sample_rate_hz"]):
            raise ValueError(f"{detector}: invalid strain or sample rate")
        if len(values) != round(fs * config["duration_seconds"]):
            raise ValueError(f"{detector}: unexpected data length")
        observations[detector] = (values, start, fs)
        provenance[detector] = {
            "url": record["url"], "sha256": sha256(path),
            "start_gps": start, "samples": len(values), "sample_rate_hz": fs,
            "dqmask_values": np.unique(quality).tolist(),
            "injection_mask_values": np.unique(injections).tolist(),
            "required_dq_bits": [0, 4, 5, 6],
            "required_no_injection_bits": [0, 1, 2],
        }
    return float(event["GPS"]), observations, provenance, sha256(metadata_path)


def condition(values, start, fs, event_gps, config):
    relative_time = start - event_gps + np.arange(len(values)) / fs
    guard = config["event_exclusion_seconds"]
    nperseg = round(config["psd_segment_seconds"] * fs)
    noverlap = round(nperseg * config["psd_overlap_fraction"])
    estimates = []
    for mask in (relative_time < -guard, relative_time > guard):
        off_source = values[mask]
        if len(off_source) < nperseg:
            raise ValueError("Not enough off-source data to estimate noise")
        frequencies, density = signal.welch(
            off_source, fs=fs, nperseg=nperseg, noverlap=noverlap,
            average="median", detrend="constant",
        )
        estimates.append(density)
    psd = np.mean(estimates, axis=0)
    fft_frequencies = np.fft.rfftfreq(len(values), 1 / fs)
    interpolated = np.interp(fft_frequencies, frequencies, psd)
    if np.any(interpolated <= 0):
        raise ValueError("Noise spectrum is not strictly positive")
    tapered = (values - np.mean(values)) * signal.windows.tukey(
        len(values), alpha=config["fft_taper_fraction"]
    )
    white = np.fft.irfft(np.fft.rfft(tapered) / np.sqrt(interpolated), n=len(values))
    sos = signal.butter(config["filter_order"], config["band_hz"],
                        btype="bandpass", fs=fs, output="sos")
    conditioned = signal.sosfiltfilt(sos, white)
    edge = config["edge_exclusion_seconds"]
    valid = ((np.abs(relative_time) > guard)
             & (relative_time > relative_time[0] + edge)
             & (relative_time < relative_time[-1] - edge))
    return conditioned / np.std(conditioned[valid])


def compare(h, l, h_index, l_index, length, lags):
    """H(t) vs L(t+lag), with sign and lag optimized identically for controls."""
    x = h[h_index:h_index + length].copy()
    x -= np.mean(x)
    padded = l[l_index + lags[0]:l_index + lags[-1] + length]
    if len(x) != length or len(padded) != length + lags[-1] - lags[0]:
        raise ValueError("Comparison window exceeds data bounds")
    products = signal.correlate(padded, x, mode="valid", method="direct") / length
    best = int(np.argmax(np.abs(products)))
    lag = int(lags[best])
    y = l[l_index + lag:l_index + lag + length]
    return {
        "score": float(abs(products[best])),
        "correlation_at_best_score": float(np.corrcoef(x, y)[0, 1]),
        "lag_samples": lag,
        "sign": 1 if products[best] >= 0 else -1,
    }


def run():
    config_path = ROOT / "config.json"
    config = json.loads(config_path.read_text())
    event_gps, observations, provenance, metadata_hash = load_observations(config)
    h_raw, start, fs = observations["H1"]
    l_raw, l_start, l_fs = observations["L1"]
    if start != l_start or fs != l_fs or len(h_raw) != len(l_raw):
        raise ValueError("Detector time grids differ")
    h = condition(h_raw, start, fs, event_gps, config)
    l = condition(l_raw, start, fs, event_gps, config)
    length = round(config["window_duration_seconds"] * fs)
    max_lag = int(np.floor(config["maximum_lag_seconds"] * fs))
    lags = np.arange(-max_lag, max_lag + 1)
    event_index = round((event_gps - start + config["window_start_relative_seconds"]) * fs)
    event_result = compare(h, l, event_index, event_index, length, lags)
    event_result["h1_arrival_after_l1_ms"] = -event_result["lag_samples"] / fs * 1000

    edge = round(config["edge_exclusion_seconds"] * fs)
    spacing = round(config["control_spacing_seconds"] * fs)
    indices = np.arange(edge + max_lag, len(h) - edge - length - max_lag, spacing)
    # Every sample of both comparison windows must be outside the event guard.
    guard = config["event_exclusion_seconds"]
    indices = [int(i) for i in indices
               if start + (i + length + max_lag) / fs < event_gps - guard
               or start + (i - max_lag) / fs > event_gps + guard]
    rows = []
    for kind in ("same_time_noise", "mismatched_noise"):
        pairs = [(i, i) for i in indices] if kind == "same_time_noise" else [
            (i, j) for i in indices for j in indices
            if abs(i - j) / fs >= config["minimum_mismatched_separation_seconds"]
        ]
        for i, j in pairs:
            result = compare(h, l, i, j, length, lags)
            rows.append({"kind": kind, "h1_start_relative_seconds": start - event_gps + i / fs,
                         "l1_start_relative_seconds": start - event_gps + j / fs, **result})
    backgrounds = {}
    for kind in ("same_time_noise", "mismatched_noise"):
        scores = np.array([row["score"] for row in rows if row["kind"] == kind])
        count = int(np.sum(scores >= event_result["score"]))
        backgrounds[kind] = {
            "comparisons": len(scores), "at_least_event_score": count,
            "maximum_score": float(np.max(scores)), "median_score": float(np.median(scores)),
            "plus_one_exceedance_fraction": (1 + count) / (1 + len(scores)),
        }
    output = ROOT / "results"
    output.mkdir(exist_ok=True)
    with (output / "controls.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "event": config["event"], "event_gps": event_gps,
        "config": config, "config_sha256": sha256(config_path),
        "event_metadata_sha256": metadata_hash, "data": provenance,
        "software": {"python": platform.python_version(), "numpy": np.__version__,
                     "scipy": scipy.__version__, "h5py": h5py.__version__,
                     "matplotlib": matplotlib.__version__, "requests": requests.__version__},
        "event_result": event_result, "backgrounds": backgrounds,
        "interpretation": "Descriptive known-event comparison. Reused noise windows are dependent; "
                          "exceedance fractions are not discovery p-values or false-alarm rates. "
                          "No black-hole interior parameters are inferred.",
    }
    write_json(output / "summary.json", summary)
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), layout="constrained")
    t = start - event_gps + (event_index + np.arange(length)) / fs
    lag = event_result["lag_samples"]
    axes[0].plot(t, h[event_index:event_index + length], label="Hanford")
    axes[0].plot(t, event_result["sign"] * l[event_index + lag:event_index + lag + length],
                 alpha=0.8, label="Livingston (optimized sign and delay)")
    axes[0].set(xlabel="Seconds relative to catalog event GPS", ylabel="Off-source noise RMS units",
                title=f"Measured GW150914 strain, {config['band_hz'][0]}–{config['band_hz'][1]} Hz")
    axes[0].legend()
    for kind in backgrounds:
        scores = [row["score"] for row in rows if row["kind"] == kind]
        axes[1].hist(scores, bins=40, density=True, histtype="step", label=kind.replace("_", " "))
    axes[1].axvline(event_result["score"], color="black", linestyle="--", label="Known event")
    axes[1].set(xlabel="Maximum absolute cross-power over permitted delays", ylabel="Density",
                title="Real-noise controls; identical delay and sign optimization")
    axes[1].legend()
    fig.savefig(output / "coincidence.png", dpi=180)
    plt.close(fig)
    print(json.dumps({"event_result": event_result, "backgrounds": backgrounds}, indent=2))


if __name__ == "__main__":
    run()
