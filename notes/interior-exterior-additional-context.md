# Interior Distributions, Exterior Gravity, and Information

**J. R. Landers**  
December 24, 2026

An addendum to *A Lognormal Interior and Its Exterior Gravity*, recording the questions and conclusions developed after that note. The central issue is which details of an interior distribution can affect exterior gravity, and how that question relates to quantum information loss.

## 1. Does our lognormal example give distinct exterior effects?

The example compares spherical lognormal profiles with different spreads and the same integrated gravitational mass. Their enclosed masses differ inside the cloud, so their internal collapse histories differ. Their spherical vacuum exteriors are identical.

For physical total mass \(M\), the exterior radial and transverse tidal coefficients are

\[
\mathcal T_R(R)=\frac{2GM}{R^3},
\qquad
\mathcal T_\perp(R)=-\frac{GM}{R^3}.
\]

Changing the profile's concentration or spread at fixed total mass does not change these coefficients. If the total masses differ, the exterior radial tidal difference is

\[
\Delta\mathcal T_R(R)=\frac{2G(M_1-M_2)}{R^3}.
\]

That difference identifies a change in total mass. It does not identify the radial shape of the distribution.

This applies to the entire spherical vacuum exterior geometry, including orbital motion, light bending, gravitational clock rates, and tides. The statement requires the assumptions of the model. Rotation, exterior matter, and nonspherical dynamical geometry require additional data.

## 2. Would a gamma distribution give a different exterior?

Consider a truncated gamma shell profile

\[
\frac{dm_\gamma}{dr}=C r^{k-1}e^{-r/\theta},
\qquad 0<r<b,
\]

where \(\theta>0\), and \(C\) normalizes the integrated mass to \(M\). Choosing \(k>3\) makes the corresponding initial dust density tend to zero at the center. Let \(\gamma(k,x)\) denote the lower incomplete gamma function. Then

\[
C=\frac{M}{\theta^k\gamma(k,b/\theta)},
\qquad
m_\gamma(r)=M\frac{\gamma(k,r/\theta)}{\gamma(k,b/\theta)}.
\]

The gamma and lognormal enclosed masses generally differ for \(0<r<b\), while

\[
m_\gamma(b)=m_{\rm LN}(b)=M.
\]

For the collapsing dust model used in the note, the shell acceleration in physical units is

\[
\ddot{\mathcal R}(\tau,a)
=-\frac{Gm(a)}{\mathcal R(\tau,a)^2}.
\]

Consequently, changing the profile changes the internal motion. Both profiles still match to the same Schwarzschild vacuum exterior at equal total gravitational mass.

## 3. A proof covering all admissible spherical profiles

Set \(G=c=1\). In a general spherically symmetric spacetime, write

\[
ds^2=h_{AB}(y)dy^A dy^B+r(y)^2d\Omega^2.
\]

The geometric Misner–Sharp mass is

\[
m=\frac r2\left(1-h^{AB}\partial_A r\,\partial_B r\right).
\]

Einstein's equations imply that this mass is constant on a connected spherical vacuum region. Birkhoff's theorem identifies that region locally with Schwarzschild. With the asymptotically flat exterior and time normalization assumed in our note,

\[
ds^2=-\left(1-\frac{2M}{R}\right)dT^2
+\left(1-\frac{2M}{R}\right)^{-1}dR^2+R^2d\Omega^2.
\]

Thus two admissible spherical interiors matched to vacuum exteriors with the same \(M\) have isometric exterior geometries.

In the particular initial comoving dust slice of our construction, where areal radius equals the shell coordinate,

\[
m(r)=4\pi\int_0^r s^2\rho_0(s)\,ds.
\]

Equal boundary values \(m(b)=M\) therefore imply equal exterior metrics for lognormal, gamma, uniform, exponential, or other admissible spherical profiles.

**Scope of the proof.** The geometric argument establishes spherical vacuum exterior uniqueness. The density integral above uses the dust slice specified in the note. In general relativity, an arbitrary density function alone does not specify a spacetime. Initial spatial geometry, extrinsic curvature, matter motion, and the Einstein constraints must also be supplied. Equal proper rest mass alone is not a substitute for equal exterior gravitational mass.

## 4. A distribution that changes exterior gravity before horizon formation

Allow an angular distortion of a spherical lognormal density,

\[
\rho(r,\theta)=\rho_{\rm LN}(r)
\left[1+\epsilon P_2(\cos\theta)\right],
\qquad
P_2(x)=\frac{3x^2-1}{2}.
\]

For \(|\epsilon|<1\), the density remains nonnegative. In the Newtonian or weak-field approximation, the angular integral of \(P_2\) vanishes, so this deformation preserves the mass integral. Its axisymmetric quadrupole moment is

