# Autonomous synchronization under one resource aggregate

This experiment removes the fuel allocator from the previous experiment.
It asks whether an autonomous local rate law, together with one finite
shared reservoir, preserves and restores equal normalized progress.
All data is simulated. The model describes occupation of identical sites
by resource units. It does not describe literal combustible fuel.

## Aggregate and local physics

System i has C_i sites, of which b_i are occupied. Let s_i=b_i/C_i.
A resource unit in the well-mixed reservoir can occupy any vacant site,
with the same per-site kinetic constant k for all systems.
The mass-action rate is

    db_i/dt = k R (C_i − b_i).

Here R is free resource divided by total site capacity. The time units
absorb the fixed reservoir-volume scale. No controller computes a route
requirement, relative progress, rate ratio or target finish time.

Writing w_i=C_i/sum(C_j), the equations are

    ds_i/dt = k R(1 − s_i)
    dR/dt = −sum_i w_i ds_i/dt
    H = R + sum_i w_i s_i = constant.

H is the single normalized global resource inventory. The free resource
and all occupied resource are included. This is a closed material balance.
The same reservoir acts on every system and therefore constitutes a
physical dynamical interaction. The model does not establish this
behavior for completely independent systems.

Capacities cancel from the fractional-progress equation because the
number of available local uptake processes grows with capacity.
For two systems with equal k,

    d(s_A − s_B)/dt = −k R(t)(s_A − s_B)
    s_A(t) − s_B(t) = [s_A(0) − s_B(0)] exp(−k ∫₀ᵗ R(u) du).

Equal progress is preserved, and unequal progress contracts while free
resource is available. The code checks this analytical expression
against integration.

To represent the dash, define physical distance x_i=L_i s_i/0.9,
where L_A=110 m and L_B=100 m, for example. Finishing at s_i=0.9
then corresponds to covering the full respective distances.
Systems can continue beyond the measured finish. This threshold is fixed
before simulation and does not appear in the dynamical law.
Different speeds follow from the geometric factors L_i.
This mapping is an assumed relation between occupation and displacement,
not a derivation of human running mechanics.

## Deterministic experiments

Twelve random capacity configurations are used for each of two and eight
systems, across six conditions, giving 144 cases. Integration uses a common
clock. The relative finish spread is (last finish − first finish)/last finish.

| Condition | Aggregate conserved? | Two-system mean finish spread |
| --- | --- | ---: |
| Identical per-site kinetics, equal starts | Yes | 0% |
| Different per-site kinetics (0.8 and 1.2) | Yes | 42.67% |
| Uptake does not scale with capacity | Yes | 49.55% |
| Externally maintained common reservoir | No, for the modeled subsystem | 0% |
| Insufficient resource (H=0.6) | Yes | Neither reaches 90% |
| Unequal initial progress (0 and 0.15) | Yes | 9.27% |

The corresponding eight-system spreads are 0%, 42.78%, 89.80%,
0%, no completion, and 9.27%.

For unequal starts, the initial progress spread of 0.15 falls to about
0.00338 by time 5. However, contraction does not eliminate the remaining
finish-time difference at a finite threshold. The experiment therefore
distinguishes approach toward equal progress from exact simultaneous
completion after a disturbance.

Closed-system inventory drift stays below 1.4e-15.
The open-reservoir control uses the same local uptake law with constant
R. It also synchronizes, despite requiring external replenishment and
not conserving the modeled subsystem's H. Thus conservation is neither
sufficient nor necessary for synchronization in these controls.
It determines available resource and affects the common pace.
For equal starts and identical kinetics, H must exceed 0.9 to reach the
90% threshold in finite time.

## Finite-resource stochastic experiments

Gillespie simulation implements individual events

    free resource + vacant site -> occupied site.

Every event conserves the integer total exactly. No event scheduler
targets synchronization. Probabilities follow the numbers of vacant
sites. The reservoir initially contains twice the total site capacity.
There are 100 repeated simulations for each capacity scale.

| A sites | B sites | Mean relative finish spread | 95th percentile |
| ---: | ---: | ---: | ---: |
| 50 | 100 | 16.94% | 38.83% |
| 500 | 1,000 | 6.21% | 14.13% |
| 5,000 | 10,000 | 2.28% | 4.92% |

Finite populations do not finish exactly together, even though their
aggregate is exactly conserved. Their spread decreases with increasing
population, roughly following inverse-square-root scaling over these
three scales. This is a finite-sample observation, not a fitted universal
scaling theorem.

## Learning the local law

The learning experiment is supplied the global balance and observes
R and each s_i. It is not supplied the local uptake law.
Training uses 40 two-system trajectories with varied capacities,
reservoirs and initially unequal progress. Observation noise has
standard deviation 0.002 in state coordinates.

An integral version of sequential thresholded least squares searches
the candidate terms

    1, R, s_i, R*s_i, mean_other_s, R*mean_other_s, R², s_i².

Integrals over half-unit time windows avoid direct numerical
differentiation of noisy observations. A fixed coefficient threshold
of 0.02 is used, with no tuning on test results.
The recovered equation is

    ds_i/dt = 0.998817 R − 0.998752 R*s_i.

All other retained coefficients are zero.
The initial diversity is important: observations confined to perfectly
matched trajectories would make local and cross-system terms harder to
distinguish.

Testing uses 80 new initial-state configurations, including eight-system
cases not present during training. Reservoir values span 1.05–3,
compared with 1.2–2 during training. Initial states supplied to the
forecaster are exact. No noise is added to the held-out reference dynamics.

Mean absolute relative finish-time error is 0.096%, compared with
72.64% for extrapolating the initial progress rate.
The latter baseline ignores resource depletion and site saturation,
so it is deliberately simple. No comparison against another flexible
nonlinear learner is claimed.

The learner is given the global conservation balance, candidate library,
normalized state coordinates and capacity weights. This is equation
identification within a specified observation model, rather than
discovery of conservation from raw positions.

## What survives of the general principle

An autonomous sufficient mechanism exists: identical local kinetics
whose total activity scales with capacity produces common fractional
progress under a shared resource environment. A conserved aggregate
provides a finite budget and constrains its dynamics.

The mechanism does not need the previously programmed allocation rule.
It does require identical per-site kinetics, an extensive site population,
the shared reservoir, and specified starts and finish thresholds.
These assumptions are physical content, not consequences of conservation.

The controls prevent attributing the result to a conserved scalar alone.
They also show that exact continuum synchronization can become approximate
under finite-particle noise or unequal starting states.

The result supports a conditional synchronization principle and a useful
ML benchmark. It does not establish a universal law, new chemistry,
relativistic synchronization, or synchronized black-hole endings.

## Reproduce

With numpy, scipy and matplotlib installed, run from the repository root.

    python experiments/autonomous-aggregate/run.py

The script saves [results.json](results.json) and
[results.png](results.png), including all deterministic trials,
stochastic repetitions, learning settings and library versions.
