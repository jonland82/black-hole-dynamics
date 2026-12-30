# A single aggregate fuel experiment

This companion experiment uses one global inventory balance for all
agents on the hidden-road network.

    H(t) = remaining fuel + sum of fuel consumed by all agents = H(0).

The aggregate is conserved in every condition, including the conditions
that fail to synchronize. This inventory balance is bookkeeping for a
closed budget. It supplies no independent law for distributing fuel.

## Geometry and dynamics

Each edge has an unknown physical length L and an unknown fuel cost per
meter k. Traversing it requires c = kL units of fuel. C_i is the sum of
edge costs for agent i's route.

The idealized motion law is v = u/k, where u is allocated fuel per unit
time. There are no engine transients, idle consumption, losses, speed
limits or communication delays. The model is a resource-driven transport
system, rather than a realistic combustion-engine model.

A global controller distributes a shared flow Q=1 between active agents.
The initial inventory is the sum of their actual fuel requirements,
so every condition can finish and leaves an empty tank. This initialization
uses simulator knowledge. The learned policy does not receive the
individual true requirements.

Three allocation policies use the same aggregate and motion law.

- Equal allocation gives every active agent an equal share.
- Learned allocation gives agent i a share proportional to its estimated
  route requirement, C_hat_i.
- Oracle allocation uses the true C_i, providing a positive control.

The shares remain fixed until someone finishes. Their share then passes
to unfinished agents in proportion to the remaining weights.
All agents start on the same clock. No time alignment is applied.

With exact route requirements, the allocation rule is

    u_i(t) = Q(t) C_i / sum_j C_j.

Before anyone finishes, their fuel-progress fractions obey

    d(b_i/C_i)/dt = Q(t)/sum_j C_j.

Thus all fuel fractions and finish times agree. The rule remains valid
for a varying common flow if enough fuel is eventually delivered.
This conclusion follows from the specified allocation policy and known
requirements. It is a designed positive control, not a discovered law.
Equal fuel progress need not imply equal fractions of physical distance
when fuel cost per meter varies along a route.

## What is learned

For each of 12 networks, 160 training routes supply only their total
fuel consumption, with 0%, 1% or 5% multiplicative measurement noise.
The learner knows which edges each route uses, but receives no edge
lengths, edge fuel coefficients or per-edge consumption observations.

Nonnegative least squares fits edge cost coefficients to route totals.
It then estimates fuel requirements for the other 96 routes.
All individual edges have appeared in training. It is new routes,
rather than new edges or networks, that are predicted.

The route incidence matrix has rank 40 for 56 edge parameters.
Individual edge costs therefore are not uniquely recoverable. For
example, adding a node-potential difference to each edge cost preserves
every complete route cost when the endpoint potentials match.
Accurate route budgeting does not establish a unique hidden geometry.

For each network, noise level and agent count, 300 races sample
distinct held-out routes. Agent counts are two and eight.
All three policies are evaluated on the same route selections.
The full suite contains 36 learned fits and 64,800 simulated races.
Many races reuse routes, so they are not independent evidence about
different physical systems.

## Results

Finish spread is (last finish minus first finish) divided by last finish.
Values below are averages over the 12 networks.

| Training noise | Agents | Equal allocation spread | Learned allocation spread |
| --- | ---: | ---: | ---: |
| 0% | 2 | 13.97% | 0% |
| 1% | 2 | 13.68% | 0.315% |
| 5% | 2 | 13.79% | 1.737% |
| 0% | 8 | 32.99% | 0% |
| 1% | 8 | 33.17% | 0.800% |
| 5% | 8 | 32.67% | 4.355% |

With 1% training noise, learned route fuel estimates have 0.462% mean
relative error. In two-agent races, 98.44% finish within 1% of the
last finish time, compared with 4.39% under equal allocation.
For eight agents, 77.53% of learned-policy races meet that tolerance.
Oracle allocation synchronizes all races to the numerical event tolerance.

The relative inventory-balance residual stays below 10^-12 across
the saved simulations. Equal allocation conserves fuel just as precisely
as the synchronized policy.

The last finish time is the same for all three policies at fixed routes:
total required fuel divided by Q. The useful improvement is reducing
the spread of individual finish times. It is not a reduction of total
completion time in this model.

## Interpretation

One global resource, geometry-dependent route requirements and a
proportional allocation rule produce synchronized completion.
Learning requirements can approximate that behavior despite hidden
geometry and measurement noise.

This experiment adds a controller and shared resource to the earlier
independent-motion setup. Conservation alone does not generate the
allocation rule. The result supports controlled synchronization under
a global budget, without establishing spontaneous synchronization of
independent systems.

It is a useful positive result for resource allocation. Claims of a
new general physical principle would require deriving the allocation
from the intended system's own dynamics and establishing something
beyond this proportional-resource construction.

## Reproduce

With numpy, scipy and matplotlib installed, run from the repository root.

    python experiments/hidden-road-synchronization/fuel.py

The script checks inventory balance and completion accounting, and
saves [fuel-results.json](fuel-results.json) and
[fuel-results.png](fuel-results.png). The JSON records settings,
individual trials, assumptions and an illustrative trajectory pair.
