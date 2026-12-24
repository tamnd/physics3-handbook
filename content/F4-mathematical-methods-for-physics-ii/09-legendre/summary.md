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
