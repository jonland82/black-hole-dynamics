# Testing a shared future boundary

[Connectedness proof](connected.pdf) · [Clock and trapping bounds](clock-note.pdf) · [Lifetime plot](clock.pdf) · [GW241011 plot](quadrupoles.pdf)

## What the observations can identify

The [two-page note](connected.pdf) ([source](connected.tex)) gives a sufficient condition for a single connected future. It assumes a connected globally hyperbolic spacetime with compact Cauchy surfaces and a Hausdorff future chronological completion. The proof takes the intersection of closures of successively later portions of spacetime. The key step is showing that arbitrarily late events have a subsequence converging to a terminal past. The topology results used here are summarized in [Aké Hau, Burgos and Solis, Theorems 2 and 3](https://arxiv.org/pdf/2205.07148). No claim of priority is intended.

Page 2 compares two homogeneous general-relativistic cosmologies with identical pasts. One has a single future endpoint and the other has a three-sphere of endpoints. Both have one connected component. For the [Pantheon+ distance experiment](../boundary-distances/results.json) the likelihoods are identical at equal observed parameters. This exact equality follows from the distance integrals, without a new fit. This argument leaves open whether realistic collapse satisfies the global hypotheses and which dynamics could yield an independent observable.

The [common-phase model](../../papers/collapse-phase/collapse-phase.tex) imposes an everywhere temporal dust development angle. The [future-boundary model](../../papers/collapse-phase/future-boundary.tex) classifies endpoints by their chronological pasts. The [six-page note](clock-note.pdf) ([source](clock-note.tex)) proposes a bound for the first and a relaxation of the clock assumption in the second for independent review.

## What the clock would require

A ball is called early when some comoving round sphere in it becomes future trapped before turnaround of the homogeneous exterior. In the simultaneous-bang recollapsing dust family, the critical comoving radius for such a ball under the global clock is approximately 0.92614 radians. At most four disjoint early balls fit on the original round three-sphere. This counts matched dust balls. Multiple trapped spheres in one ball are possible. A binary merger, a shadow measurement, and a dust ball are different things. Establishing five separate sites in the sense of the construction would test the global clock together with its astrophysical identification. The conclusion does not transfer directly to rotating mergers, a nonzero cosmological constant, or a model that becomes dust only later.

Relaxing the global clock allows arbitrarily small early examples. See page 4 for why the late-slab argument still gives a connected boundary subject to the chronological-boundary proof in Paper 07. A temporal function selected after the fact is weaker than demanding that the dust development angle itself be temporal.

## Reproduction

Run the following from this directory in Python 3 with numpy, scipy, matplotlib and mpmath, and a TeX distribution.

```sh
python clock.py
python threshold.py
python packing.py
pdflatex connected.tex
pdflatex connected.tex
pdflatex clock-note.tex
pdflatex clock-note.tex
```

- [clock.py](clock.py) tests the small-ball inequalities, writes [lifetime.csv](lifetime.csv) and the plot, and reads the [remnant table](../interior-admissibility/remnants.csv) and [distance fits](../boundary-distances/results.json). Converting catalog masses into time units only illustrates the scale.
- [threshold.py](threshold.py) finds the critical size by continuous optimization, then independently brackets it with monotone sums. With 8,000 radial cells the double precision bracket was 0.92601875 to 0.92636. The last digits of the optimizer estimate are not certified.
- [packing.py](packing.py) checks just the inequalities needed for the integer result. It uses mpmath interval endpoints at 40 decimal digits. The lower bound uses float64 arrays with outward nextafter guards for the endpoint conversions, products and differences. Selecting a phase via approximate scores for the upper bound is safe since any trial with positive H supplies a bound. This is an interval-assisted calculation, not a formally verified proof.

## What a quadrupole test could establish

In [Paper 09](../../papers/boundary-multipoles/boundary-multipoles.tex), each spinning component has a dimensionless quadrupole deviation d_i = kappa_i - 1. Introducing a locally constant boundary scalar and a matching rule gives the additional hypothesis m_i^2 d_i = b. Connectedness makes a locally constant scalar common. It does not supply that scalar, the physical matching equation, or a nonzero value. A regular isolated stationary vacuum Kerr black hole has d_i = 0. A nonzero b requires specifying which assumption is relaxed.

With q = m2/m1 <= 1, the proposed common area gives d1 - q^2 d2 = 0. An equal fractional shift gives d1 - d2 = 0. These conditions agree for equal masses and both include Kerr. The ratio q is the same in source and detector frames, so its use avoids converting a mass scale with an assumed cosmology. The multiplier 1/q^2 is a prediction of a nonzero common area, never a measured ratio of departures. A nearly zero secondary spin suppresses the effect of its quadrupole even with a large multiplier.

**Identifiability.** Suppose one theory associates b with a common boundary, while a second theory assigns an identical constant coefficient locally to each source. If they predict the same waveform h(theta,b), the same population and the same selection, then p(data | theta,b) agrees pointwise. Integrating against identical priors on the source parameters theta and b gives identical evidence for every dataset and any catalog size. No signal-to-noise improvement removes this equality. A local coefficient is an observational countermodel, not a demonstration of a complete alternative field theory. Distinguishing the origin of b would require another prediction, such as an independently derived relation with a second observable that the alternative cannot reproduce.

**Scope of the data.** Use the [GW241011 release](https://zenodo.org/records/17343574) and [LVK Section V.1 and Appendix F.1](https://arxiv.org/html/2510.26931v1). Precession matters for this system. A test that fixes the two shifts equal at the start cannot evaluate the unequal-mass relation. The [GWTC-4 parameterized tests](https://arxiv.org/abs/2603.19020) and [GW241011 multipole follow-up](https://arxiv.org/abs/2604.09828) also report consistency with Kerr. No detector strain was refitted here.

### Results for GW241011

The [joint draws](gw241011.csv) are 4,116 posterior samples from a **single** gravitational-wave event with both shifts free. The table gives equal-tailed 90% marginal intervals. Every derived quantity uses the paired values in each draw. See [full precision](quadrupoles.json).

| Quantity | Median | 5th to 95th percentile |
|---|---:|---:|
| Mass ratio q | 0.283 | 0.239 to 0.361 |
| Primary shift d1 | 0.095 | −0.724 to 0.919 |
| Secondary shift d2 | −2.35 | −441.21 to 434.05 |
| Predicted multiplier 1/q² | 12.52 | 7.65 to 17.55 |
| Shared-area residual d1 − q² d2 | 0.24 | −37.54 to 39.73 |
| Equal-shift residual d1 − d2 | 2.46 | −434.25 to 441.74 |

The primary reproduces the published result to rounding. The secondary spans nearly the full uniform prior range of −500 to 500. The two residuals use different scales, so their widths cannot rank the models.

![Joint samples and two predicted lines for GW241011](quadrupoles.png)

The teal line and band use the median and central 90% of 1/q² from the unrestricted fit. They illustrate how the prediction changes with mass ratio. The band is not a fit for the shifts. The right panel enlarges the origin. [Download plot](quadrupoles.pdf).

For an overlap check, restrict |d1| ≤ 2 and count draws within the same vertical half-width h of each law, using each draw's own q. The two strips have equal prior volume under the independent uniform priors on the shifts. For q ≥ 0.1, even the widest strip tested stays inside the prior limits because 2/0.1² + 80 = 280 < 500.

| h | Shared area | Equal shifts | Both | Area only | Equal only |
|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 9 | 3 | 4 | 6 |
| 2 | 13 | 15 | 8 | 5 | 7 |
| 5 | 50 | 43 | 40 | 10 | 3 |
| 10 | 106 | 105 | 99 | 7 | 6 |
| 20 | 185 | 204 | 183 | 2 | 21 |

The ordering changes with tolerance and the unmatched counts are small. These exploratory counts give no reliable preference. They are sensitive to finite sampling and the chosen cuts. They do not give Bayes factors for the exact laws. See [all widths and cuts](overlap.csv).

**A discriminating measurement.** For fixed q and primary shift d1 the predicted separation in the secondary is |d1|(1/q² − 1). At q = 0.283 and hypothetical d1 = 0.1 it is about 1.15. A useful observation would need both shifts constrained well enough to resolve that scale, with uncertainty in q and waveform systematics propagated. The next analysis would fit the two constrained waveforms and Kerr directly to strain with explicit priors. A stronger cross-event test would infer a single source-frame b on a training catalog and predict shifts in withheld events using their masses. This needs an explicit assumption of universality across events and redshift marginalization. It still would not by itself identify the topology.

### Data credit and reproduction

Data from the LIGO Scientific Collaboration, Virgo Collaboration and KAGRA Collaboration, [GW241011 and GW241110: Exploring Binary Formation and Fundamental Physics with Asymmetric, High-spin Black Hole Coalescences](https://doi.org/10.5281/zenodo.17343574), version 1, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The CSV selects the mass_ratio, dQuadMon1 and dQuadMon2 columns of the IMRPhenomXPHM resampled posterior used for Figure 9, preserving the rows and changing the column names and format. The derived tables, plots and interpretation here are our own.

Run `python quadrupoles.py` offline with NumPy and Matplotlib. To regenerate the CSV as well, install h5py and extract `data/spin_induced_quadrupole/GW241011_2params_posterior_samples.h5` from the release archive `GW241011_GW241110_data_release.tar.gz`. Pass the path to that file with `python quadrupoles.py --extract PATH_TO_H5`. The [script](quadrupoles.py) checks the SHA-256 digest and verifies the mass-ratio convention.
