---
title: The expansion in 1/r
---

Seen from far away, any set of charges looks like a point charge. If its total charge is zero it looks like a dipole, and if its dipole is zero too it looks like something weaker still. F4 turned this picture into a series for charges on one axis, with one Legendre polynomial in each term (@eq:lgd-axial-moments). Molecules, nuclei and magnets are not lined up on an axis, so this section writes the same series for charges anywhere. The coefficients become a scalar, a vector and a tensor, and each changes in its own way when we move the origin.

## The potential far away

Let charges $q_n$ sit at the points $\mathbf{r}'_n$, all inside a sphere of radius $R$ round the origin, and look at a point $\mathbf{r}$ with $r > R$ (@fig:mpl-far). We use the summation convention of F4: an index that appears twice in a term is summed over $1$, $2$, $3$, and $x_i$ are the components of $\mathbf{r}$.

::: figure fig:mpl-far {fig=e4-02-far width=0.8}
A set of charges inside a sphere of radius $R$ round the origin O (grey), and a far point P at $\mathbf{r}$. The charge at $\mathbf{r}'$ is at the distance $\lvert\mathbf{r} - \mathbf{r}'\rvert$ from P, and $\gamma$ is the angle between $\mathbf{r}$ and $\mathbf{r}'$. The series in $1/r$ converges for every P outside the sphere.
:::

