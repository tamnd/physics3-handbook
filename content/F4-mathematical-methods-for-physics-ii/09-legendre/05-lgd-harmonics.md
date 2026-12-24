---
title: Spherical harmonics
---

The field of the Earth has no axis of symmetry. The weak patch over South America and the strong one south of Australia sit at different longitudes, so the potential depends on $\varphi$ as well. The patterns of @sec:lgd-polynomials are bands round the axis, and they cannot make such a map. This section keeps the last term of @eq:lgd-laplacian and finds the patterns that also turn round the axis.

## The turn round the axis

Try a product again, now with three factors, $V = R(r)\,\Theta(\theta)\,\Phi(\varphi)$. The radial part is the same as before. The angle $\varphi$ separates from $\theta$ with a second constant, and the equation for $\Phi$ is that of a string:
$$ \frac{\mathrm{d}^2\Phi}{\mathrm{d}\varphi^2} = -m^2\,\Phi , \qquad \Phi = \cos m\varphi \ \text{or} \ \sin m\varphi . $$
A full turn round the axis brings a point back to itself, so $\Phi$ must repeat after $2\pi$. That makes $m$ a whole number, as for a wave that runs round a closed loop of string. The equation in $x = \cos\theta$ gains one term:
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) + \left(\ell(\ell + 1) - \frac{m^2}{1 - x^2}\right)\Theta = 0 . $$ {#eq:lgd-assoc-eq}
For $m = 0$ it is the Legendre equation. For each $m$ it is again a Sturm-Liouville problem on $-1 < x < 1$, and the poles again ask for a finite solution. The new term blows up at the poles, so the solution must vanish there, like $(1 - x^2)^{m/2}$.

Differentiate the polynomial $P_\ell$ $m$ times and multiply by $(1 - x^2)^{m/2}$. The result solves @eq:lgd-assoc-eq. These finite solutions are called the associated Legendre functions:
$$ P_\ell^m(x) = (1 - x^2)^{m/2}\,\frac{\mathrm{d}^m P_\ell}{\mathrm{d}x^m} , \qquad m = 0, 1, \dots, \ell . $$ {#eq:lgd-assoc}
For $m > \ell$ the derivative of the polynomial $P_\ell$ is zero, and nothing is left. The first ones, with $\sin\theta = (1 - x^2)^{1/2}$, are
$$ P_1^1 = \sin\theta , \qquad P_2^1 = 3\cos\theta\sin\theta , \qquad P_2^2 = 3\sin^2\theta , \qquad P_3^2 = 15\cos\theta\sin^2\theta . $$
Many books on quantum mechanics put a sign $(-1)^m$ in front of @eq:lgd-assoc. Geomagnetism does not. The sign changes no pattern, only the sign of the coefficient that goes with it.

## Patterns on the sphere

The products $P_\ell^m(\cos\theta)\cos m\varphi$ and $P_\ell^m(\cos\theta)\sin m\varphi$ are called the real spherical harmonics. For one $\ell$ there is one with $m = 0$ and two for each $m$ from $1$ to $\ell$, so $2\ell + 1$ in all. Add the radial powers of @eq:lgd-axial, and the general solution outside a sphere is
$$ V = \sum_{\ell=0}^{\infty}\sum_{m=0}^{\ell}\frac{1}{r^{\ell+1}}\,P_\ell^m(\cos\theta)\left(a_{\ell m}\cos m\varphi + b_{\ell m}\sin m\varphi\right) . $$ {#eq:lgd-general}
Count the coefficients from $\ell = 1$ to $\ell = 13$: $3 + 5 + \dots + 27 = 195$. These are the 195 numbers of the opening. The term $\ell = 0$ is a monopole, and a magnet has none.

Where is a harmonic zero? The factor $\cos m\varphi$ vanishes on $2m$ half meridians, which make $m$ great circles through the poles. The factor $P_\ell^m$ has $\ell - m$ zeros between the poles, each a circle of latitude. So a harmonic of degree $\ell$ has $\ell$ nodal lines in all, and they cut the sphere into patches of alternate sign (@fig:lgd-harmonic). For $m = 0$ all the lines are circles of latitude, the zonal bands of @sec:lgd-polynomials. For $m = \ell$ they are all meridians, and the patches are slices of an orange.

::: figure fig:lgd-harmonic {fig=f4-09-harmonic width=1 interactive=lgd-harmonics}
The harmonic $\ell = 3$, $m = 2$. (a) The sphere seen from \qty{20}{°} above its equator, with the pattern $P_3^2(\cos\theta)\cos 2\varphi$ positive (accent) and negative (grey). Its three nodal lines are two great circles through the poles and the equator. (b) The factor in latitude, $P_3^2(\cos\theta)$ in the Schmidt scale of @eq:lgd-schmidt, against $\theta$: zero at both poles and once in between. In the moving figure, you set $\ell$ and $m$ and count the nodal lines.
:::

The same count gives the harmonics a shape in Cartesian coordinates. Times $r^\ell$, a harmonic of degree $\ell$ becomes a polynomial of degree $\ell$ in $x$, $y$ and $z$. That polynomial solves the Laplace equation. @ex:lgd-degree-two lists the five of degree 2. @fig:lgd-harmonics shows all the patterns up to $\ell = 3$.

::: figure fig:lgd-harmonics {fig=f4-09-harmonics width=1}
The real spherical harmonics $P_\ell^m(\cos\theta)\cos m\varphi$ for $\ell = 0$ to $3$, seen from \qty{20}{°} above the equator. Each row holds one $\ell$, with $m = 0$ to $\ell$ from left to right. Positive patches are accent and negative ones grey. The first column holds the zonal bands; the last ones of each row are slices.
:::

## Orthogonal on the sphere

Two different harmonics are orthogonal on the sphere: the integral of their product over $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ is zero. The turn round the axis does half the work, since $\cos m\varphi$ and $\cos m'\varphi$ are orthogonal on a full turn when $m \ne m'$. For the same $m$, two functions $P_\ell^m$ and $P_{\ell'}^m$ solve one Sturm-Liouville problem with two eigenvalues. Chapter 8 then makes them orthogonal with the weight $1$. Their norms grow fast with $m$:
$$ \int_{-1}^{1}\left(P_\ell^m\right)^2\mathrm{d}x = \frac{2}{2\ell + 1}\,\frac{(\ell + m)!}{(\ell - m)!} . $$ {#eq:lgd-assoc-norm}
For $\ell = m = 13$ the ratio of factorials is $26!$, about $4 \times 10^{26}$. Raw functions of such sizes are no use in a table of coefficients, so each field scales them.

Geomagnetism uses the Schmidt semi-normalized functions,
$$ S_\ell^0 = P_\ell , \qquad S_\ell^m = \sqrt{\frac{2\,(\ell - m)!}{(\ell + m)!}}\;P_\ell^m \quad (m \ge 1) . $$ {#eq:lgd-schmidt}
With them, every pattern $S_\ell^m\cos m\varphi$ of one degree has the same mean square over the sphere, $1/(2\ell + 1)$. So the coefficients of one degree compare directly, and a large one means a strong part of the field.

Quantum mechanics uses complex patterns, $e^{im\varphi}$ with $m$ from $-\ell$ to $\ell$. It scales each one so that the integral of its square over the sphere is $1$:
$$ Y_\ell^m(\theta, \varphi) = (-1)^m\sqrt{\frac{2\ell + 1}{4\pi}\,\frac{(\ell - m)!}{(\ell + m)!}}\;P_\ell^m(\cos\theta)\,e^{im\varphi} , \qquad \int\lvert Y_\ell^m\rvert^2\,\mathrm{d}\Omega = 1 . $$ {#eq:lgd-ylm}
The patterns are the same in both, but the scales differ. For $\ell = 1$, $m = 0$ the Schmidt function is $\cos\theta$, while $Y_1^0 = \sqrt{3/(4\pi)}\cos\theta = 0.489\cos\theta$. A coefficient copied from one table into a formula of the other is wrong by such a factor. In Q2 the patterns $Y_\ell^m$ are the angular parts of the states of the hydrogen atom. There $\ell$ labels the angular momentum and $m$ its part along $z$.

::: example ex:lgd-degree-two (The five patterns of degree 2)
Write the five Schmidt harmonics of degree 2 as polynomials in $x$, $y$ and $z$ on the unit sphere. Check that two of them have the mean square $1/5$.

*Estimate.* A polynomial of degree 2 has six terms, $x^2$, $y^2$, $z^2$, $xy$, $yz$ and $zx$. The Laplace equation removes one combination, so five should be left.

*Solution.* On the unit sphere $z = \cos\theta$, $x = \sin\theta\cos\varphi$ and $y = \sin\theta\sin\varphi$. @eq:lgd-schmidt gives $S_2^1 = \sqrt{1/3}\,P_2^1 = \sqrt{3}\cos\theta\sin\theta$ and $S_2^2 = \sqrt{1/12}\,P_2^2 = \tfrac{\sqrt{3}}{2}\sin^2\theta$. With $\cos 2\varphi = \cos^2\varphi - \sin^2\varphi$ the five are
$$ \tfrac{1}{2}(3z^2 - 1) , \qquad \sqrt{3}\,zx , \qquad \sqrt{3}\,yz , \qquad \tfrac{\sqrt{3}}{2}(x^2 - y^2) , \qquad \sqrt{3}\,xy . $$
Each solves the Laplace equation once $r^2$ is put for the $1$ in the first. On the sphere the means are $\langle z^2\rangle = 1/3$, $\langle z^4\rangle = 1/5$ and $\langle z^2x^2\rangle = 1/15$. Then $\langle 3z^2x^2\rangle = 3/15 = 1/5$, and $\tfrac{1}{4}\langle 9z^4 - 6z^2 + 1\rangle = \tfrac{1}{4}(9/5 - 2 + 1) = 1/5$.

*Check.* The six terms less the one combination $x^2 + y^2 + z^2$ leave five, the count $2\ell + 1$. For any $\ell$ the same count gives $\tfrac{1}{2}(\ell + 1)(\ell + 2) - \tfrac{1}{2}(\ell - 1)\ell = 2\ell + 1$.
:::

::: check chk:lgd-harmonics
1. How many nodal lines does the harmonic $\ell = 5$, $m = 3$ have? How many are circles of latitude?
2. How many coefficients does a model of the field to degree 10 have?
3. A table gives the Schmidt coefficient of $\cos\theta$ as $g$. What is the coefficient of $Y_1^0$ that gives the same potential?
:::
