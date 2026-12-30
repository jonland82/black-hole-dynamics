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

The numbering follows a suggested reading order and matches the explorer. Each title opens the PDF. The explorer includes equations, comparisons and selected references.

### Free fall and chaos

**01 · [Black Hole Interiors: From Exterior Simplicity to Chaotic Deformation](papers/black-hole-interiors/black-hole-interiors.pdf)**

*What happens to a small cloud of particles falling toward a singularity?* During a Kasner epoch the cloud loses volume at a steady rate while one axis can stretch. Predicting its shape through successive epochs requires a clock and a rule for tracking the axes.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#1) · [LaTeX](papers/black-hole-interiors/black-hole-interiors.tex) · [Figure code](papers/black-hole-interiors/make_figures.py) · [Cloud sequence](papers/black-hole-interiors/cloud_epoch_sequence.py) · [Figures](papers/black-hole-interiors/figures/)

**02 · [Order and Chaos in Free Fall Inside a Black Hole](papers/bkl-collapse/bkl-collapse.pdf)**

*Can stretching occur at every step while the average stretching exponent goes to zero?* Yes, in the BKL map. Long eras contain many weak stretches. Counting each epoch equally drives the mean exponent to zero for almost every initial era parameter. A time-weighted deformation also depends on epoch durations and the transport of the expanding axis.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#2) · [LaTeX](papers/bkl-collapse/bkl-collapse.tex) · [Related numerical illustrations](papers/black-hole-interiors/make_figures.py)

### Interior and exterior geometry

**03 · [Reconstructing a Black Hole Exterior from Interior Geometry](papers/interior-exterior-reconstruction/interior-exterior-reconstruction.pdf)**

*Could a falling observer infer the mass that determines the exterior field?* In a specified Schwarzschild flow, stretching and areal radius determine the mass. Small errors in stretching matter increasingly near the singularity, where the leading behavior loses the mass dependence. The calculation assumes a particular spacetime family and cloud motion. It gives no channel for a signal to cross the horizon outward.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#3) · [LaTeX](papers/interior-exterior-reconstruction/interior-exterior-reconstruction.tex) · [Reconstruction figure](papers/interior-exterior-reconstruction/reconstruction.pdf)

**04 · [A Lognormal Interior and Its Exterior Gravity](papers/lognormal-interior-exterior/lognormal-interior-exterior.pdf)**

*Can two different mass distributions produce the same exterior tides?* Changing the width of a spherical dust profile changes the motion of its shells. At fixed total mass the surrounding vacuum has the same Schwarzschild geometry.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#4) · [LaTeX](papers/lognormal-interior-exterior/lognormal-interior-exterior.tex) · [Figure code](papers/lognormal-interior-exterior/make_lognormal_figure.py) · [Profile comparison](papers/lognormal-interior-exterior/lognormal-interior-figure.pdf)

### Clocks and boundaries

**05 · [A Common Temporal Boundary for Cosmological and Black Hole Singularities](papers/common-temporal-boundary/common-temporal-boundary.pdf)**

*Could the Big Bang, a final crunch and local collapses share a time label?* A circular clock can assign the same label to both ends of a history. Distinct tidal fields and causal pasts can still distinguish those limits. Identifying two labels is a convention. Additional physics would have to specify how boundary states relate.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#5) · [LaTeX](papers/common-temporal-boundary/common-temporal-boundary.tex)

**06 · [A Common Temporal Phase for Localized Gravitational Collapse](papers/collapse-phase/collapse-phase.pdf)**

*Can regions with different lifetimes share a clock that every observer sees advance?* The dust development angle works when the lifetime profile passes a slope test. A steep but regular profile gives a counterexample even before neighboring shells cross. The model assumes spherical dust patches in a closed universe. The funnel drawing illustrates a common label. The trapping calculation alone does not establish separate event horizons.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#6) · [LaTeX](papers/collapse-phase/collapse-phase.tex) · [Figure code](papers/collapse-phase/funnels.py) · [Slope plot](papers/collapse-phase/slopes.pdf)

**07 · [One Connected Future Boundary for Localized Dust Collapse](papers/collapse-phase/future-boundary.pdf)**

*Can distinct endings belong to one connected boundary?* The draft argues that the terminal causal pasts in the closed dust model form a three-sphere. A supernova fit disfavors the homogeneous dust background, while two modified futures give identical distances.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#7) · [LaTeX](papers/collapse-phase/future-boundary.tex) · [Fit code](experiments/boundary-distances/fit.py) · [Distance fit](experiments/boundary-distances/)

**Worked example · [Two Collapses, One Future Boundary](worked-examples/two-collapses.pdf)**

Two dust cores collapse a billion years apart. Trace two flashes to one observer and follow the connected family of endpoints between the cores. [LaTeX](worked-examples/two-collapses.tex) · [Plot code](worked-examples/plot_two_collapses.py)

**08 · [Does One Future Boundary Survive Rotation and Accelerated Expansion?](papers/collapse-phase/rotating-boundary.pdf)**

*Does a connected future require every observer to reach a singularity?* For a specified Kerr–de Sitter domain, the draft proposes that two families of endpoints join at one exterior past. The expanding side reaches a regular infinity. The zero-spin comparison has the same proposed topology. The calculation covers one stationary exterior with a pre-existing hole. It does not settle the case of several holes formed by collapse.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#8) · [LaTeX](papers/collapse-phase/rotating-boundary.tex)

### An observational proposal

**09 · [Global Boundary Constraints on Interior Deformation and Exterior Black Hole Multipoles](papers/boundary-multipoles/boundary-multipoles.pdf)**

*Could gravitational waves distinguish a shared boundary from ordinary Kerr geometry?* Kerr fixes the quadrupole once mass and spin are known. An extra matching rule predicts a correction that falls as inverse mass squared. The same signal could arise from a universal local coupling. The matching rule is an added assumption. GW241011 supplies a numerical scale example, with no new fit to detector strain.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#9) · [LaTeX](papers/boundary-multipoles/boundary-multipoles.tex) · [Symbolic checks](papers/boundary-multipoles/checks.py) · [Horizon shape](papers/boundary-multipoles/horizon.pdf) · [Competing predictions](papers/boundary-multipoles/contrast.pdf)

### Related questions

**10 · [White Holes and the Big Bang: From Time-Reversed Collapse to a Daughter-Universe Conjecture](papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang.pdf)**

*Could a black hole give rise to an expanding universe?* Reversing collapse gives an expanding geometry. Connecting the two across a singularity requires an extra rule. A smooth, flat cosmological bounce would violate the null energy condition under the stated assumptions.

[Explore](https://jonland82.github.io/black-hole-dynamics/paper-explorer/#10) · [LaTeX](papers/white-holes-and-the-big-bang/white-holes-and-the-big-bang.tex)

## Separate research thread

[Stretching, Cancellation, and Entropy in the Weakly Kicked Rotor](papers/rotor-entropy/rotor-entropy.pdf) studies stretching cancellation and metric entropy in the standard map. It is an independent dynamical systems paper, separate from the black-hole collection and its reading order. Keep it in the repository for reference; do not display it on the landing site. [LaTeX](papers/rotor-entropy/rotor-entropy.tex).

## Experiments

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
