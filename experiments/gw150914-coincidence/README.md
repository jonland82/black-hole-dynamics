# GW150914: a first experiment with observed strain

Question: does a simple two-detector cross-power statistic separate the known
GW150914 transient from neighboring stretches of measured detector noise?

This is a retrospective reproduction and pipeline check, not a new detection
or a test of the repository's interior models. No simulated signals, waveform
templates, machine learning, mass estimates, or interior labels enter this analysis.
The event and its approximate time were selected from a published catalog.
The settings were written before this script's first run, but the published
event was already known; this is not a blind or independently preregistered test.

## Run

From the repository root:

```sh
python -m pip install -r experiments/gw150914-coincidence/requirements.txt
python experiments/gw150914-coincidence/run.py
python experiments/gw150914-coincidence/check_sensitivity.py
```

The first run downloads two 32-second, 4096 Hz HDF5 strain records and event
metadata from GWOSC. Subsequent runs reuse the local `data/` cache, which is
excluded from Git. Source URLs and SHA-256 checksums, configuration, software
versions, and quality-mask values are recorded in `results/summary.json`.

## Method

All baseline choices are in `config.json`.

1. Require finite strain, matching detector time grids, passing data and burst
   quality categories, and flags indicating no transient hardware injections.
   Continuous hardware injections are not vetoed: the Livingston record reports
   an active continuous-wave injection flag. The complete flag values are saved.
2. Estimate each detector's noise spectrum from data more than two seconds
   outside the event, using median Welch spectra on each side and their average.
3. Apply a record-edge taper, FFT whitening, and a zero-phase 35–350 Hz
   Butterworth bandpass. Scale each stream by its off-event standard deviation,
   excluding two seconds at the record edges. The resulting amplitudes are
   noise RMS units, not the original strain units.
4. At catalog GPS 1126259462.4, compare a window from -0.20 to +0.05 seconds.
   Search both signs and all sample delays up to 10 milliseconds.
5. Apply exactly the same search to same-time noise windows and to mismatched
   detector windows separated by at least one second. Control windows are spaced
   by half a second and entirely outside the event exclusion interval.

For conditioned streams H and L, the score is

$$
T(i,j)=\max_{|k|\leq40}
\left|\frac{1}{n}\sum_{m=0}^{n-1}
\bigl[H_{i+m}-\overline H_i\bigr]L_{j+k+m}\right|,
\qquad n=1024.
$$

The statistic rewards coincident power and waveform agreement. It is not a
matched-filter signal-to-noise ratio or a local Pearson correlation. The latter
is recorded separately at the best-scoring delay. A negative optimized lag means
Hanford receives the feature later than Livingston.

## Baseline result

| Comparison | Count | Maximum score | Scores at least as large as event |
|---|---:|---:|---:|
| Known event | 1 | 1.825858 | — |
| Same-time noise | 48 | 0.306602 | 0 |
| Mismatched noise | 2164 | 0.383617 | 0 |

The best delay is 30 samples, or 7.324 ms with Hanford later. The Pearson
correlation before sign inversion is -0.643454. This is a coarse agreement check
against the published arrival ordering, not a precision delay measurement.

![Measured strain and real-noise controls](results/coincidence.png)

Full control scores are in `results/controls.csv`. The summary also records
the bookkeeping fraction `(exceedances + 1) / (comparisons + 1)`. These fractions
are descriptive ranks, not calibrated p-values or false-alarm rates. Mismatched
pairs reuse the same 48 noise windows and are strongly dependent. Two thousand
pairs do not constitute two thousand independent observations.

## Robustness and limits

`check_sensitivity.py` repeats the event and same-time controls for all nine
combinations of three bands (35–350, 45–300, 50–250 Hz) and three window durations
(0.15, 0.25, 0.35 seconds), keeping the endpoint at +0.05 seconds. It saves every
variant in `results/sensitivity.csv` and checks the correlation implementation
against direct dot products on the observed event. This is an exploratory
sensitivity check performed after seeing the baseline, not nine independent tests.
In this run, the event exceeded every same-time control in all nine variants;
all nine selected the same 30-sample arrival delay. This does not account for
alternative processing choices outside the reported grid.

The data contain the event plus detector noise. Whitening and band selection
are analysis assumptions, and zero-phase filtering mixes information across time.
In particular, this processing must not be used to claim a precise ringdown onset
or a signal before merger. The shared noise-spectrum estimate also introduces
dependence. Only a short surrounding interval is analyzed; the experiment does
not measure the rate of rare glitches across an observing run. Calibration
uncertainty is not propagated.

The conclusion supported here is that this known event stands out under this
specified statistic and these local controls. It does not establish a new
astrophysical discovery, a departure from GR, or an interior reconstruction.

## Moving toward a new observational test

Before applying a new statistic to unseen events, write down the measured
quantity, comparison model, exclusions, and a result that would count against
the hypothesis. Freeze analysis choices on this development event. Use a
disjoint real-noise interval to choose any decision threshold, then evaluate
unchanged settings on held-out events and controls, recording failures too.
Compare with an established simple estimator before adding machine learning.
Any claim about interior physics additionally needs a prediction for measured
exterior data that differs from competing models.

## Data and attribution

This analysis uses public strain supplied by the Gravitational Wave Open Science
Center, a service of the LIGO Scientific Collaboration, Virgo Collaboration, and
KAGRA. GWOSC data are licensed CC BY 4.0; processing here includes whitening,
filtering, rescaling, and time/sign alignment.

- [GWTC-1 GW150914 event and strain files](https://gwosc.org/eventapi/html/GWTC-1-confident/GW150914/v3/).
- [GW150914 observation and original release](https://gwosc.org/events/GW150914/),
  DOI [10.7935/K5MW2F23](https://doi.org/10.7935/K5MW2F23).
- Abbott et al., *Open data from the first and second observing runs of Advanced
  LIGO and Advanced Virgo*, SoftwareX 13 (2021), 100658,
  [DOI](https://doi.org/10.1016/j.softx.2021.100658).
- [Quality flags and hardware injections](https://gwosc.org/techdetails/).
- [GWOSC acknowledgements and funding information](https://gwosc.org/acknowledgement/).
