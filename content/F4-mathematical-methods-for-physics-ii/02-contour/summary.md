---
title: Summary
---

- The integral along a path $z(t)$ is $\int_C f\,\mathrm{d}z = \int f\bigl(z(t)\bigr)z'(t)\,\mathrm{d}t$, two real line integrals in one. When $f$ has an antiderivative $F$ in a region that holds the path, the integral is $F(b) - F(a)$ for every path. From $0$ to $1 + i$, $z$ gives $i$ on every path, and $\bar{z}$ gives $1$ on the straight path and $1 + i$ on the path through $1$.
- Round a circle about $0$, $\oint z^n\,\mathrm{d}z = 0$ for every whole number $n$ except $-1$, and $\oint\mathrm{d}z/z = 2\pi i$ for every radius: the angle of $z$ grows by $2\pi$. A square round $0$ gives the same, $i\pi/2$ for each side. For a flow, $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$, the circulation plus $i$ times the outward flux.
- Cauchy's theorem: if $f$ is analytic on and inside a closed path, $\oint f\,\mathrm{d}z = 0$. With continuous partial derivatives it follows from Green's theorem and the Cauchy-Riemann equations. A path can be deformed without a change of its integral as long as it crosses no point where $f$ fails.
- Cauchy's formula gives the value inside from the values on the path, $f(z_0) = (1/2\pi i)\oint f/(z - z_0)\,\mathrm{d}z$, and its derivatives $f^{(n)}(z_0) = (n!/2\pi i)\oint f/(z - z_0)^{n + 1}\,\mathrm{d}z$. An analytic function has derivatives of every order.
- On a circle the formula becomes a mean: the value of a harmonic function at a point is its mean on every circle round it, so it has no maximum and no minimum inside its region. A disc held at \qty{80}{°C} on a quarter of its edge and \qty{20}{°C} on the rest is at \qty{35}{°C} at its centre.
- The Cauchy estimate $|f^{(n)}(z_0)| \le n!M/r^n$ gives Liouville's theorem: an analytic function of the whole plane that is bounded is a constant. The sine is bounded on the real axis but $|\sin 3i| = \sinh 3 = 10.0179$.
- In a ring round $z_0$ an analytic function has a Laurent series $\sum a_n(z - z_0)^n$ with negative powers too; $1/\bigl(z(z - 2)\bigr)$ has one series for $0 < |z| < 2$ and another for $|z| > 2$. A lowest power $(z - z_0)^{-p}$ makes $z_0$ a pole of order $p$, near which $|f| \approx |a_{-p}|/s^p$.
- The residue $a_{-1}$ is the one coefficient that a closed integral keeps: $\oint f\,\mathrm{d}z = 2\pi i\,a_{-1}$ round a single pole. At a simple pole it is $\lim(z - z_0)f$, or $g(z_0)/h'(z_0)$ for $f = g/h$; at a pole of order $p$ it comes from $p - 1$ derivatives of $(z - z_0)^pf$. The residues of $1/(z^2 + 1)$ are $\mp i/2$ at $\pm i$, and that of $e^{iz}/(z^2 + a^2)$ at $ia$ is $-ie^{-a}/(2a)$.
- The residue theorem: round a closed path, $\oint f\,\mathrm{d}z = 2\pi i$ times the sum of the residues inside. Closed by a half circle, the real axis gives $\int\mathrm{d}x/(1 + x^2) = \pi$ and $\int\mathrm{d}x/(1 + x^2)^2 = \pi/2$, when the part of the arc, bounded by $\pi R\max|f|$, goes to zero.
- With an oscillating factor $e^{ikx}$ the path closes in the half plane where the factor is small, upward for $k > 0$, and $\int\cos kx/(x^2 + a^2)\,\mathrm{d}x = (\pi/a)e^{-|k|a}$, $0.425168$ for $a = 1$, $k = 2$. Jordan's lemma, $\int_0^\pi e^{-kR\sin\theta}\,\mathrm{d}\theta < \pi/(kR)$, removes the arc when the rest of the integrand falls only as $1/R$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C$ | a path in the complex plane | @sec:ctr-paths |
| $\oint$ | an integral once round a closed path, counterclockwise | @sec:ctr-paths |
| $z_0$ | a point inside a closed path | @sec:ctr-cauchy-formula |
| $f^{(n)}$ | the derivative of order $n$ | @sec:ctr-cauchy-formula |
| $a_n$ | the coefficient of $(z - z_0)^n$ in a Laurent series | @sec:ctr-laurent |
| $p$ | the order of a pole | @sec:ctr-laurent |
| $\operatorname{Res}_{z_0} f$ | the residue of $f$ at $z_0$ | @sec:ctr-laurent |
| $R$ | the radius of the closing half circle | @sec:ctr-residues |
| $C_R$ | the closing half circle | @sec:ctr-residues |
