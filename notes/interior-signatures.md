# Can an exterior observation distinguish two interiors?

The reconstruction manuscript solves for a shared mass parameter. Reverse
the question and hold that mass fixed. Can measurements outside determine
how strongly a cloud deforms inside?

## An exact counterexample in spherical symmetry

Use classical general relativity with dust, zero cosmological constant and
units $G=c=1$. Take a marginally bound collapsing Lemaître–Tolman–Bondi
ball. For comoving shell label $0\le x\le1$, proper time $\tau$, areal
radius $R$ and enclosed mass $m$, the equations are

$$
ds^2=-d\tau^2+R_x^2 dx^2+R^2d\Omega^2,\qquad
\dot R=-\sqrt{2m/R},\qquad 4\pi\rho=\frac{m_x}{R^2R_x}.
$$

See [the dust equations and vacuum matching, Sec. II](https://arxiv.org/pdf/1305.4790#page=3)
with $F=2m$. The comparison below follows from those equations.

On a regular slice set $R(0,x)=b x$ with $b=M<2M$, so the entire ball
is already inside the Schwarzschild horizon. Compare the profiles

$$
m_\epsilon(x)=Mx^3[1+\epsilon(1-x^2)],\qquad
\epsilon=0,\quad \epsilon=1/2.
$$

Both have regular centers, positive density and $m(1)=M$. Integrating gives
$R^{3/2}=(b x)^{3/2}-(3/2)\sqrt{2m}\,\tau$. The time to collapse
of each shell is proportional to $[1+\epsilon(1-x^2)]^{-1/2}$ and is
nondecreasing outwards. Thus $R_x>0$ before the first singularity.
The surface has identical motion in both solutions. Matching to vacuum
gives exactly the same Schwarzschild geometry outside the surface,
including the whole region $r>2M$. Spherical symmetry excludes gravitational
radiation. This example compares unperturbed solutions.

## What differs inside

Write $f=1+\epsilon(1-x^2)$. The initial density is

$$
4\pi\rho=\frac{M}{b^3}(3f-2\epsilon x^2).
$$

The central density, and hence the Ricci scalar $8\pi\rho$ there, is
50 percent larger in the second solution. A comoving cloud also has
different directional deformation. Its radial and angular separations
scale as $R_x$ and $R$, giving on the initial slice

$$
H_r-H_\perp=\frac{\dot R_x}{R_x}-\frac{\dot R}{R}
=\sqrt{\frac{2M}{b^3}}\frac{\epsilon x^2}{\sqrt f}.
$$

At $x=1/2$ this difference changes from zero to $1/(\sqrt{44}M)$.
Both directions contract here. The second cloud contracts more slowly
radially. These are dust expansion rates, distinct from the vacuum
Kasner exponents. No exterior metric measurement distinguishes the pair.
This disproves unique recovery in this family, without settling every
restricted inverse problem or modeling a BKL singularity.

## What a merger could reveal

[Numerical merger simulations](https://arxiv.org/abs/2312.01136) report a
correlation between common dynamical horizon shear and gravitational-wave
news at large distance. Shared perturbations can produce both. A
dynamical horizon is distinct from the deep interior.

A follow-up test would predict the relative amplitudes of two horizon
shear modes from the outgoing waveform across simulations with similar
remnant mass and spin. Compare against a baseline using only remnant
parameters and shared ringdown frequencies. Fix the angular frame and
time alignment independently, then evaluate on held-out mergers. Improved
prediction would support inference of horizon deformation. Connecting
that prediction to deeper geometry would require a separate evolution
model and a test of its uniqueness.
