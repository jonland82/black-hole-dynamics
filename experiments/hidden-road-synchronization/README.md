# Hidden roads, conserved energy and synchronized arrival

This synthetic suite asks whether observing motion on a graph can reveal
hidden travel geometry and predict which journeys finish together.
All results are from simulation. No external dataset or pretrained model
is used.

The follow-up [single aggregate fuel experiment](FUEL.md) uses one
global resource budget and compares equal allocation with learned
and exact proportional allocation.

## What the learner sees

Each network has 18 nodes, 56 directed edges and 256 possible routes.
Edges represent winding roads with unknown arc lengths. The precise
embedding and bend shapes are not specified or reconstructed.

For each of 12 random networks, training uses 160 routes at four
specific energies, 1.5, 2.5, 4 and 6. The learner receives topology,
route identities, initial energy, and noisy node-arrival timestamps.
Differencing successive timestamps yields edge transit observations.
There are 640 training journeys and 3,200 edge measurements per network.
Noise has standard deviation 1% of each edge transit time.

Testing uses the other 96 routes, at interpolation energies 1.8, 3.2
and 5, and extrapolation energies 0.99 and 8. All individual test edges
have appeared in training. The held-out objects are complete routes
and energy values, not unseen edges. Each network is fitted separately.

## Hidden dynamics

Particles have unit mass and conserve specific energy. For edge fraction
s, the potential and physical arc element are

    U_e(s) = B_e sin²(pi s),       dλ = L_e ds
    E = v²/2 + U_e(s).

Length L is uniform on [20,100] and barrier B on [0,0.9]. The endpoints
of each edge have zero potential, so particles pass between edges
without energy changes. Their routes are specified externally.
These are ideal point-particle trajectories, without friction or traffic.

The true transit time is

    t_e(E) = L_e ∫₀¹ [2(E − U_e(s))]^(−1/2) ds.

The implementation evaluates this integral using the complete elliptic
integral for the squared-sine potential. An independent numerical
quadrature checks the formula.

## Models

- Edge means learn one mean transit time per edge, ignoring energy.
- Speed only learns one length-like coefficient per edge with time
  proportional to 1/sqrt(2E). It assumes zero potential along the edge.
- Energy-basis regression learns three coefficients per edge using
  E^(−1/2), E^(−3/2) and E^(−5/2).
- Hidden-geometry inference fits each edge's length and potential barrier
  by nonlinear least squares, using the conservative transit integral.

The final method is physics-informed parameter inference. It is given
the energy law and the potential family. It does not discover either
conservation of energy or an arbitrary unknown force law.
No test timestamps are used for fitting, and no tuning is performed on
the held-out results.

## Main results

Numbers are mean absolute relative arrival-time errors, averaged over
the 12 independently generated networks.

| Model | Unseen routes, interpolation | Unseen routes, extrapolation |
| --- | ---: | ---: |
| Edge means | 21.89% | 60.77% |
| Speed only | 2.52% | 7.71% |
| Energy-basis regression | 0.084% | 0.995% |
| Hidden-geometry inference | 0.071% | 0.224% |

Hidden-geometry inference recovered lengths with 0.250% mean relative
error. Its mean absolute barrier error was 0.019 in model energy units.
The favorable prediction result depends on varied starting energies,
repeated observations of the same edges, and the supplied model family.

For randomly selected route pairs at the same energy 3.2, define
synchronization as a finish-time difference no greater than 3% of their
mean finish time. Only 10.35% of pairs meet this operational definition.
Equal energy is therefore insufficient to select synchronized routes.
This percentage depends on the generated networks and chosen tolerance.

Hidden-geometry predictions identify these pairs with mean precision
98.88% and recall 98.76%. Energy-basis regression achieves 98.40%
precision and 98.29% recall. Pair samples overlap and are not independent
physical experiments. These scores assess prediction of a finish-time
criterion, without establishing equal progress throughout a journey.

## Controls and failure cases

**One energy cannot identify both geometry and potential.** Three
different single-edge models reproduce exactly the same transit time
24.735 at energy 3.2. Their lengths are 62.575, 60 and 57.715,
with barriers 0, 0.5 and 0.9. At energy 0.99, they predict transit
times 44.470, 50.447 and 68.491. A one-energy fit cannot choose
between these physically different descriptions.

**Matching one finish does not imply universal synchronization.**
Rescaling one route to finish with another at energy 3.2 produces
exact agreement there by construction. Changing both to energy 0.99
produces a mean relative gap of 4.97% across networks, ranging
substantially with the selected routes. At energy 8 the mean gap is
0.65%. No new conservation law is inferred from the calibration.

**Matched normalized dynamics behaves as the runner paper predicts.**
Independent 110- and 100-length lanes with the same normalized
potential and starting normalized energy have the same finish time.
Increasing one normalized energy by 10% shifts its finish time by
5.96%. This is a consistency check of the supplied equations.
Equal normalized energies here correspond to physical energies per
mass scaled by the squared lane lengths.

**The force-profile assumption matters.** In 12 more fits, the true
potential is B sin⁴(pi s), while inference still assumes a squared
sine. Arrival errors are 0.074% for interpolation and 0.556% for
extrapolation. Good timing predictions alone therefore need not
establish the correct internal potential profile.

**Higher noise can cause passage failures.** In 12 more fits with 5%
timing noise, hidden-geometry errors are 0.349% for interpolation
and 1.152% for extrapolation where a finite transit is predicted.
In 0.39% of extrapolation cases the fitted barrier exceeds the test
energy, predicting no forward passage. Those are failures and are
reported separately, rather than omitted without notice. All other
models return finite predictions in this control.

**Noiseless recovery works.** Two additional fits recover edge lengths
to relative error below 10⁻⁶, which is asserted by the script.

In total the suite performs 38 network fits, with 12 trials per main
or noisy/misspecified condition and two noiseless checks.
The settings were chosen as a small exploratory benchmark.
This is not a preregistered test, a statistical survey of graph families,
or a test of relativistic effects.

## Interpretation

The useful result is that conserved dynamics and observations at varied
energies can make hidden metric information inferable within a specified
model family, allowing accurate arrival predictions.

Conservation alone does not enforce synchronized arrivals. Precise
agreement of entire progress histories remains a stronger requirement
than the finish-time classification used here.

This warrants further investigation of identifiability and robustness.
It currently supports a reproducible exploratory report rather than a
claim of a new universal synchronization principle.

## Reproduce

Install numpy, scipy and matplotlib, then run from the repository root.

    python experiments/hidden-road-synchronization/run.py

The script writes [results.json](results.json), containing all trial
metrics and controls, and [results.png](results.png).
Recorded library versions and random seeds permit reproduction.
Errors in the JSON are fractions, while the tables use percentages.
Under the high-noise condition, time errors are conditional on finite
predictions, with finite-prediction coverage provided alongside.
