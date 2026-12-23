---
title: Laplace in spherical coordinates
---

The ground of the Earth, the surface of a charged ball and the shell of an atom are spheres. In Cartesian coordinates a sphere is $x^2 + y^2 + z^2 = a^2$, and a condition on it mixes all three coordinates. In spherical coordinates the same sphere is $r = a$, one coordinate held fixed, as the edge $x = 0$ of the plate of Chapter 7 was. So the Laplace equation should separate in $r$, $\theta$ and $\varphi$, and each condition on a sphere should fall on one factor.

## Separation

The coordinates are the distance $r$ from the centre, the angle $\theta$ from the axis and the angle $\varphi$ round it (@fig:lgd-coords). F3, Chapter 9, found the Laplacian in them:
$$ \nabla^2 V = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial V}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial V}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 V}{\partial\varphi^2} . $$ {#eq:lgd-laplacian}

::: figure fig:lgd-coords {fig=f4-09-coords width=0.8}
Spherical coordinates. A point P sits at the distance $r$ from the centre, at the angle $\theta$ from the axis $z$ and at the angle $\varphi$ round it from the plane of $x$ and $z$. The sphere $r = a$ (thin) is one value of one coordinate. A problem with an axis of symmetry along $z$ does not depend on $\varphi$.
:::

Start with problems that have an axis of symmetry, so that $V$ does not depend on $\varphi$ and the last term drops. Try a product, $V = R(r)\,\Theta(\theta)$, as Chapter 7 did. Put it into @eq:lgd-laplacian, multiply by $r^2$ and divide by $R\,\Theta$:
$$ \frac{1}{R}\frac{\mathrm{d}}{\mathrm{d}r}\left(r^2\frac{\mathrm{d}R}{\mathrm{d}r}\right) = -\frac{1}{\Theta\sin\theta}\frac{\mathrm{d}}{\mathrm{d}\theta}\left(\sin\theta\,\frac{\mathrm{d}\Theta}{\mathrm{d}\theta}\right) . $$
The left side depends only on $r$ and the right side only on $\theta$. Both must equal one constant, which we call $\lambda$. The angle part becomes simpler in the variable $x = \cos\theta$. Then $\mathrm{d}/\mathrm{d}\theta = -\sin\theta\,\mathrm{d}/\mathrm{d}x$ and $\sin^2\theta = 1 - x^2$, so
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) + \lambda\,\Theta = 0 , \qquad \frac{\mathrm{d}}{\mathrm{d}r}\left(r^2\frac{\mathrm{d}R}{\mathrm{d}r}\right) = \lambda R . $$ {#eq:lgd-separated}
The angle equation is @eq:stl-legendre, the Legendre problem of Chapter 8. Its interval $-1 < x < 1$ runs from the south pole to the north pole of every sphere round the centre.

## The poles fix the eigenvalue

A potential near a sphere has no reason to be infinite on its axis. So $\Theta$ must stay finite at both poles, $x = 1$ and $x = -1$. Chapter 8 showed that this condition, with no other, picks out the eigenvalues and eigenfunctions (@eq:stl-legendre-eigen)
$$ \lambda = \ell(\ell + 1) , \qquad \Theta = P_\ell(\cos\theta) , \qquad \ell = 0, 1, 2, \dots $$ {#eq:lgd-eigen}
with $P_0 = 1$, $P_1 = x$, $P_2 = \tfrac{1}{2}(3x^2 - 1)$ and so on.

What goes wrong for other values? Take $\lambda = \nu(\nu + 1)$ with $\nu$ not a whole number, and follow the solution that is finite at the north pole, scaled to $1$ there. Toward the south pole it grows without bound, like the logarithm of $1 + x$ (@fig:lgd-ends). The pole is a single point on the sphere, but the same factor sits on every sphere round the centre. So the potential would be infinite all along the negative $z$ axis. That is the potential of a line of charge on the axis, and none is there. Only the whole numbers $\nu = \ell$ give a solution that is finite at both poles, and that solution is a polynomial.

::: figure fig:lgd-ends {fig=f4-09-ends width=1}
Solutions of the angle equation of @eq:lgd-separated with $\lambda = \nu(\nu + 1)$, each finite at the north pole $x = 1$ and scaled to $1$ there. For $\nu = 2$ (accent) the solution is $P_2$, finite at both poles. For $\nu = 1.8$ and $\nu = 2.2$ (dashed) it runs off to $+\infty$ and to $-\infty$ at the south pole $x = -1$. (a) The whole range. (b) Near the south pole, against $1 + x$ on a log scale from $10^{-6}$ to $1$. There the two run off along straight lines, as a logarithm of $1 + x$ does.
:::

## The radial powers

With $\lambda = \ell(\ell + 1)$ the radial equation of @eq:lgd-separated is $(r^2R')' = \ell(\ell + 1)R$. A power $R = r^k$ gives $k(k + 1) = \ell(\ell + 1)$, so $k = \ell$ or $k = -\ell - 1$. The general solution with an axis of symmetry is the sum of all the products:
$$ V(r, \theta) = \sum_{\ell=0}^{\infty}\left(A_\ell\,r^\ell + \frac{B_\ell}{r^{\ell+1}}\right)P_\ell(\cos\theta) . $$ {#eq:lgd-axial}
The two powers suit two regions (@fig:lgd-radial). Inside a ball with no charge in it, $V$ must be finite at the centre, so every $B_\ell = 0$. Outside a ball, a potential that fades far away needs every $A_\ell = 0$. The conditions on the sphere $r = a$ then fix the coefficients that are left, one for each $\ell$.

::: figure fig:lgd-radial {fig=f4-09-radial width=1}
The radial factors of @eq:lgd-axial for $\ell = 0$ to $3$, scaled to $1$ on the sphere $r = a$ (dashed line). Inside it the powers $(r/a)^\ell$ (left) are finite at the centre; outside it the powers $(a/r)^{\ell+1}$ (right) fade far away. The larger $\ell$, the faster both change near the sphere. The case $\ell = 1$ is in accent.
:::

The first terms are old friends. For $\ell = 0$ they are a constant and $1/r$, the potential of a point charge. For $\ell = 1$ they are $r\cos\theta = z$, the potential of a uniform field, and $\cos\theta/r^2$, the potential of a dipole. The term $r^2P_2$ is $z^2 - \tfrac{1}{2}(x^2 + y^2)$ in Cartesian coordinates. Its Laplacian is $2 - 1 - 1 = 0$, a quick check. Each $r^\ell P_\ell$ is a polynomial in $x$, $y$ and $z$ of degree $\ell$ with a zero Laplacian.

::: example ex:lgd-cos-sphere (A sphere with V0 cos θ on it)
A thin shell of radius $a = \qty{10}{cm}$ holds the potential $V = V_0\cos\theta$ on its surface, with $V_0 = \qty{10}{V}$. There is no charge inside or outside it. Find the potential everywhere, the field inside and the charge on the shell.

*Estimate.* The potential on the shell is a pure $P_1$. So only $\ell = 1$ can appear, inside and outside, and the field inside should be about $V_0/a = \qty{100}{V/m}$.

*Solution.* Inside, only $A_1$ survives, and $A_1a = V_0$. Outside, only $B_1$ survives, and $B_1/a^2 = V_0$. So
$$ V = V_0\,\frac{r}{a}\cos\theta = V_0\,\frac{z}{a} \quad (r < a) , \qquad V = V_0\,\frac{a^2}{r^2}\cos\theta \quad (r > a) . $$ {#eq:lgd-cos-sphere}
Inside, the field is uniform, $\mathbf{E} = -\nabla V = -(V_0/a)\,\hat{\mathbf{z}}$, of size \qty{100}{V/m} and pointing to the south pole. Outside, the potential is that of a dipole, $p\cos\theta/(4\pi\varepsilon_0 r^2)$, with $p = 4\pi\varepsilon_0 a^2 V_0 = \qty{1.11e-11}{C.m}$. The charge sits on the shell, where the radial field jumps. Right outside the shell $E_r = 2V_0\cos\theta/a$, and right inside $E_r = -V_0\cos\theta/a$, so
$$ \sigma = \varepsilon_0\left(E_r^\mathrm{out} - E_r^\mathrm{in}\right) = \frac{3\varepsilon_0 V_0}{a}\cos\theta , $$
which is \qty{2.66e-9}{C/m^2} at the north pole (@fig:lgd-cos-sphere).

*Check.* The dipole moment of this charge is $\int \sigma\,a\cos\theta\,\mathrm{d}A = (3\varepsilon_0V_0/a)\,a\cdot 2\pi a^2\cdot\tfrac{2}{3} = 4\pi\varepsilon_0 a^2V_0$, the same $p$. The two potentials agree on the shell, as they must.
:::

::: figure fig:lgd-cos-sphere {fig=f4-09-cos-sphere width=0.8}
The potential of @ex:lgd-cos-sphere in a plane through the axis. The equipotentials $V = \pm 2$, $\pm 4$, $\pm 6$ and $\pm\qty{8}{V}$ are straight and evenly spaced inside the shell, where the field is uniform. Outside they are those of a dipole. The charge on the shell, $\sigma \propto \cos\theta$, is positive on the upper half (accent) and negative on the lower half.
:::

The shell of @ex:lgd-cos-sphere is not a toy. @sec:lgd-spheres shows that a metal ball in a uniform field carries the same charge $\sigma \propto \cos\theta$, and the field it makes outside is again a dipole.

::: check chk:lgd-spherical
1. Which two powers of $r$ go with $P_3(\cos\theta)$? Which one may appear inside a ball with no charge?
2. Is $V = r^2P_2(\cos\theta) + 1/r$ a solution of the Laplace equation? Where?
3. Why does the condition at the poles rule out $\lambda = 3$ in @eq:lgd-separated?
:::
