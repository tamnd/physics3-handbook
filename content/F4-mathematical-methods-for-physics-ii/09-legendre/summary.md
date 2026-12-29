---
title: Summary
---

- In spherical coordinates a sphere is $r = a$, one coordinate held fixed, so the Laplace equation separates. With an axis of symmetry the angle part is the Legendre equation of Chapter 8, in $x = \cos\theta$.
- A potential must stay finite at both poles. That picks $\lambda = \ell(\ell + 1)$ and $\Theta = P_\ell(\cos\theta)$; for other values the solution grows like a logarithm at one pole.
- Each $P_\ell$ goes with two powers, $r^\ell$ and $r^{-(\ell+1)}$. Inside a ball with no charge only $r^\ell$ is allowed, and outside only $r^{-(\ell+1)}$.
- A shell of radius \qty{10}{cm} with $V_0\cos\theta$ on it, $V_0 = \qty{10}{V}$, has a uniform field of \qty{100}{V/m} inside and a dipole outside. Its charge is $\sigma = 3\varepsilon_0V_0\cos\theta/a$, \qty{2.66e-9}{C/m^2} at the pole.
- On a sphere $P_\ell$ has $\ell$ zeros, which cut it into $\ell + 1$ bands of alternating sign. $P_3$ changes sign at \qty{39.2}{°}, \qty{90}{°} and \qty{140.8}{°}.
- One charge on the axis gives the generating function, $(1 - 2xt + t^2)^{-1/2} = \sum P_\ell(x)\,t^\ell$. With $t = r_</r_>$ it expands $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$.
- The recurrence $(\ell + 1)P_{\ell+1} = (2\ell + 1)xP_\ell - \ell P_{\ell-1}$ builds the polynomials one by one, and Rodrigues' formula gives each one as a derivative.
- The polynomials are orthogonal, with $\int_{-1}^{1}P_\ell^2\,\mathrm{d}x = 2/(2\ell + 1)$. A pattern on the sphere has the weights $c_\ell = \tfrac{1}{2}(2\ell + 1)\int fP_\ell\,\mathrm{d}x$.
- The two halves $\pm 1$ have $c_1 = 3/2$, $c_3 = -7/8$, $c_5 = 11/16$ and only odd terms. Their sums overshoot next to the equator, by about \qty{9}{\%} of the jump.
- Far from a group of charges the potential is a sum of multipoles, $Q_\ell/r^{\ell+1}$ times $P_\ell$. The first moment that is not zero wins far away.
- Charges $q$, $-2q$ and $q$ at $z = d$, $0$ and $-d$ form a quadrupole. With \qty{1}{nC} and \qty{1}{cm}, at \qty{5}{cm} on the axis the exact value is \qty{14.979}{V}, the quadrupole term \qty{14.380}{V} and the sum to $\ell = 4$ \qty{14.955}{V}.
- The series converges only outside the farthest charge. On the axis of the quadrupole each term is $(d/r)^2$ times the one before, and at $r = d$ the terms stop shrinking.
- A pattern $f(\theta)$ on a sphere carries each weight inside as $c_\ell(r/a)^\ell$ and outside as $c_\ell(a/r)^{\ell+1}$. The fine bands fade on both sides, so the potential is smoother off the sphere.
- A metal ball in a uniform field $E_0$ adds a dipole $4\pi\varepsilon_0a^3E_0$. The field at its surface is $3E_0\cos\theta$: three times $E_0$ where the field meets it head on, zero at the sides.
- A grounded ball near a charge $q$ at distance $d$ gets the image $-qa/d$ at $a^2/d$, found from the series with no guess. For $a = \qty{5}{cm}$ and $d = \qty{10}{cm}$ the charge on the near side is 27 times as dense as on the far side.
- Without the axis of symmetry the turn round the axis separates too, as $\cos m\varphi$ and $\sin m\varphi$ with $m$ whole. The angle part becomes $P_\ell^m(\cos\theta)$, and each degree $\ell$ has $2\ell + 1$ real spherical harmonics.
- A harmonic of degree $\ell$ has $\ell$ nodal lines: $\ell - m$ circles of latitude and $m$ great circles through the poles.
- Geomagnetism scales the harmonics by Schmidt, so that every pattern of one degree has the mean square $1/(2\ell + 1)$. Quantum mechanics scales $Y_\ell^m$ to a unit integral; $Y_1^0 = 0.489\cos\theta$, where the Schmidt function is $\cos\theta$.
- IGRF-14 writes the field of the Earth with the Gauss coefficients $g_n^m$, $h_n^m$ to degree 13, 195 numbers. The three of degree 1 are a dipole at the centre: in 2025, $B_0 = \qty{29733}{nT}$, a moment of \qty{7.69e22}{A.m^2} and a tilt of \qty{9.21}{°}.
- The power of degree $n$ is $R_n = (n + 1)\sum\left[(g_n^m)^2 + (h_n^m)^2\right]$. At the ground the dipole holds \qty{92.9}{\%} of it; at the top of the core the degrees 2 to 13 carry about the same power.
- The bulge of the Earth is the zonal term $J_2 = \qty{1.0826e-3}{}$. It turns the plane of an orbit by $\dot\Omega = -\tfrac{3}{2}nJ_2(R/a)^2\cos i$, and an orbit \qty{800}{km} up keeps the Sun at $i = \qty{98.60}{°}$.
- In Hanoi the model gives $F = \qty{45.70}{\mu T}$ and $I = \qty{31.93}{°}$ late in 2026, while the dipole by itself gives \qty{31.4}{\mu T}. Three positions of a phone remove the offset of its chip, and a tilt of the board moves $H$ and $Z$ but not $F$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a$ | the radius of a sphere, of the Earth or of an orbit | @sec:lgd-spherical |
| $r$ | the distance from the centre | @sec:lgd-spherical |
| $\theta$ | the angle from the axis, the colatitude | @sec:lgd-spherical |
| $\varphi$ | the angle round the axis, the longitude east | @sec:lgd-spherical |
| $V$ | the potential, electric or magnetic | @sec:lgd-spherical |
| $x$ | the variable $\cos\theta$ | @sec:lgd-spherical |
| $\ell$ | the degree of a Legendre polynomial or harmonic | @sec:lgd-spherical |
| $P_\ell$ | the Legendre polynomial of degree $\ell$ | @sec:lgd-spherical |
| $p$ | the electric dipole moment | @sec:lgd-spherical |
| $\sigma$ | the surface charge density | @sec:lgd-spherical |
| $f(\theta)$ | the pattern on a sphere | @sec:lgd-polynomials |
| $c_\ell$ | the weight of $P_\ell$ in a pattern | @sec:lgd-polynomials |
| $Q_\ell$ | the axial moment $\sum_i q_i z_i^\ell$ | @sec:lgd-multipoles |
| $E_0$ | the uniform field in which a ball sits | @sec:lgd-spheres |
| $m$ | the order of a harmonic, its turns round the axis | @sec:lgd-harmonics |
| $P_\ell^m$ | the associated Legendre function | @sec:lgd-harmonics |
| $S_\ell^m$ | the Schmidt semi-normalized function | @sec:lgd-harmonics |
| $Y_\ell^m$ | the complex spherical harmonic of quantum mechanics | @sec:lgd-harmonics |
| $n$ | the degree in the IGRF tables, or the angular speed of a satellite | @sec:lgd-earth |
| $g_n^m$ | the Gauss coefficient of a cosine term | @sec:lgd-earth |
| $h_n^m$ | the Gauss coefficient of a sine term | @sec:lgd-earth |
| $X$ | the northward part of the field of the Earth | @sec:lgd-earth |
| $Y$ | the eastward part of the field of the Earth | @sec:lgd-earth |
| $Z$ | the downward part of the field of the Earth | @sec:lgd-earth |
| $F$ | the strength of the field of the Earth | @sec:lgd-earth |
| $H$ | the horizontal part of the field of the Earth | @sec:lgd-earth |
| $D$ | the declination, the angle of $H$ east of true north | @sec:lgd-earth |
| $I$ | the inclination of the field below the horizontal | @sec:lgd-earth |
| $J_2$ | the number that measures the flattening of the Earth | @sec:lgd-earth |
| $\dot\Omega$ | the rate at which the node of an orbit turns | @sec:lgd-earth |
