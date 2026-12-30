# A shared reservoir on hidden roads

Run python bridge.py, python bridge_controls.py and python bridge_score.py
in this directory with NumPy, SciPy and Matplotlib installed. The last
script scores the stored clock integrations in bridge-results.json.
All experiments are synthetic.

## What is conserved, and what determines arrival?

Two travelers start together with b_i = 0. Each consumes resource b_i
from the same reservoir F. Its initial inventory is 900. Each has the
same uptake capacity M = 800, above any possible individual cost.
On edge e with cost per meter k_e, length L_e and local response g_e,

    db_i/dt = g_e (F/900) (1 - b_i/M)
    dx_i/dt = (db_i/dt)/k_e
    dF/dt = -sum_i db_i/dt
    H = F + sum_i b_i = constant.

An edge ends after c_e = k_e L_e additional units are consumed. A finished
traveler stops drawing. This is an ideal inventory balance with a shared
physical reservoir and saturation, not a combustion model. No traveler
needs the other position, its own route total, an assigned share or a
target time. The reservoir couples them. The motion law is assumed.

The common clock A(t) = integral from 0 to t of F(u)/900 du increases
while F is positive. It is not another conserved quantity. Separating
variables gives the exposure required to finish a route,

    D = sum_e (M/g_e) log[(M - b_before)/(M - b_after)].

Here b_before and b_after are cumulative costs at the ends of each edge.
For H greater than the combined cost, F is bounded away from zero and
A(T_i) = D_i. Therefore T_1 = T_2 exactly when D_1 = D_2. At equality
of inventory and combined cost the final depletion is asymptotic. Below
that budget both cannot finish. The balance fixes feasibility and affects
elapsed time. The shared multiplicative rate gives the common clock.
Even an externally maintained positive F would preserve the equality test.

More generally, motion dx_i/dt = a(t) f_i(x_i) with positive rates
has the same criterion using D_i = integral dx/f_i(x). To synchronize
fractional distance throughout, those integrals must match at every
corresponding fraction, a stronger condition than endpoint equality.

## Experiment

Reuse fuel.py topology, seeds, lengths, costs and splits. Each of 12
networks has 56 edges, 160 training routes and 96 held-out routes using
seen edges. Independent gains are uniform on [0.6,1.4]. Training now
requires edge consumption increments and integrals of F/900 over each
crossing, each with independent Gaussian relative noise. Connectivity
alone cannot identify the dynamics. Fit edge costs by averages and gains
by least squares through the origin on the separated equation above.
The model family and M are known. Lengths and per-meter costs are hidden.

Each held-out query chooses one other held-out route sharing no edges,
uniformly at random, nearest in predicted total cost, or nearest in
predicted D. This is selection before launch. ML never controls motion.
The 1% noise test integrates the actual equations in time using DOP853
with edge events, separately from the exposure calculation. Success
means (last - first)/last <= 1% in physical time. Infeasible pairs count
as misses. Reciprocal nominations count once per query in this table.

| Selection | Hits / 1152 | Rate |
| --- | ---: | ---: |
| Random | 10 | 0.87% |
| Learned fuel cost | 32 | 2.78% |
| Learned exposure | 445 | 38.63% |

Exposure matching won on all 12 networks. Queries overlap and are not
independent replicates. For unique feasible pairs only, rates were
0.87%, 2.81%, 31.07% respectively. Doubling the initial inventory for
those same pairs gave 1.22%, 3.16%, 39.14%. Across 5708 integrations
maximum relative inventory drift was below 1.3e-15. The JSON clock keys
use these unique pairs. Other summary keys measure exposure gaps, not
physical-time gaps. Mean relative absolute exposure prediction errors
at 0%, 1%, 5% noise were approximately 0%, 0.122%, 0.630%.

Example selected for large distance difference among close arrivals,
seed 5 routes 72 and 153, lengths 405.03 and 247.40, fuel 299.31 and
256.24, arrival times 585.92 and 586.50. The relative gap was 0.099%.

## Exact controls

On 100 m and 110 m lanes with five equal-length fifths per lane, 20
units per fifth and identical gains, progress matches throughout by
construction. Changing gains to 0.8 and 1.2 keeps H fixed but produces
36.18% finish spread. With unit gains and costs (40,30,15,10,5) on one
lane and reversed costs on the other, both finish at 121.1483. At 40
units consumed each, distance fractions are 20% and 66.67%. Equal
resource fractions need not mean equal distance fractions.
