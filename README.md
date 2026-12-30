# Black Hole Dynamics

**What can we learn about the inside of a black hole from the outside?**

[Research site](https://jonland82.github.io/black-hole-dynamics/) · [Interactive paper explorer](https://jonland82.github.io/black-hole-dynamics/paper-explorer/) · [Experiments](#experiments) · [Reproduce the work](#reproduce-the-work)

Jonathan R. Landers · Independent research in general relativity and dynamical systems

Imagine dropping a small cloud of particles into a black hole. As the cloud falls, one direction can stretch while its volume shrinks. An observer outside can measure the gravitational field. How much of the cloud's story is encoded in that field, and how much is lost?

This collection follows that question from tidal forces to a broader conjecture. Could regions that collapse at different times end on different parts of one connected future boundary? A boundary point here describes which events could have sent a signal to a particular history before it ended. Two histories can share a boundary and still have different pasts.

**Research status.** These are working papers, proposed proofs and exploratory calculations. The boundary arguments apply to specified models and need independent review. The observations below test expansion histories and a gravitational-wave analysis method. They do not establish that real black holes share a singularity or that an interior can signal out through a horizon.

## Where to start

- **For the physical picture**, start with [a falling cloud](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#1), then see [why different interiors can look identical](papers/lognormal-interior-exterior/lognormal-interior-figure.png).
- **For the boundary hypothesis**, follow [a common clock](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#6) to [connected endpoints](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#7) and [rotation and expansion](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#8).
- **For a possible measurement**, read [the quadrupole test](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#9) and compare its assumptions with the [LIGO experiment](experiments/gw150914-coincidence/).

<p align="center"><a href="papers/collapse-phase/collapse-phase.pdf"><img src="papers/collapse-phase/funnels.png" width="560" alt="Three schematic collapse funnels converge on a shared time label"></a></p>

*Figure from Paper 06. The gold center stands for a shared limiting phase. The drawing does not depict a physical tunnel or a measured spatial distance.*

## Papers

Choose a topic to see its papers, code and equations. Numbers match the [Paper Explorer](https://jonland82.github.io/black-hole-dynamics/paper-explorer/).

<details>
<summary><strong>Free fall and chaos</strong> · 2 papers</summary>

How does a falling cloud stretch as its volume shrinks?

- **01 · [Black Hole Interiors: From Exterior Simplicity to Chaotic Deformation](papers/black-hole-interiors/black-hole-interiors.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#1) · [LaTeX](papers/black-hole-interiors/black-hole-interiors.tex) · [Figure code](papers/black-hole-interiors/make_figures.py) · [Cloud sequence](papers/black-hole-interiors/cloud_epoch_sequence.py) · [Figures](papers/black-hole-interiors/figures/)
- **02 · [Order and Chaos in Free Fall Inside a Black Hole](papers/bkl-collapse/bkl-collapse.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#2) · [LaTeX](papers/bkl-collapse/bkl-collapse.tex) · [Related numerical illustrations](papers/black-hole-interiors/make_figures.py)

</details>

<details>
<summary><strong>Exterior gravity</strong> · 5 papers</summary>

What can an outside observer infer about the interior?

- **03 · [Reconstructing a Black Hole Exterior from Interior Geometry](papers/interior-exterior-reconstruction/interior-exterior-reconstruction.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#3) · [LaTeX](papers/interior-exterior-reconstruction/interior-exterior-reconstruction.tex) · [Reconstruction figure](papers/interior-exterior-reconstruction/reconstruction.pdf)
- **04 · [A Lognormal Interior and Its Exterior Gravity](papers/lognormal-interior-exterior/lognormal-interior-exterior.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#4) · [LaTeX](papers/lognormal-interior-exterior/lognormal-interior-exterior.tex) · [Figure code](papers/lognormal-interior-exterior/make_lognormal_figure.py) · [Profile comparison](papers/lognormal-interior-exterior/lognormal-interior-figure.pdf)
- **11 · [Three Different Interiors, One Kerr Exterior](worked-examples/kerr-interior.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#11) · [LaTeX](worked-examples/kerr-interior.tex) · [Code](worked-examples/plot_kerr.py)
- **13 · [Which black hole interiors remain possible?](experiments/interior-admissibility/report.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#13) · [LaTeX](experiments/interior-admissibility/report.tex) · [Code](experiments/interior-admissibility/sweep.py)
- **09 · [Global Boundary Constraints on Interior Deformation and Exterior Black Hole Multipoles](papers/boundary-multipoles/boundary-multipoles.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#9) · [LaTeX](papers/boundary-multipoles/boundary-multipoles.tex) · [Symbolic checks](papers/boundary-multipoles/checks.py) · [Horizon shape](papers/boundary-multipoles/horizon.pdf) · [Competing predictions](papers/boundary-multipoles/contrast.pdf)

</details>

<details>
<summary><strong>Clocks and collapse</strong> · 3 papers</summary>

Can regions with different lifetimes share a clock?

- **06 · [A Common Temporal Phase for Localized Gravitational Collapse](papers/collapse-phase/collapse-phase.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#6) · [LaTeX](papers/collapse-phase/collapse-phase.tex) · [Figure code](papers/collapse-phase/funnels.py) · [Slope plot](papers/collapse-phase/slopes.pdf)
- **12 · [Two Collapses, One Future Boundary](worked-examples/two-collapses.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#12) · [LaTeX](worked-examples/two-collapses.tex) · [Code](worked-examples/plot_two_collapses.py)
- **14 · [How early can a local collapse end?](experiments/boundary-observables/clock-note.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#14) · [LaTeX](experiments/boundary-observables/clock-note.tex) · [Code](experiments/boundary-observables/clock.py)

</details>

<details>
<summary><strong>Future boundaries</strong> · 5 papers</summary>

Can distinct endings belong to one connected boundary?

- **05 · [A Common Temporal Boundary for Cosmological and Black Hole Singularities](papers/common-temporal-boundary/common-temporal-boundary.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#5) · [LaTeX](papers/common-temporal-boundary/common-temporal-boundary.tex)
- **07 · [One Connected Future Boundary for Localized Dust Collapse](papers/collapse-phase/future-boundary.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#7) · [LaTeX](papers/collapse-phase/future-boundary.tex) · [Fit code](experiments/boundary-distances/fit.py) · [Distance fit](experiments/boundary-distances/)
- **15 · [When is a connected future automatic?](experiments/boundary-observables/connected.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#15) · [LaTeX](experiments/boundary-observables/connected.tex)
- **08 · [Does One Future Boundary Survive Rotation and Accelerated Expansion?](papers/collapse-phase/rotating-boundary.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#8) · [LaTeX](papers/collapse-phase/rotating-boundary.tex)
- **10 · [White Holes and the Big Bang: From Time-Reversed Collapse to a Daughter-Universe Conjecture](papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#10) · [LaTeX](papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang.tex)

</details>

<details>
<summary><strong>Synchronization and ML</strong> · 4 papers</summary>

Which travelers will finish together on different paths?

- **16 · [The 100 Meter Dash Problem](worked-examples/100-meter-dash-problem.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#16) · [LaTeX](worked-examples/100-meter-dash-problem.tex) · [Code](worked-examples/plot_synchronized_dash.py)
- **17 · [Different Distances, One Finish Time](worked-examples/synchronized-motion.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#17) · [LaTeX](worked-examples/synchronized-motion.tex)
- **18 · [Learning a Common Clock](worked-examples/learning-a-common-clock.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#18) · [LaTeX](worked-examples/learning-a-common-clock.tex) · [Code](experiments/hidden-road-synchronization/bridge.py)
- **19 · [Two Runners, One Turning Time](worked-examples/turning-points.pdf)**<br>
  [Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#19) · [LaTeX](worked-examples/turning-points.tex) · [Numerical checks](worked-examples/turning_points.py) · [Figure](worked-examples/turning-points-figure.pdf)

</details>

## Separate research thread

[Stretching, Cancellation, and Entropy in the Weakly Kicked Rotor](papers/rotor-entropy/rotor-entropy.pdf) studies stretching cancellation and metric entropy in the standard map. It is an independent dynamical systems paper, separate from the black-hole collection and its reading order. Keep it in the repository for reference; do not display it on the landing site. [LaTeX](papers/rotor-entropy/rotor-entropy.tex).

## Experiments

### Synchronization on simulated roads

[Learning a Common Clock](worked-examples/learning-a-common-clock.pdf) tests whether two travelers can finish together on different routes. Matching by learned clock requirements gave 445 close finishes in 1,152 queries, compared with 32 for fuel matching. The model uses historical crossing measurements on familiar edges.

[Two-runner model](experiments/autonomous-aggregate/) · [Road experiment](experiments/hidden-road-synchronization/BRIDGE.md) · [Evaluation](experiments/hidden-road-synchronization/paper_stats.py)

### GW150914 · Finding a known merger in real detector noise

Can a simple comparison of two detector records pick out the merger? The scripts use public [GWOSC strain](https://gwosc.org/events/GW150914/) from LIGO Hanford and Livingston. They whiten and filter the recordings, compare arrival times, and repeat the analysis on nearby and mismatched stretches of noise.

The event score exceeded all 48 simultaneous controls and 2,164 mismatched comparisons. All nine sensitivity checks picked the same delay of 7.32 ms, with Hanford later. The event time was known and controls reuse data. This is a retrospective pipeline check, with no discovery significance or interior parameters inferred.

[Method and data attribution](experiments/gw150914-coincidence/) · [Analysis](experiments/gw150914-coincidence/run.py) · [Sensitivity code](experiments/gw150914-coincidence/check_sensitivity.py) · [Plot](experiments/gw150914-coincidence/results/coincidence.png) · [Results](experiments/gw150914-coincidence/results/summary.json)

### Pantheon+ · Testing an expansion history

Can a dust universe reproduce measured supernova distances? The fit uses 1,590 [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease) light curves above the redshift cut, retaining their statistical and systematic covariance.

| Observed expansion model | χ² | Difference from flat ΛCDM |
| --- | ---: | ---: |
| Flat matter plus cosmological constant | 1402.919 | 0 |
| Slightly closed with constant density over the observed interval | 1402.930 | 0.011 |
| Dust grid, best at its flat limit | 2101.146 | 698.226 |

The homogeneous dust prediction fits poorly. Paper 07 constructs two histories with the same observable distances and different futures by changing the future pressure law. The data cannot distinguish those futures. The small curvature in the second row is fixed by choice.

[Method](experiments/boundary-distances/) · [Fit code](experiments/boundary-distances/fit.py) · [Residuals](experiments/boundary-distances/residuals.pdf) · [Results](experiments/boundary-distances/results.json)

### GW241011 · Worked example in Paper 09

[The calculation](papers/boundary-multipoles/checks.py) uses published mass and spin information to illustrate a proposed relation between mass and the quadrupole, a measure of how the gravitational field departs from spherical symmetry. It does not refit strain. Even if a shared correction were observed, a universal local interaction could produce the same pattern.

## Reproduce the work

Run these commands from the repository root in a Python 3 environment. The observational scripts download their inputs on first use. The experiment READMEs describe the cuts, assumptions and provenance. Download caches stay local.

```sh
python -m pip install -r experiments/gw150914-coincidence/requirements.txt
python -m pip install threadpoolctl sympy
python experiments/gw150914-coincidence/run.py
python experiments/gw150914-coincidence/check_sensitivity.py
python experiments/boundary-distances/fit.py
python papers/boundary-multipoles/checks.py
```

The PDF figures are included. To recompile a manuscript, change to its directory and run the LaTeX engine twice. For example, with TeX Live or MiKTeX installed,

```sh
cd papers/collapse-phase
pdflatex collapse-phase.tex
pdflatex collapse-phase.tex
```

See the [interior figure instructions](papers/black-hole-interiors/README.txt), [collapse notes](papers/collapse-phase/README.txt) and [multipole checks](papers/boundary-multipoles/README.md). The lognormal figure script uses NumPy 2 or later, SciPy and Matplotlib.

## More material

- [Research notes](notes/) cover [interior signatures](notes/interior-signatures.md), [the exterior gravity argument](notes/interior-exterior-additional-context.md) and [the narrative outline](notes/black-hole-arc-points.md).
- [Illustrations](assets/images/) show the falling cloud and its surroundings.
- [Paper Explorer source and methods](paper-explorer/) explain the interactive map, equation rendering and text similarity. Run `python -m http.server 8000` from the root to preview the [site locally](http://localhost:8000/).
