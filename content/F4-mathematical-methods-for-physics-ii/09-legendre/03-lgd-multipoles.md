---
title: Multipoles
---

From far away, a cloud of charge looks like a point. If its total charge is zero, it looks like a dipole, and if its dipole is zero too, like something weaker still. The inverse distance of @eq:lgd-inverse turns this picture into a series. Each term has its own power of $1/r$ and its own pattern $P_\ell$ over the sphere, so a few numbers describe the field of a whole cloud.

## Splitting a potential by distance

Let charges $q_i$ sit at the points $\mathbf{r}_i$, all within a distance $R$ of the centre. At a point $\mathbf{r}$ with $r > R$, put @eq:lgd-inverse into the sum of the point potentials, with $r_> = r$ and $r_< = r_i$:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\frac{1}{r^{\ell+1}}\sum_i q_i\,r_i^\ell\,P_\ell(\cos\gamma_i) , $$ {#eq:lgd-multipole}
where $\gamma_i$ is the angle between $\mathbf{r}$ and $\mathbf{r}_i$. This is the **multipole expansion**. The term $\ell = 0$ is the monopole, $\ell = 1$ the dipole, $\ell = 2$ the quadrupole and $\ell = 3$ the octupole. For a smooth cloud, the sum over $i$ becomes an integral over the charge density.

The series is simplest when all the charges sit on the $z$ axis. Then $\gamma_i$ is $\theta$ for a charge above the centre and $\pi - \theta$ for one below it. Since $P_\ell(-x) = (-1)^\ell P_\ell(x)$, both cases fit in one moment for each $\ell$:
$$ V(r, \theta) = \frac{1}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\frac{Q_\ell}{r^{\ell+1}}\,P_\ell(\cos\theta) , \qquad Q_\ell = \sum_i q_i\,z_i^\ell . $$ {#eq:lgd-axial-moments}
Here $Q_0$ is the total charge and $Q_1$ the dipole moment $p$. This is @eq:lgd-axial outside the charges, with the coefficients $B_\ell$ now named by the charges that make them.

@fig:lgd-multipoles shows the first three terms. Each has the pattern $P_\ell(\cos\theta)$ on every sphere round the centre. The monopole is the same in all directions. The dipole is positive on one side and negative on the other. The quadrupole has the same sign at both poles and the opposite sign round the equator.

::: figure fig:lgd-multipoles {fig=f4-09-multipoles width=1}
The first three multipoles, each made of point charges on the axis, with equipotentials in a plane through the axis. (a) A monopole: one charge $q$. (b) A dipole: $q$ and $-q$. (c) A quadrupole: $q$, $-2q$ and $q$. Positive values are solid, negative values dashed. Far away the equipotentials follow $P_0$, $P_1$ and $P_2$ of $\cos\theta$.
:::

## Far away, the lowest term wins

The term $\ell$ falls as $1/r^{\ell+1}$. Each step in $\ell$ brings one more factor $r_i/r$, so far from the charges the terms shrink like a geometric series. The first moment that is not zero gives the field far away. A neutral molecule such as water has $Q_0 = 0$ and a dipole, so its potential falls as $1/r^2$. A molecule of carbon dioxide has no dipole by symmetry, and its potential falls as $1/r^3$.

A static magnetic field has no monopole at all. Outside its sources it is $\mathbf{B} = -\mu_0\nabla\Phi$ with $\nabla^2\Phi = 0$, so @eq:lgd-multipole holds for $\Phi$ with the term $\ell = 0$ missing. Far from a magnet, or from the core of the Earth, the dipole wins. Closer in, the higher terms show, and that is why the field over South America is so weak.

::: example ex:lgd-three-charges (A linear quadrupole)
Charges $q$, $-2q$ and $q$ sit on the $z$ axis at $z = d$, $0$ and $-d$, with $q = \qty{1}{nC}$ and $d = \qty{1}{cm}$. Find the potential at $r = \qty{5}{cm}$ on the axis and on the equator, exactly and from the multipoles.

*Estimate.* The total charge and the dipole are zero, so the quadrupole wins. Its size is about $kq\,d^2/r^3 = \qty{7.2}{V}$, with $k = 1/(4\pi\varepsilon_0) = \qty{8.988e9}{N.m^2/C^2}$.

*Solution.* The moments are $Q_0 = 0$, $Q_1 = qd - qd = 0$, and for even $\ell \ge 2$, $Q_\ell = q\,d^\ell + q\,(-d)^\ell = 2q\,d^\ell$. The odd moments vanish. The quadrupole term is
$$ V_2 = \frac{2k\,q\,d^2}{r^3}\,P_2(\cos\theta) , $$
which is $\qty{14.380}{V}$ on the axis and half of that, with the opposite sign, on the equator. The exact sums of the three point potentials are $\qty{14.979}{V}$ on the axis and $\qty{-6.981}{V}$ on the equator. The quadrupole is \qty{4.0}{\%} low on the axis and \qty{3.0}{\%} high in size on the equator. Adding the term $\ell = 4$ brings both within \qty{0.2}{\%}: $\qty{14.955}{V}$ and $\qty{-6.974}{V}$. @fig:lgd-three-charges follows the potential round the whole circle.

*Check.* Each step in $\ell$ brings a factor $(d/r)^2 = 0.04$ times a ratio of the $P_\ell$. On the axis the ratio of the $P_\ell$ is $1$, and the errors \qty{4.0}{\%} and \qty{0.16}{\%} differ by that factor.
:::

::: figure fig:lgd-three-charges {fig=f4-09-three-charges width=1 interactive=lgd-three-charges}
The potential of @ex:lgd-three-charges on the circle $r = \qty{5}{cm}$, against $\theta$. (a) The exact value (accent), the quadrupole term (dashed) and the sum up to $\ell = 4$ (thin), which lies on the exact curve. (b) The errors of the two sums, in percent of the largest value, \qty{14.979}{V}. In the moving figure, you set the radius of the circle and the last term of the sum, and watch the error grow as the circle shrinks toward the charges.
:::

## Where the series fails

On the axis of @ex:lgd-three-charges the sum is a geometric series. For $\theta = 0$ every $P_\ell$ is $1$, and
$$ V = \frac{2k\,q}{r}\left(\frac{d^2}{r^2} + \frac{d^4}{r^4} + \frac{d^6}{r^6} + \dots\right) = \frac{2k\,q\,d^2}{r\,(r^2 - d^2)} . $$
The closed form is exact for $r > d$. As $r$ comes down to $d$, the ratio $d^2/r^2$ reaches $1$, and the series stops closing in (@fig:lgd-range). Inside $r < d$ it diverges, though the potential there is finite between the charges.

The rule holds for every cloud. The series of @eq:lgd-multipole converges outside the sphere through the farthest charge, and the closer a point is to that sphere, the more terms it needs. Inside the charges the expansion must use the powers $r^\ell$ instead. The terms that fit depend on where you stand, as in @eq:lgd-axial.

::: figure fig:lgd-range {fig=f4-09-range width=1}
The series of @ex:lgd-three-charges on the axis, against $r/d$. (a) On log scales, the terms $\ell = 2$, $4$ and $6$ fall as $(d/r)^{\ell+1}$, with slopes $-3$, $-5$ and $-7$, and all meet at $r = d$. (b) The sums up to $\ell = 2$, $4$ and $10$ divided by the exact value, for $r$ from $d$ to $4d$. They close in on $1$ far away and fall short more and more as $r$ comes down to $d$ (dashed line).
:::

The moments depend on where the centre is put. One charge $q$ at $z = s$ has $Q_1 = qs$, a dipole, though nothing about it is a dipole. Only the first moment that is not zero is the same for every centre. For the Earth this matters: the best centre for its dipole sits a few hundred kilometres from the centre of the Earth. The second part of this chapter finds it from the coefficients of degree 2.

::: check chk:lgd-multipoles
1. A charge $2q$ sits at the centre and charges $-q$ at $z = \pm d$. What is the first moment that is not zero? How does the potential fall far away?
2. Which multipole of a magnet does a compass at \qty{1}{m} mostly feel? Why?
3. Why does the series of @eq:lgd-axial-moments for @ex:lgd-three-charges fail at $r = \qty{0.5}{cm}$ on the axis?
:::
