---
title: Vectors in space
---

Look at one of the wires that hold a tall mast upright. It runs down and out to the side, so a drawing on a sheet of paper cannot show where it goes. You need its steps along three directions: east, north and up. Take three axes at right angles to each other, $x$, $y$ and $z$, in a right-handed set as in @sec:vec-cross-product. With the unit vectors $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$, a vector in space is
$$ \mathbf{a} = a_x\hat{\mathbf{x}} + a_y\hat{\mathbf{y}} + a_z\hat{\mathbf{z}} , \qquad a = \sqrt{a_x^2 + a_y^2 + a_z^2} . $$ {#eq:vec-space}
The length comes from Pythagoras' theorem twice: first in the $xy$ plane, $\sqrt{a_x^2 + a_y^2}$, and then with $a_z$ at a right angle to that plane (@fig:vec-axes-3d). The rules of the earlier sections hold in space without change. Vectors add component by component, and @eq:vec-dot-components and @eq:vec-cross-components were written for three components from the start.

::: figure fig:vec-axes-3d {fig=f3-01-axes-3d width=0.8}
A vector $\mathbf{a}$ in space and its three components along the right-handed axes $x$, $y$ and $z$. The dashed lines go from the tip of $\mathbf{a}$ to the $xy$ plane and from there to the axes. The angles $\alpha$, $\beta$ and $\gamma$ between $\mathbf{a}$ and the three axes are its direction angles.
:::

## Direction cosines

In the plane one angle gives a direction. In space it takes two, as the latitude and the longitude of a place on the Earth. Another way, which treats the three axes alike, uses the angles $\alpha$, $\beta$ and $\gamma$ between the vector and the three axes. By @eq:vec-projection, the component along $x$ is $a_x = \mathbf{a} \cdot \hat{\mathbf{x}} = a\cos\alpha$, and so on. The cosines of the three angles are the direction cosines of $\mathbf{a}$:
$$ \cos\alpha = \frac{a_x}{a} , \qquad \cos\beta = \frac{a_y}{a} , \qquad \cos\gamma = \frac{a_z}{a} , \qquad \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 . $$ {#eq:vec-direction-cosines}
The last equation is @eq:vec-space divided by $a^2$. It shows that the three angles are not free: two of them fix the third, up to its sign. The three direction cosines are the components of the unit vector $\hat{\mathbf{a}} = \mathbf{a}/a$.

For example, one wire of the mast pulls with the force $\mathbf{F} = (3,\ 4,\ -12)\ \mathrm{kN}$ on the top of the mast, with $z$ up. The size is $\sqrt{9 + 16 + 144}\ \mathrm{kN} = \qty{13}{kN}$. The direction cosines are $3/13$, $4/13$ and $-12/13$, so the wire makes the angles $76.7^\circ$, $72.1^\circ$ and $157.4^\circ$ with the three axes. The wire pulls down at $157.4^\circ - 90^\circ = 67.4^\circ$ below the horizontal, and the vertical part of its pull, \qty{12}{kN}, presses the mast into the ground.

## The triple product

Three vectors $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$ from one point are three edges of a box with sloping sides (@fig:vec-triple-box). The cross product $\mathbf{a} \times \mathbf{b}$ is at a right angle to the base of the box and has the area of the base as its length. Its dot product with $\mathbf{c}$ is that area times the height of $\mathbf{c}$ above the base. So the triple product
$$ \mathbf{c} \cdot (\mathbf{a} \times \mathbf{b}) = \pm V $$ {#eq:vec-triple}
is, up to its sign, the volume $V$ of the box. The sign is $+$ when $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$, in this order, make a right-handed set. When the three vectors lie in one plane, the box is flat and the triple product is zero. This is a test for three vectors in one plane. A cyclic change of the order, $\mathbf{a} \to \mathbf{b} \to \mathbf{c} \to \mathbf{a}$, keeps the value, because it describes the same box with another face as the base. The proofs are in math3:A1, Chapter 1.

::: figure fig:vec-triple-box {fig=f3-01-triple-box width=0.8}
The box with the edges $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$. The vector $\mathbf{a} \times \mathbf{b}$ stands at a right angle to the base and has the area of the base as its length. The height of the box is the component of $\mathbf{c}$ along $\mathbf{a} \times \mathbf{b}$.
:::

The volume of a box has a use in physics: it counts the fluid that crosses a surface. Water flows with the uniform velocity $\mathbf{v}$ through a flat frame with the edges $\mathbf{a}$ and $\mathbf{b}$. In a time $\Delta t$, the water that crosses the frame fills a box with the edges $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{v}\,\Delta t$. The volume that crosses per second is $\mathbf{v} \cdot (\mathbf{a} \times \mathbf{b})$.

::: example ex:vec-net (The water through a tilted net)
A river flows at $\mathbf{v} = (0.80,\ 0,\ 0)\ \mathrm{m/s}$. A fishing net on a frame has the edges $\mathbf{a} = (0,\ 2.0,\ 0)\ \mathrm{m}$, across the river, and $\mathbf{b} = (0.60,\ 0,\ 1.2)\ \mathrm{m}$, which leans downstream. How much water crosses the net each second?

*Estimate.* The net is $\qty{1.2}{m}$ high and \qty{2.0}{m} wide, as the water sees it. The flow through an area of \qty{2.4}{m^2} at \qty{0.80}{m/s} is about \qty{2}{m^3/s}.

*Cross product.* By @eq:vec-cross-components,
$$ \mathbf{a} \times \mathbf{b} = \bigl((2.0)(1.2) - 0,\ 0 - 0,\ 0 - (2.0)(0.60)\bigr)\ \mathrm{m^2} = (2.4,\ 0,\ -1.2)\ \mathrm{m^2} . $$
Its length, $\sqrt{2.4^2 + 1.2^2}\ \mathrm{m^2} = \qty{2.68}{m^2}$, is the area of the net.

*Volume per second.* $\mathbf{v} \cdot (\mathbf{a} \times \mathbf{b}) = (0.80)(2.4)\ \mathrm{m^3/s} = \qty{1.92}{m^3/s}$.

*Check.* The flow does not use the whole area of the net, \qty{2.68}{m^2}, but only its part at a right angle to the flow, \qty{2.4}{m^2}. A net that leans further downstream lets less water through for the same area. The unit is $(\mathrm{m/s})(\mathrm{m^2}) = \mathrm{m^3/s}$. Chapter 7 calls this volume per second the flux of the velocity field through the net.
:::

## The rotation of the Earth

A body that turns about an axis has an angular velocity $\boldsymbol{\omega}$, a vector along the axis. Its length $\omega$ is the angle turned per second. The right-hand rule gives its direction: curl the fingers with the turn, and the thumb points along $\boldsymbol{\omega}$. A point of the body at the position $\mathbf{r}$ from a point on the axis moves with the velocity
$$ \mathbf{v} = \boldsymbol{\omega} \times \mathbf{r} . $$ {#eq:vec-omega-cross-r}
Check the size. The angle between $\boldsymbol{\omega}$ and $\mathbf{r}$ is $\theta$, so $v = \omega r\sin\theta$, and $r\sin\theta$ is the distance of the point from the axis: the radius of its circle. The direction is at a right angle to the axis and to $\mathbf{r}$, along the circle. Small turns add as vectors, so angular velocities do too, and $\boldsymbol{\omega}$ is a vector quantity in the sense of @sec:vec-adding.

The Earth turns once in a sidereal day, \qty{86164}{s}, from west to east. Its angular velocity points from the South Pole to the North Pole, and its size is
$$ \omega = \frac{2\pi}{\qty{86164}{s}} = \qty{7.292e-5}{rad/s} . $$ {#eq:vec-earth-omega}
The sidereal day is the time of one turn against the stars. It is about 4 minutes shorter than the solar day of \qty{86400}{s}, because the Earth also moves round the Sun in that time.

::: example ex:vec-earth-speed (The speed of a point on the Earth)
Find the speed of a point on the ground at the latitude $\lambda$, from @eq:vec-omega-cross-r. Take the Earth as a ball with the radius $R = \qty{6.371e6}{m}$. Then find the speed at $45^\circ$, at the equator, and at your own latitude.

*Vectors.* Put the centre of the Earth at the origin and $z$ along the axis to the North Pole. Choose $x$ so that the point lies in the $xz$ plane: $\boldsymbol{\omega} = (0,\ 0,\ \omega)$ and $\mathbf{r} = (R\cos\lambda,\ 0,\ R\sin\lambda)$ (@fig:vec-earth-omega).

*Cross product.* By @eq:vec-cross-components,
$$ \mathbf{v} = \boldsymbol{\omega} \times \mathbf{r} = (0 - 0,\ \omega R\cos\lambda - 0,\ 0 - 0) = (0,\ \omega R\cos\lambda,\ 0) . $$
The velocity points along $+y$, to the east, with the speed $v = \omega R\cos\lambda$.

*Numbers.* $\omega R = (\qty{7.292e-5}{rad/s})(\qty{6.371e6}{m}) = \qty{464.6}{m/s}$ at the equator. At $45^\circ$, $v = (\qty{464.6}{m/s})(0.7071) = \qty{328.5}{m/s}$. At Hanoi, $\lambda = 21.0^\circ$ and the speed is \qty{433.7}{m/s}.

*Check.* The speed is largest at the equator and zero at the poles, which lie on the axis. A point at the equator goes round a circle of $2\pi R = \qty{40030}{km}$ in \qty{86164}{s}, which is \qty{464.6}{m/s}. The unit is $(\mathrm{rad/s})(\mathrm{m}) = \mathrm{m/s}$, because a radian is a pure number.
:::

::: figure fig:vec-earth-omega {fig=f3-01-earth-omega width=0.8}
The Earth with its angular velocity $\boldsymbol{\omega}$ along the axis. A point at the latitude $45^\circ$ has the position $\mathbf{r}$ from the centre. Its velocity $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$ points to the east, along the circle of latitude, which has the radius $R\cos 45^\circ$.
:::

## The orbit of the Earth

The cross product also gives a quantity that the Earth keeps as it goes round the Sun. Take the position $\mathbf{r}$ of the Earth from the Sun and its velocity $\mathbf{v}$. In a short time $\mathrm{d}t$, the line from the Sun to the Earth sweeps a thin triangle with the sides $\mathbf{r}$ and $\mathbf{v}\,\mathrm{d}t$. Its area is half the length of $\mathbf{r} \times \mathbf{v}\,\mathrm{d}t$, by @sec:vec-cross-product. So the vector
$$ \mathbf{h} = \mathbf{r} \times \mathbf{v} $$ {#eq:vec-specific-angular-momentum}
has twice the rate at which the line sweeps area as its length, and the normal of the plane of the orbit as its direction. Times the mass, it is the angular momentum $\mathbf{L} = m\mathbf{h}$. The force of the Sun on the Earth points along $-\mathbf{r}$, so its torque $\mathbf{r} \times \mathbf{F}$ about the Sun is zero, and $\mathbf{h}$ cannot change. Kepler found this as his second law: the line from the Sun to a planet sweeps equal areas in equal times. The physics is in M1, Chapter 12; here the data test the method.

::: example ex:vec-earth-orbit (The angular momentum of the Earth from a year of positions)
The data set `horizons-earth` gives the position and the velocity of the Earth for each day of 2025, from JPL Horizons [@horizons2026; @park2021]. The positions are from the Sun, in the ecliptic, the plane of the orbit, with $z$ to the north of it. Strictly, the data follow the centre of mass of the Earth and the Moon: the Earth itself wobbles about that point once a month. Compute $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ for each day, and test whether it is constant.

*One day.* On 2025 January 1 the data give $\mathbf{r} = (-26728815,\ 144654329,\ -8016)\ \mathrm{km}$ and $\mathbf{v} = (-29.777930,\ -5.524040,\ 0.000475)\ \mathrm{km/s}$. The $z$ component of $\mathbf{h}$ is
$$ h_z = x v_y - y v_x = \bigl[(-26728815)(-5.524040) - (144654329)(-29.777930)\bigr]\ \mathrm{km^2/s} = \qty{4.45516e9}{km^2/s} . $$
The $x$ and $y$ components are less than $10^{-4}$ of $h_z$, so $\mathbf{h}$ points along $z$, at a right angle to the ecliptic.

*The year.* The 366 values of $h$ lie between \qty{4.45508e9}{km^2/s} and \qty{4.45516e9}{km^2/s}. They differ by less than 2 parts in $10^5$, while the distance $r$ changes by 3.4 percent and the speed $v$ by 3.4 percent the other way (@fig:vec-earth-orbit). The mean value is $h = \qty{4.4551e15}{m^2/s}$.

*Angular momentum.* The mass of the Earth and the Moon together is $m = \qty{6.0456e24}{kg}$, so $L = mh = \qty{2.693e40}{kg.m^2/s}$.

*Check.* At the nearest point, on January 3, $r = \qty{1.471009e8}{km}$ and $v = \qty{30.2864}{km/s}$, at a right angle to each other: $rv = \qty{4.45516e9}{km^2/s}$. At the farthest point, on July 5, $r = \qty{1.520893e8}{km}$ and $v = \qty{29.2930}{km/s}$: $rv = \qty{4.45515e9}{km^2/s}$. The product $rv$ is the same at both points, as a constant $\mathbf{h}$ demands. The unit of $h$ is $(\mathrm{m})(\mathrm{m/s}) = \mathrm{m^2/s}$.
:::

::: figure fig:vec-earth-orbit {fig=f3-01-earth-orbit width=1}
The orbit of the Earth in 2025 from `horizons-earth`. (a) The orbit in the ecliptic, with $\mathbf{r}$ and $\mathbf{v}$ on four days. The vector $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ points out of the page on each day. (b) The distance $r$, the speed $v$ and the length $h$ through the year, each divided by its mean. $r$ and $v$ change by 3.4 percent, and $h$ stays on the line at 1.
:::

::: check chk:vec-three-dimensions
1. Find the direction cosines of $\mathbf{a} = (2,\ -1,\ 2)$, and check that their squares add to 1.
2. Are the vectors $(1,\ 2,\ 3)$, $(4,\ 5,\ 6)$ and $(7,\ 8,\ 9)$ in one plane? Use the triple product.
3. Find the speed of a point on the ground at the latitude $60^\circ$ N, and the direction of its velocity.
:::
