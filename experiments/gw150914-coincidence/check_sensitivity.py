"""Exploratory robustness check on measured data, keeping every variant."""

import csv
import json

import numpy as np

from run import ROOT, compare, condition, load_observations


def main():
    baseline = json.loads((ROOT / "config.json").read_text())
    event, observations, _, _ = load_observations(baseline)
    h_raw, start, fs = observations["H1"]
    l_raw, _, _ = observations["L1"]
    max_lag = int(np.floor(baseline["maximum_lag_seconds"] * fs))
    lags = np.arange(-max_lag, max_lag + 1)
    rows = []
    for band in ([35, 350], [45, 300], [50, 250]):
        config = {**baseline, "band_hz": band}
        h = condition(h_raw, start, fs, event, config)
        l = condition(l_raw, start, fs, event, config)
        for duration in (0.15, 0.25, 0.35):
            length = round(duration * fs)
            # Keep the endpoint at +0.05 s and change the starting time.
            event_index = round((event - start + 0.05 - duration) * fs)
            result = compare(h, l, event_index, event_index, length, lags)
            # Independent direct-dot verification on real data of every lag.
            x = h[event_index:event_index + length]
            x = x - np.mean(x)
            direct_scores = [abs(np.mean(x * l[event_index + k:event_index + k + length]))
                             for k in lags]
            np.testing.assert_allclose(result["score"], max(direct_scores), rtol=1e-12)
            assert result["lag_samples"] == lags[int(np.argmax(direct_scores))]
            edge = round(config["edge_exclusion_seconds"] * fs)
            step = round(config["control_spacing_seconds"] * fs)
            guard = config["event_exclusion_seconds"]
            scores = []
            for i in range(edge + max_lag, len(h) - edge - length - max_lag, step):
                if (start + (i + length + max_lag) / fs < event - guard
                        or start + (i - max_lag) / fs > event + guard):
                    scores.append(compare(h, l, i, i, length, lags)["score"])
            rows.append({
                "band_low_hz": band[0], "band_high_hz": band[1],
                "duration_seconds": duration, "event_score": result["score"],
                "h1_arrival_after_l1_ms": -result["lag_samples"] / fs * 1000,
                "same_time_controls": len(scores),
                "maximum_control_score": max(scores),
                "controls_at_least_event": sum(s >= result["score"] for s in scores),
            })
    output = ROOT / "results" / "sensitivity.csv"
    output.parent.mkdir(exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
