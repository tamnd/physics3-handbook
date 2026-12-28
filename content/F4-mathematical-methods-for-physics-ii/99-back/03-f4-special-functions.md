---
title: Tables of special functions
---

Chapters 8 to 10 met four families of functions: the Legendre polynomials, the associated Legendre functions with the spherical harmonics, the Bessel functions and the spherical Bessel functions. Each family is the set of modes of one Sturm-Liouville problem, so each has an equation, an orthogonality with a weight, and a list of zeros that sets the frequencies or the rates. This page collects them, with the place where the book finds each line. Books scale these functions and choose their signs in different ways. Check the convention of another table before you take a line from it.

## One form for all

Every family below solves a case of the Sturm-Liouville form (@eq:stl-form)
$$ \bigl(p(x)\,y'\bigr)' - q(x)\,y + \lambda\,w(x)\,y = 0 . $$
Two modes with different eigenvalues are orthogonal with the weight $w$ (@eq:stl-orthogonality). So a shape that obeys the end conditions is a sum of modes, and each weight is the overlap of the shape with its mode, divided by the norm of the mode (@eq:stl-coefficients).

| Family | Interval | $p$ | $w$ | Eigenvalue | Where |
| --- | --- | --- | --- | --- | --- |
| Legendre $P_\ell(x)$ | $-1 < x < 1$ | $1 - x^2$ | $1$ | $\ell(\ell + 1)$ | @eq:stl-legendre |
| associated Legendre $P_\ell^m(x)$, fixed $m$ | $-1 < x < 1$ | $1 - x^2$ | $1$ | $\ell(\ell + 1)$, with $q = m^2/(1 - x^2)$ | @eq:lgd-assoc-eq |
| Bessel $J_n(kr)$, fixed $n$ | $0 < r < a$ | $r$ | $r$ | $k^2$, with $q = n^2/r$ | @eq:bsl-sl |
| spherical Bessel $j_\ell(kr)$, fixed $\ell$ | $0 < r < a$ | $r^2$ | $r^2$ | $k^2$, with $q = \ell(\ell + 1)$ | @eq:bsl-spherical-radial |
| Hermite $H_n(x)$ | $-\infty < x < \infty$ | $e^{-x^2}$ | $e^{-x^2}$ | $2n$ | @eq:stl-hermite |
| Laguerre $L_n(x)$ | $0 < x < \infty$ | $x\,e^{-x}$ | $e^{-x}$ | $n$ | @sec:stl-polynomials |

In the first four rows $p$ vanishes at the poles of a sphere or at the centre of a disc or a ball. The only condition there is that the mode stays finite. For the Legendre rows that condition, with no other, picks out the eigenvalues.

## Legendre polynomials

The first five are
$$ P_0 = 1 , \quad P_1 = x , \quad P_2 = \tfrac{1}{2}(3x^2 - 1) , \quad P_3 = \tfrac{1}{2}(5x^3 - 3x) , \quad P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3) . $$
Every $P_\ell(1) = 1$, and $P_\ell(-x) = (-1)^\ell P_\ell(x)$, so the even ones are even and the odd ones are odd.

| Line | Formula | Where |
| --- | --- | --- |
| generating function | $\bigl(1 - 2xt + t^2\bigr)^{-1/2} = \sum_\ell P_\ell(x)\,t^\ell$, for $\lvert t\rvert < 1$ | @eq:lgd-generating |
| recurrence | $(\ell + 1)P_{\ell+1} = (2\ell + 1)\,x\,P_\ell - \ell P_{\ell-1}$ | @eq:lgd-recurrence |
| Rodrigues | $P_\ell = \dfrac{1}{2^\ell\,\ell!}\,\dfrac{\mathrm{d}^\ell}{\mathrm{d}x^\ell}(x^2 - 1)^\ell$ | @eq:lgd-rodrigues |
| orthogonality | $\int_{-1}^{1}P_\ell P_m\,\mathrm{d}x = \dfrac{2}{2\ell + 1}\,\delta_{\ell m}$ | @eq:lgd-norm |
| expansion | $c_\ell = \dfrac{2\ell + 1}{2}\int_{-1}^{1}f\,P_\ell\,\mathrm{d}x$ | @eq:lgd-coefficients |
| solutions of Laplace with an axis | $\bigl(A_\ell r^\ell + B_\ell r^{-(\ell+1)}\bigr)P_\ell(\cos\theta)$ | @eq:lgd-axial |