\[
Q_2=\int \rho(r,\theta)r^2P_2(\cos\theta)\,dV
=\frac{4\pi\epsilon}{5}\int_0^b r^4\rho_{\rm LN}(r)\,dr.
\]

For \(R>b\), the potential is

\[
\Phi(R,\theta)=-\frac{GM}{R}
-\frac{GQ_2}{R^3}P_2(\cos\theta),
\]

and the radial acceleration is

\[
g_R=-\frac{GM}{R^2}
-\frac{3GQ_2}{R^4}P_2(\cos\theta).
\]

There is also an angular component,

\[
g_\theta=-\frac{3GQ_2}{R^4}\sin\theta\cos\theta.
\]

This gives a concrete same-mass example with distinct exterior gravity in the weak-field regime. A time-dependent quadrupole can also generate gravitational radiation.

**Limit of this example.** These formulas describe a weak-field configuration or precursor to collapse. They do not establish the exterior field of an arbitrarily prescribed density already behind an event horizon. In strong gravity, preserving the displayed density integral does not by itself guarantee equal ADM mass. A relativistic comparison must solve the constraints and control the total mass separately.

## 5. Different exterior dynamics around an existing common horizon

Price and Pullin studied close black holes initially surrounded by a common horizon. They treated the geometry as a perturbation of one black hole, evolved it with the Zerilli equation, and computed exterior gravitational radiation consistent with numerical calculations.

This supplies an established comparison between an exact Schwarzschild solution and a distorted, zero-angular-momentum common-horizon configuration. The overall scale can be chosen so both have the same initial ADM mass. The Schwarzschild solution remains stationary. The distorted solution radiates and rings down, leaving a smaller final mass when positive energy escapes to infinity.

The radiating example already contains exterior gravitational perturbations in its initial data. It does not show that changing only the region behind an event horizon generates a new exterior signal. Suitable identical exterior initial data, evolved with identical exterior conditions, cannot be changed causally by later interior dynamics.

## 6. Is the information paradox just a failure of one-to-one reconstruction?

Our classical example gives a many-to-one map,

\[
\text{interior mass profile}
\longmapsto
\text{exterior classical metric}.
\]

This creates no contradiction. Exterior measurements provide incomplete information while distinctions can remain in the interior.

The quantum information paradox concerns the complete evolution through black hole evaporation. If a black hole evaporates completely and leaves no additional system carrying information, the complete final quantum state must retain the distinctions between initial states under unitary evolution.

For example,

\[
\langle\psi_1|\psi_2\rangle=0
\quad\Longrightarrow\quad
\langle U\psi_1|U\psi_2\rangle=0.
\]

Unitarity preserves all inner products, a stronger requirement than injectivity. Hawking's semiclassical evaporation calculation produces tension with that requirement when the final radiation is treated as the entire remaining system.

Radiation states can share average temperature and energy spectra while differing in their quantum correlations. Identical classical exterior geometry therefore does not establish identical complete final radiation states. Our spherical degeneracy does not resolve the information paradox.

## 7. What follows for the BKL program?

The established conclusions are

- Every admissible spherical interior with the same exterior gravitational mass has the same spherical vacuum exterior.
- Nonspherical collapse can have distinct exterior fields and gravitational radiation at fixed initial mass and angular momentum.
- Interior changes behind an event horizon cannot transmit a new classical signal to the exterior.
- A correlation between interior and exterior properties can arise because both depend on common initial data.

The resulting research question is whether a consistent family of collapse solutions exhibits a relationship between interior BKL statistics and exterior radiation after controlling for initial mass and angular momentum. Such a relationship would require explicit joint solutions or simulations. The examples above do not yet establish it.

The lognormal note supplies a controlled spherical baseline. The nonspherical examples explain which assumptions must change before exterior structure can depend on additional properties of a collapse configuration.

## References

1. J. R. Landers, *A Lognormal Interior and Its Exterior Gravity*, companion note, December 24, 2026.
2. K. Schleich and D. M. Witt, [*A simple proof of Birkhoff's theorem for cosmological constant*](https://arxiv.org/abs/0908.4110), 2009.
3. K. Schleich and D. M. Witt, [*What does Birkhoff's theorem really tell us?*](https://arxiv.org/abs/0910.5194), 2009.
4. I. Bochicchio and V. Faraoni, [*Cosmological expansion and local systems: a Lemaître–Tolman–Bondi model*](https://arxiv.org/abs/1111.5266), General Relativity and Gravitation **44**, 1479–1487, 2012.
5. R. H. Price and J. Pullin, [*Colliding Black Holes: The Close Limit*](https://arxiv.org/abs/gr-qc/9402039), 1994.
6. J. Preskill, [*Do Black Holes Destroy Information?*](https://arxiv.org/abs/hep-th/9209058), 1992.