::: derivation der:mpl-taylor (The inverse distance as a series) {lean="none: a Taylor series in three variables with its remainder is not in physics3-lean yet; it is asked for"}
Expand $f(\mathbf{r} - \mathbf{r}') = 1/\lvert\mathbf{r} - \mathbf{r}'\rvert$ as a Taylor series in the small vector $\mathbf{r}'$:
$$ f(\mathbf{r} - \mathbf{r}') = f(\mathbf{r}) - x'_i\,\partial_i f + \tfrac{1}{2}\,x'_ix'_j\,\partial_i\partial_j f - \cdots . $$
The derivatives of $1/r$ are
$$ \partial_i\frac{1}{r} = -\frac{x_i}{r^3} , \qquad \partial_i\partial_j\frac{1}{r} = \frac{3x_ix_j - r^2\delta_{ij}}{r^5} . $$
So
$$ \frac{1}{\lvert\mathbf{r} - \mathbf{r}'\rvert} = \frac{1}{r} + \frac{x'_i\,x_i}{r^3} + \frac{x'_ix'_j\,(3x_ix_j - r^2\delta_{ij})}{2r^5} + \cdots . $$
In the last term, $x'_ix'_j\,r^2\delta_{ij} = r'^2r^2 = r'^2\delta_{ij}\,x_ix_j$, so the same term is $(3x'_ix'_j - r'^2\delta_{ij})\,x_ix_j/(2r^5)$. Multiply by $q_n/(4\pi\varepsilon_0)$ and sum over the charges.
:::

The result is the multipole expansion in Cartesian form,
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\left(\frac{q}{r} + \frac{p_i\,x_i}{r^3} + \frac{Q_{ij}\,x_ix_j}{2r^5} + \cdots\right) , $$ {#eq:mpl-expansion}
with three moments of the charges:
$$ q = \sum_n q_n , \qquad p_i = \sum_n q_n\,x'_{n,i} , \qquad Q_{ij} = \sum_n q_n\left(3x'_{n,i}x'_{n,j} - r'^2_n\,\delta_{ij}\right) . $$ {#eq:mpl-moments}
The first is the total charge, or monopole moment. The second is the dipole moment $\mathbf{p}$ of E1 (@eq:efl-dipole-moment), now for any number of charges. The third is the **electric quadrupole moment**, or quadrupole moment for short, a symmetric tensor. For a smooth density $\rho(\mathbf{r}')$ each sum becomes an integral, as $\mathbf{p} = \int\rho\,\mathbf{r}'\,\mathrm{d}V'$.

Two things about $Q_{ij}$ are worth seeing at once. It is symmetric, $Q_{ij} = Q_{ji}$, so it has six numbers. It also has no trace: $Q_{ii} = \sum_n q_n(3r'^2_n - 3r'^2_n) = 0$, so only five of the six are free. The trace could be dropped because $1/r$ obeys Laplace's equation away from the origin, $\partial_i\partial_i(1/r) = 0$. A part of the second moment proportional to $\delta_{ij}$, such as $\sum q_n r'^2_n\,\delta_{ij}$, meets $\partial_i\partial_j(1/r)$ and gives nothing outside. A spherical shell of charge has such a moment and no field beyond its monopole. Five is the count of the spherical harmonics of degree 2 (@ex:lgd-degree-two), and @sec:mpl-spherical shows that this is no accident.

For charges on the $z$ axis the tensor is diagonal, with $Q_{zz} = \sum q_n(3z_n^2 - z_n^2) = 2\sum q_nz_n^2$ and $Q_{xx} = Q_{yy} = -Q_{zz}/2$. Then $Q_{ij}x_ix_j = Q_{zz}(z^2 - \tfrac{1}{2}x^2 - \tfrac{1}{2}y^2) = Q_{zz}\,r^2P_2(\cos\theta)$, and the third term of @eq:mpl-expansion is $Q_{zz}P_2(\cos\theta)/(8\pi\varepsilon_0r^3)$. This is the term $\ell = 2$ of @eq:lgd-axial-moments, with the axial moment of F4 equal to $Q_{zz}/2$. Chemists use the same half: the moment $\Theta$ in their tables is $\tfrac{1}{2}\sum q_n(3z_n^2 - r'^2_n)$, which is $Q_{zz}/2$. We keep $Q_{ij}$ as defined above and convert when we quote a measured $\Theta$.

## Which term leads

Each term of @eq:mpl-expansion is smaller than the one before by about $R/r$. Far away the first moment that is not zero wins, and the field falls one power faster than its potential: as $1/r^2$ for a charge, $1/r^3$ for a dipole and $1/r^4$ for a quadrupole. A neutral molecule with a dipole, such as water, has the field of a dipole. A molecule with no dipole by symmetry, such as carbon dioxide, has the field of a quadrupole. A magnet has no monopole at all, so its far field is that of a dipole, and two opposite magnets of the opening leave a quadrupole.

@fig:mpl-terms shows the terms for three charges on a line, $q$ at $z = d$, $q$ at $z = 0$ and $-2q$ at $z = -d$. The total charge is zero. The dipole moment is $p_z = qd + 0 + 2qd = 3qd$, and $Q_{zz} = 2(qd^2 - 2qd^2) = -2qd^2$. Far away the dipole leads, and the quadrupole is a correction of relative size $\lvert Q_{zz}\rvert/(2pr) = d/(3r)$.

::: figure fig:mpl-terms {fig=e4-02-terms width=1}
Charges $q$, $q$ and $-2q$ at $z = d$, $0$ and $-d$, with $q = \qty{1}{nC}$ and $d = \qty{1}{cm}$. (a) The equipotentials in a plane through the axis, out to $r = 5d$. Positive values are ink, negative values dashed. (b) The potential on the circle $r = 5d$ round the middle charge, against $\theta$: exact (accent), the dipole term (dashed), and the dipole and quadrupole terms together (ink).
:::

## Moving the origin

The moments depend on where we put the origin. Move it to the point $\mathbf{a}$, so that each charge sits at $\mathbf{r}'_n - \mathbf{a}$ in the new frame. Put this into @eq:mpl-moments:
$$ q' = q , \qquad \mathbf{p}' = \mathbf{p} - q\,\mathbf{a} , $$ {#eq:mpl-shift-p}
$$ Q'_{ij} = Q_{ij} - 3\,(p_ia_j + a_ip_j) + 2\,(\mathbf{p}\cdot\mathbf{a})\,\delta_{ij} + q\left(3a_ia_j - a^2\delta_{ij}\right) . $$ {#eq:mpl-shift-q}
Read the two lines from the top. The charge never changes. The dipole moment changes by $-q\mathbf{a}$, so it does not change if the total charge is zero. The quadrupole changes through $\mathbf{p}$ and $q$, so it does not change if both are zero. The same pattern holds at every order.

::: theorem thm:mpl-first-moment (The first moment does not depend on the origin) {lean="none: the shift of the moments of finite sums of point charges is not in physics3-lean yet; it is asked for"}
Let all the moments of a set of charges below order $\ell$ be zero for one origin. Then they are zero for every origin, and the moment of order $\ell$ is the same for every origin.
:::

A moment of order $\ell$ about the new origin is a sum of the old moments of order $\ell$ and lower, each times powers of $\mathbf{a}$. With all the lower ones zero, only the old moment of order $\ell$ is left. So the leading term of the far field is a property of the charges, and the terms after it partly describe where we chose to stand.

For a charged body, the dipole moment depends on the origin, and @eq:mpl-shift-p shows that it is zero about one point, the centre of charge $\mathbf{a} = \mathbf{p}/q$. A proton has no dipole about its own centre, and the dipole moment $q\mathbf{a}$ of a proton at $\mathbf{a}$ says only where it is (@fig:mpl-origin). That is why a dipole moment is quoted for neutral molecules, and why the dipole moment of an ion is quoted about its centre of mass, with the origin named.

::: figure fig:mpl-origin {fig=e4-02-origin width=1}
The same charges seen from two origins. (a) A neutral molecule, $+\delta$ and $-\delta$ at the distance $b$: the vector $\mathbf{p}$ from each origin is the same. (b) A charge $q$ by itself: about an origin at the distance $a$ its dipole moment is $q\mathbf{a}$, and it is zero about the charge. (c) The line of three charges of @fig:mpl-terms: about the middle charge it has $Q_{zz} = -2qd^2$, and about the point $z = -d/6$ (accent) its quadrupole is zero.
:::

For a neutral body with a dipole, the quadrupole depends on the origin. For charges on the $z$ axis, @eq:mpl-shift-q with $\mathbf{a} = a\hat{\mathbf{z}}$ gives $Q'_{zz} = Q_{zz} - 6pa + 2pa = Q_{zz} - 4pa$. The axial quadrupole is zero about the point $a = Q_{zz}/4p$. This point is the centre of the dipole, and about it the dipole term by itself is about as good as the dipole and the quadrupole together about any other origin. F4 met the same idea for the Earth, whose best dipole sits a few hundred kilometres from the centre of the Earth (@sec:lgd-earth).

::: example ex:mpl-line (The centre of a dipole)
Take the line of @fig:mpl-terms with $q = \qty{1}{nC}$ and $d = \qty{1}{cm}$. Find the centre of its dipole. Take three points \qty{5}{cm} from the middle charge: above it on the axis, below it, and to the side. Compare the potential there with the dipole term about the middle charge and about the centre.

*Estimate.* The charges $+q$ are above and $-2q$ below, so the dipole points up, $p = 3qd = \qty{3e-11}{C.m}$. The quadrupole term is smaller than the dipole term by about $d/3r = 0.07$, and the next term by about $(d/r)^2 = 0.04$.

*Solution.* With $Q_{zz} = -2qd^2$, the centre sits at $a = Q_{zz}/4p = -2qd^2/12qd = -d/6$, a sixth of the way from the middle charge toward $-2q$. Check it: about $z = -d/6$ the charges sit at $7d/6$, $d/6$ and $-5d/6$, and $q\,(49 + 1)/36 - 2q \cdot 25/36 = 0$. The exact potentials, the sums of three point potentials, are \qty{104.85}{V} above, \qty{-119.83}{V} below and \qty{3.49}{V} to the side. About the middle charge the dipole term gives \qty{107.85}{V}, \qty{-107.85}{V} and $0$: off by $+2.9$ %, $-10$ % and all of it. Adding the quadrupole term brings the three to $-4.0$ %, $-4.0$ % and $+3.0$ %. About the centre the dipole term by itself gives \qty{101.00}{V}, \qty{-115.42}{V} and \qty{3.59}{V}, off by $-3.7$ %, $-3.7$ % and $+2.8$ %.

*Check.* About the centre the quadrupole is zero, so adding it changes nothing, and the error left is the term $\ell = 3$, of size about $(d/r)^2 = 4$ %, as estimated. About the middle charge the quadrupole term only made up for the poor choice of origin.
:::

The example has a lesson for any measurement. A field measured far away fixes the leading moment. The next moment measured from the same data says as much about the origin as about the charges, until we choose the origin that makes it as small as it can be.

::: check chk:mpl-expansion
1. Charges $q$ at $(a, 0, 0)$ and $-q$ at $(0, a, 0)$. Find $\mathbf{p}$ and $Q_{xy}$. Does $Q_{xy}$ change when you move the origin?
2. A uniformly charged spherical shell of radius $b$ carries the charge $Q$. What are its dipole and quadrupole moments about its centre? What does this say about its field outside?
3. Why can a dipole moment be quoted for a water molecule without naming an origin, but not for an ion of $\mathrm{OH}^-$?
:::