$P_\ell$ has $\ell$ zeros inside $-1 < x < 1$, set as mirror images about $x = 0$. Those at $x \ge 0$ are

| $\ell$ | Zeros with $x \ge 0$ |
| --- | --- |
| 1 | 0 |
| 2 | 0.5774 |
| 3 | 0, 0.7746 |
| 4 | 0.3400, 0.8611 |
| 5 | 0, 0.5385, 0.9062 |

: The zeros of the first Legendre polynomials. {#tbl:f4-legendre-zeros}

## Associated Legendre functions and spherical harmonics

For $m = 0, 1, \dots, \ell$ the associated functions are $P_\ell^m(x) = (1 - x^2)^{m/2}\,\mathrm{d}^mP_\ell/\mathrm{d}x^m$ (@eq:lgd-assoc). With $x = \cos\theta$ the first ones are
$$ P_1^1 = \sin\theta , \qquad P_2^1 = 3\cos\theta\sin\theta , \qquad P_2^2 = 3\sin^2\theta . $$
$P_\ell^m$ has $\ell - m$ zeros inside $-1 < x < 1$, and it vanishes at both poles when $m \ge 1$.

| Line | Formula | Where |
| --- | --- | --- |
| norm | $\int_{-1}^{1}\bigl(P_\ell^m\bigr)^2\mathrm{d}x = \dfrac{2}{2\ell + 1}\,\dfrac{(\ell + m)!}{(\ell - m)!}$ | @eq:lgd-assoc-norm |
| Schmidt, geomagnetism | $S_\ell^m = \sqrt{2(\ell - m)!/(\ell + m)!}\;P_\ell^m$ for $m \ge 1$; mean square of $S_\ell^m\cos m\varphi$ is $1/(2\ell + 1)$ | @eq:lgd-schmidt |
| spherical harmonics, quantum mechanics | $Y_\ell^m = (-1)^m\sqrt{\dfrac{2\ell + 1}{4\pi}\,\dfrac{(\ell - m)!}{(\ell + m)!}}\;P_\ell^m(\cos\theta)\,e^{im\varphi}$ | @eq:lgd-ylm |
| orthonormal on the sphere | $\int\overline{Y_\ell^m}\,Y_{\ell'}^{m'}\,\mathrm{d}\Omega = \delta_{\ell\ell'}\,\delta_{mm'}$ | @sec:lgd-harmonics |
| solutions of Laplace outside a sphere | $r^{-(\ell+1)}P_\ell^m(\cos\theta)\bigl(a_{\ell m}\cos m\varphi + b_{\ell m}\sin m\varphi\bigr)$ | @eq:lgd-general |

For one $\ell$ there are $2\ell + 1$ harmonics. The first ones are $Y_0^0 = 1/\sqrt{4\pi}$, $Y_1^0 = \sqrt{3/(4\pi)}\cos\theta$ and $Y_1^1 = -\sqrt{3/(8\pi)}\sin\theta\,e^{i\varphi}$. This book puts the sign $(-1)^m$ in $Y_\ell^m$ and not in $P_\ell^m$. Many books and programs put it in $P_\ell^m$ and leave it out of $Y_\ell^m$. Their $Y_\ell^m$ is the same as ours, but their $P_\ell^m$ with odd $m$ has the opposite sign. The Schmidt functions of IGRF carry no such sign.

## Bessel functions

$J_n$ is the solution of Bessel's equation $x^2y'' + xy' + (x^2 - n^2)\,y = 0$ (@eq:bsl-bessel) that stays finite at $x = 0$. The second solution $Y_n$ is infinite there, so a disc with no hole uses only $J_n$.

| Line | Formula | Where |
| --- | --- | --- |
| series | $J_n(x) = \sum_j \dfrac{(-1)^j}{j!\,(j + n)!}\left(\dfrac{x}{2}\right)^{2j+n}$ | @eq:bsl-series |
| near the centre | $J_n(x) \approx (x/2)^n/n!$ | @eq:bsl-series |
| two derivatives | $J_0' = -J_1$, $\quad (xJ_1)' = xJ_0$ | @eq:bsl-derivatives |
| far out | $J_n(x) \approx \sqrt{2/(\pi x)}\,\cos\bigl(x - n\pi/2 - \pi/4\bigr)$ | @eq:bsl-large |
| zeros far out | $j_{n,k} \approx (k + n/2 - 1/4)\,\pi$ | @eq:bsl-zeros-large |
| orthogonality on a disc | $\int_0^a J_n(j_{n,k}r/a)\,J_n(j_{n,l}r/a)\,r\,\mathrm{d}r = \tfrac{1}{2}a^2J_{n+1}(j_{n,k})^2\,\delta_{kl}$ | @eq:bsl-orthogonality |
| modes of a drum | $J_n(j_{n,k}r/a)\cos n\varphi$, frequency proportional to $j_{n,k}$ | @eq:bsl-drum-modes |

| $n$ | $j_{n,1}$ | $j_{n,2}$ | $j_{n,3}$ | $j_{n,4}$ |
| --- | --- | --- | --- | --- |
| 0 | 2.4048 | 5.5201 | 8.6537 | 11.7915 |
| 1 | 3.8317 | 7.0156 | 10.1735 | 13.3237 |
| 2 | 5.1356 | 8.4172 | 11.6198 | 14.7960 |
| 3 | 6.3802 | 9.7610 | 13.0152 | 16.2235 |

: The zeros $j_{n,k}$ of $J_n$, as in @tbl:bsl-zeros. {#tbl:f4-bessel-zeros}

## Spherical Bessel functions

In a ball, the radial part of a mode of the Helmholtz equation is $j_\ell(kr)$, with $j_\ell(x) = \sqrt{\pi/(2x)}\,J_{\ell+1/2}(x)$ (@eq:bsl-spherical). The first three are
$$ j_0 = \frac{\sin x}{x} , \qquad j_1 = \frac{\sin x}{x^2} - \frac{\cos x}{x} , \qquad j_2 = \left(\frac{3}{x^3} - \frac{1}{x}\right)\sin x - \frac{3\cos x}{x^2} . $$
Near the centre $j_\ell \approx x^\ell/\bigl(1\cdot 3\cdot 5\cdots(2\ell + 1)\bigr)$, so $j_1 \approx x/3$. Far out $j_\ell \approx \sin(x - \ell\pi/2)/x$, a sine that falls as $1/x$. Since $j_0' = -j_1$, the zeros of $j_0'$ are those of $j_1$. Two modes $j_\ell(z_kr/a)$ and $j_\ell(z_lr/a)$ on the same ball are orthogonal with the weight $r^2$, when both $z$ are zeros of $j_\ell$ or both are zeros of $j_\ell'$.

A ball held at a fixed value on its surface, like the potato of @exr:bsl-potato, uses the zeros of $j_\ell$. A ball of air inside a hard wall uses the zeros of $j_\ell'$ (@eq:bsl-ball).

| $\ell$ | zeros of $j_\ell$ | zeros of $j_\ell'$ after $0$ |
| --- | --- | --- |
| 0 | 3.1416, 6.2832, 9.4248 | 4.4934, 7.7253, 10.9041 |
| 1 | 4.4934, 7.7253, 10.9041 | 2.0816, 5.9404, 9.2058 |
| 2 | 5.7635, 9.0950, 12.3229 | 3.3421, 7.2899, 10.6139 |
| 3 | 6.9879, 10.4171, 13.6980 | 4.5141, 8.5838, 11.9727 |

: The first zeros of the spherical Bessel functions and of their slopes. {#tbl:f4-spherical-zeros}
