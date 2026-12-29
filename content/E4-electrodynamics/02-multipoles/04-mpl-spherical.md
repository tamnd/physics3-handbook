---
title: Spherical moments
---

The Cartesian moments grow fast. A symmetric tensor of rank $\ell$ in three dimensions has $(\ell + 1)(\ell + 2)/2$ components, and the traces take away $(\ell - 1)\ell/2$ of them, which leaves $2\ell + 1$ (@ex:lgd-degree-two). For the octupole, $\ell = 3$, that is 7 numbers out of 10, and the bookkeeping of traces gets heavy. The spherical harmonics of F4 give the $2\ell + 1$ free numbers of each order directly, with no traces to remove.

## Moments from the spherical harmonics

F4 wrote the series with one Legendre polynomial for each charge, $P_\ell(\cos\gamma_n)$, where $\gamma_n$ is the angle between the far point and the charge (@eq:lgd-multipole). The **addition theorem** of the spherical harmonics splits that polynomial into a part for the charge and a part for the far point [@jackson1999, Section 3.6]:
$$ P_\ell(\cos\gamma) = \frac{4\pi}{2\ell + 1}\sum_{m=-\ell}^{\ell}Y_\ell^{m*}(\theta', \varphi')\,Y_\ell^m(\theta, \varphi) , $$ {#eq:mpl-addition}
with the functions $Y_\ell^m$ of @eq:lgd-ylm. Put it into @eq:lgd-multipole, and the potential outside a sphere that holds all the charges is
$$ V(\mathbf{r}) = \frac{1}{\varepsilon_0}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}\frac{q_{\ell m}}{2\ell + 1}\,\frac{Y_\ell^m(\theta, \varphi)}{r^{\ell+1}} , \qquad q_{\ell m} = \sum_n q_n\,r_n^\ell\,Y_\ell^{m*}(\theta_n, \varphi_n) . $$ {#eq:mpl-spherical}
The numbers $q_{\ell m}$ are the **spherical moments**. For a smooth density the sum becomes $\int\rho\,r'^\ell\,Y_\ell^{m*}\,\mathrm{d}V'$. The potential is real, and $Y_\ell^{-m} = (-1)^mY_\ell^{m*}$, so $q_{\ell,-m} = (-1)^m q_{\ell m}^*$. For each $\ell$ the moment $q_{\ell 0}$ is real, and each pair $\pm m$ gives one complex number, two real ones. That makes $1 + 2\ell$ real numbers, the count of the Cartesian moments without their traces.

## Inside and outside

The same addition theorem works the other way round. At a point closer to the origin than every charge, @eq:lgd-inverse takes $r_< = r$ and $r_> = r_n$, and
$$ V(\mathbf{r}) = \frac{1}{\varepsilon_0}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}\frac{r^\ell\,Y_\ell^m(\theta, \varphi)}{2\ell + 1}\sum_n\frac{q_n\,Y_\ell^{m*}(\theta_n, \varphi_n)}{r_n^{\ell+1}} . $$ {#eq:mpl-inside}
The inner moments now carry $r_n^{-\ell-1}$, so far charges count little in the high terms, and the potential near the origin is a sum of the harmonic polynomials $r^\ell Y_\ell^m$. If the charges lie on both sides of the point, the series splits at it: the charges inside the radius $r$ give the outer series and those outside give the inner one.

Two equal charges $q$ at $z = \pm a$ show what the inner series says. Only even $\ell$ and $m = 0$ survive, and
$$ V = \frac{2q}{4\pi\varepsilon_0a}\left(1 + \frac{r^2}{a^2}P_2(\cos\theta) + \frac{r^4}{a^4}P_4(\cos\theta) + \cdots\right) . $$
The term $\ell = 2$ is $(z^2 - \tfrac{1}{2}x^2 - \tfrac{1}{2}y^2)/a^2$ times the first. A positive test charge at the centre is pushed back along $z$ and pushed away along $x$ and $y$. This is the saddle of Earnshaw's theorem (@sec:bnd-uniqueness): near any point free of charge, the first term after the constant that is not zero is a harmonic polynomial, and no harmonic polynomial has a minimum. The Paul trap of @ex:bnd-paul is a pure term $\ell = 2$ of this inner series, with a sign that flips in time.

## Cartesian and spherical side by side

Write $r^\ell Y_\ell^{m*}$ as a polynomial in $x$, $y$ and $z$ from @eq:lgd-ylm, and compare with @eq:mpl-moments term by term. For $\ell = 1$, $rY_1^{0} = \sqrt{3/4\pi}\,z$ and $rY_1^{1*} = -\sqrt{3/8\pi}\,(x - iy)$. For $\ell = 2$, $r^2Y_2^{2*} = \tfrac{1}{4}\sqrt{15/2\pi}\,(x - iy)^2$, and $(x - iy)^2 = x^2 - y^2 - 2ixy$, with $\sum q_n(x_n^2 - y_n^2) = (Q_{xx} - Q_{yy})/3$ and $\sum q_nx_ny_n = Q_{xy}/3$. @tbl:mpl-dictionary collects the results.

| $\ell$ | Cartesian | Spherical |
| --- | --- | --- |
| 0 | $q$ | $q_{00} = q/\sqrt{4\pi}$ |
| 1 | $p_x$, $p_y$, $p_z$ | $q_{10} = \sqrt{3/4\pi}\,p_z$, $\quad q_{11} = -\sqrt{3/8\pi}\,(p_x - ip_y)$ |
| 2 | $Q_{zz}$ | $q_{20} = \tfrac{1}{2}\sqrt{5/4\pi}\,Q_{zz}$ |
| 2 | $Q_{xz}$, $Q_{yz}$ | $q_{21} = -\tfrac{1}{3}\sqrt{15/8\pi}\,(Q_{xz} - iQ_{yz})$ |
| 2 | $Q_{xx} - Q_{yy}$, $Q_{xy}$ | $q_{22} = \tfrac{1}{12}\sqrt{15/2\pi}\,(Q_{xx} - 2iQ_{xy} - Q_{yy})$ |

: The moments up to $\ell = 2$ in both forms, with the functions $Y_\ell^m$ of @eq:lgd-ylm. The moments with negative $m$ follow from $q_{\ell,-m} = (-1)^mq_{\ell m}^*$. {#tbl:mpl-dictionary}

The table sorts the five numbers of $Q_{ij}$ by how they turn about the $z$ axis. The moment $q_{20}$ does not change under a turn by $\varphi_0$ about $z$. The moment $q_{21}$ picks up the phase $e^{-i\varphi_0}$, and $q_{22}$ the phase $e^{-2i\varphi_0}$, so they repeat after one turn and after half a turn. A turn about any axis mixes the five $q_{2m}$ among themselves and never with $q_{1m}$ or $q_{3m}$. That is why the sum $\sum_m\lvert q_{\ell m}\rvert^2$ is the same in all axes, the measure of the strength of each degree that F4 used for the Earth (@eq:lgd-lowes).

@fig:mpl-harmonics puts a simple set of charges beside each pattern. The linear quadrupole has only $q_{20}$. The square quadrupole has only $q_{2,\pm 2}$. The pair of opposite magnets of the opening, two dipoles along $z$ side by side along $x$, has a magnetic potential proportional to $xz/r^5$, so it has only $m = \pm 1$.

::: figure fig:mpl-harmonics {fig=e4-02-harmonics width=1}
The patterns $\mathrm{Re}\,Y_\ell^m$ on a sphere for $\ell = 0$, $1$, $2$ and $m \ge 0$, positive in accent and negative in grey, seen from \qty{20}{°} above the equator. Under each pattern is a set of point charges whose first moment has that pattern and no other. They are one charge; a pair along $z$; a pair along $x$; the line $q$, $-2q$, $q$ along $z$; two opposite pairs in the plane $xz$; and the square in the plane $xy$.
:::

::: example ex:mpl-square (The square quadrupole in both forms)
Find the spherical moments of the square quadrupole of @fig:mpl-quads (b), and check that @eq:mpl-spherical gives the same potential as @eq:mpl-expansion.

*Estimate.* The square has no axis of symmetry along $z$, and a turn by $90°$ about $z$ changes the sign of every charge. So $q_{20}$ must be zero, and only moments that change sign under that turn can survive. Those are $m = \pm 2$, since $e^{\pm 2i\cdot 90°} = -1$.

*Solution.* From the tensor, $Q_{xx} - Q_{yy} = 12qa^2$, and $Q_{zz} = Q_{xz} = Q_{yz} = Q_{xy} = 0$. @tbl:mpl-dictionary gives $q_{20} = q_{21} = 0$ and
$$ q_{22} = q_{2,-2} = \tfrac{1}{12}\sqrt{15/2\pi}\times 12qa^2 = \sqrt{15/2\pi}\;qa^2 = 1.545\,qa^2 . $$
The two terms of @eq:mpl-spherical add to twice the real part of one:
$$ V = \frac{2\,q_{22}}{5\varepsilon_0r^3}\,\mathrm{Re}\,Y_2^2 = \frac{2qa^2}{5\varepsilon_0r^3}\,\frac{15}{2\pi}\,\frac{\sin^2\theta\cos 2\varphi}{4} = \frac{3qa^2\sin^2\theta\cos 2\varphi}{4\pi\varepsilon_0r^3} . $$
@eq:mpl-expansion gives $Q_{ij}x_ix_j/(8\pi\varepsilon_0r^5) = 6qa^2(x^2 - y^2)/(8\pi\varepsilon_0r^5)$, and $x^2 - y^2 = r^2\sin^2\theta\cos 2\varphi$. The two agree.

*Check.* On the $x$ axis, at the distance $r$ from the centre, the exact potential is $q/(4\pi\varepsilon_0)\,[1/(r - a) + 1/(r + a) - 2/\sqrt{r^2 + a^2}]$, which for $r \gg a$ is $3qa^2/(4\pi\varepsilon_0r^3)$, as the formula gives at $\theta = 90°$, $\varphi = 0$.
:::

The spherical moments also say which moments a quantum system can have. A nucleus with spin $I$ can have moments only up to $\ell = 2I$. So nuclei with spin $0$ or $1/2$, such as $^{4}\mathrm{He}$, $^{12}\mathrm{C}$ and the proton, have no quadrupole moment at all, and the nuclei of @sec:mpl-quadrupole all have spin $1$ or more [@krane1988].

::: check chk:mpl-spherical
1. How many real numbers fix the moments of order $\ell = 4$? How many components does a symmetric tensor of rank 4 have?
2. Of the moments of order 2 of a set of charges, only $q_{21}$ and $q_{2,-1}$ are not zero. Which components of $Q_{ij}$ are not zero?
3. Why does the inner series @eq:mpl-inside have no term $\ell = 1$ at the centre of a cube with eight equal charges at its corners? Which is its first term after the constant?
:::
