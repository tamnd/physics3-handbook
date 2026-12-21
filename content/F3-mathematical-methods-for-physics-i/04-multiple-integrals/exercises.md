---
title: Exercises
---

## Plates and polar coordinates

::: exercise exr:mul-predict-check {level=1 kind=computation}
Go back to the four bodies of @fig:mul-predict, on the slope of @ex:mul-rolling-race. (a) Energy gives $Mgd\sin\alpha = \tfrac12 (1 + \beta) M v_\mathrm{cm}^2$ at the end of the slope. Find the speed of each body there. (b) Find the speed and the time of a block that slides down with no friction. (c) A steel pipe has the inner diameter \qty{45}{mm} and the outer diameter \qty{50}{mm}. Find its factor with @eq:mul-pipe and its time. Compare with your predictions.
:::

::: exercise exr:mul-phone-plate {level=1 kind=derivation}
(a) Show with @eq:mul-plate-inertia that a uniform plate with the sides $a$ and $b$ has $I = M(a^2 + b^2)/12$ about the axis at a right angle to it through its centre. (b) Show that the moments about the two axes in the plate through the centre, parallel to the sides, add up to this $I$. (c) A phone is close to a plate of $M = \qty{0.19}{kg}$, $a = \qty{147}{mm}$ and $b = \qty{71.5}{mm}$. Find its three moments of inertia. About which axis is it easiest to turn?
:::

::: exercise exr:mul-swap-order {level=2 kind=derivation}
The region between the curves $v = u^2$ and $v = u$, for $0 \le u \le 1$, is a lens of pure numbers (@fig:mul-exr-lens). (a) Find its area as an iterated integral in both orders, with the limits of each. (b) Find its centroid. (c) The integral $\int_0^1\int_u^1 e^{v^2}\,\mathrm{d}v\,\mathrm{d}u$ cannot be done in this order, because $e^{v^2}$ has no antiderivative made of school functions. Change the order, and compute it.
:::

::: figure fig:mul-exr-lens {fig=f3-04-exr-lens width=0.6}
The lens between $v = u^2$ and $v = u$ for $0 \le u \le 1$ (shaded). A vertical strip runs from $u^2$ to $u$, a horizontal strip (dashed) from $v$ to $\sqrt{v}$. The centroid is at $(0.5, 0.4)$ (accent dot).
:::

::: exercise exr:mul-sector {level=2 kind=derivation}
A uniform plate has the shape of a sector of a disc of radius $R$, between the angles $-\alpha$ and $\alpha$ about the $x$ axis (@fig:mul-exr-sector). (a) Show in polar coordinates that its centre of mass is on the $x$ axis at $x_\mathrm{cm} = 2R\sin\alpha/(3\alpha)$. (b) Check it against @ex:mul-half-disc, and find its values as $\alpha \to 0$ and at $\alpha = \pi$. (c) How far from the tip is the centre of mass of an eighth of a pizza of radius \qty{15}{cm}?
:::

::: figure fig:mul-exr-sector {fig=f3-04-exr-sector width=0.7}
(a) A sector of a disc of radius $R$ with the half-angle $\alpha$, and its centre of mass on the axis of symmetry (accent dot). (b) The distance $x_\mathrm{cm}/R = 2\sin\alpha/(3\alpha)$ against $\alpha$ from 0 to $\pi$: it starts at $\tfrac23$, passes $4/(3\pi) = 0.424$ at $\pi/2$ (the half disc, dot) and reaches 0 at $\pi$ (the whole disc).
:::

::: exercise exr:mul-high-jump {level=1 kind=estimation}
A high jumper crosses the bar with the body bent in an arch over it. Model the body as a uniform rod of length $\ell = \qty{1.8}{m}$ bent into an arc of a circle whose middle clears the bar (@fig:mul-exr-high-jump). (a) Show that a wire bent into an arc of radius $R$ between the angles $-\alpha$ and $\alpha$ has its centre of mass at $R\sin\alpha/\alpha$ from the centre of the circle. (b) How far below the bar is the centre of mass for a half circle? (c) For an arc of $120^\circ$? Why does the arch help the jumper?
:::

::: figure fig:mul-exr-high-jump {fig=f3-04-exr-high-jump width=0.8}
A body of length \qty{1.8}{m} bent over a bar into a half circle of radius \qty{0.573}{m} (solid) and into an arc of $120^\circ$ of radius \qty{0.859}{m} (dashed). Their centres of mass (accent dots) are \qty{0.208}{m} and \qty{0.149}{m} below the top of the arc.
:::

::: exercise exr:mul-parallel-axis {level=2 kind=derivation}
(a) A plate has the moment of inertia $I_\mathrm{cm}$ about an axis through its centre of mass. Move the axis by the distance $d$ in @eq:mul-plate-inertia, and show that $I = I_\mathrm{cm} + Md^2$. (b) Find the moment of inertia of a uniform disc about a parallel axis through its rim. (c) A door of mass \qty{25}{kg} and width $\ell = \qty{0.90}{m}$ turns on its hinges. Find its moment of inertia, and compare it with the value about a vertical axis through its middle.
:::

::: exercise exr:mul-hatch {level=2 kind=context}
A round hatch of radius $a = \qty{0.30}{m}$ closes a hole in the vertical wall of a water tank. Its centre is at the depth $H = \qty{2.0}{m}$, and the water has $\rho = \qty{1000}{kg/m^3}$. The water adds the pressure $\rho g z$ at the depth $z$. (a) Show that the force of the water is $F = \rho g H \pi a^2$, as if the whole hatch were at its centre, and compute it. (b) Show that the force acts at the depth $H + a^2/(4H)$, the centre of pressure. (c) The hatch has its hinge at the top and its lock at the bottom. Which force must the lock hold?
:::

## Solids and spherical coordinates

::: exercise exr:mul-atmosphere {level=1 kind=estimation}
The density of the air falls with the height $z$ as $\rho = \rho_0 e^{-z/H}$, with $\rho_0 = \qty{1.2}{kg/m^3}$ and $H = \qty{8.4}{km}$. (a) Find the mass of the atmosphere with @eq:mul-shell-element, taking $R + z \approx R$ with $R = \const{R_E_mean}$. (b) The air presses on the ground with \const{atm}, which is its weight per area. Find the mass from that, and compare. (c) How large is the correction from $R + z$?
:::

::: exercise exr:mul-hemisphere {level=2 kind=derivation}
(a) Show with @eq:mul-spherical-element that the area of a sphere between two planes at the heights $z$ and $z + \Delta z$ is $2\pi R\,\Delta z$, the same at any height. (b) Use it to find the centre of mass of a thin uniform hemispherical shell, and compare with the solid half ball of @chk:mul-triple. (c) Which fraction of the surface of the Earth lies between the tropics, at $23.44^\circ$, north of $30^\circ$ N, and north of the Arctic circle, at $66.56^\circ$ N? Treat the Earth as a sphere.
:::

::: exercise exr:mul-gauss-3d {level=2 kind=derivation}
(a) Find $\iiint e^{-(x^2 + y^2 + z^2)/a^2}\,\mathrm{d}V$ over all space as a product of three integrals, with @eq:mul-gauss-value. (b) Compute the same integral in spherical shells, and find $\int_0^\infty r^2 e^{-r^2/a^2}\,\mathrm{d}r$ from the two results. (c) Which fraction of the integral comes from inside the ball $r < a$?
:::

::: exercise exr:mul-wheel {level=2 kind=context}
A bicycle wheel has a rim of \qty{0.45}{kg} at the radius \qty{0.30}{m} and a tyre of \qty{0.35}{kg} at \qty{0.33}{m}. It has 32 spokes of \qty{6.0}{g} each, which run from \qty{0.02}{m} to \qty{0.30}{m}, and a hub of \qty{0.30}{kg}, a cylinder of radius \qty{0.025}{m}. It rolls on the ground with the radius \qty{0.34}{m}. (a) Find its mass, its moment of inertia and its factor. (b) Rolling adds $\tfrac12 (I/R^2) v_\mathrm{cm}^2$ to the kinetic energy, as if each wheel carried the extra mass $I/R^2$. Compare that mass for both wheels with a rider and a bicycle of \qty{80}{kg}. (c) How much more does a gram saved at the tyre count than a gram saved at the frame?
:::

::: exercise exr:mul-rolling-friction {level=2 kind=context}
A body rolls without slipping only if the friction it needs, $F = \beta Mg\sin\alpha/(1 + \beta)$ from @sec:mul-cylindrical-spherical, is at most $\mu Mg\cos\alpha$, where $\mu$ is the coefficient of static friction. (a) Show that the steepest slope on which it rolls has $\tan\alpha = \mu(1 + \beta)/\beta$. (b) Find that slope for the ring, the shell, the disc and the ball with $\mu = 0.30$. (c) Why does the ring slip first?
:::

::: exercise exr:mul-two-cylinders {level=3 kind=derivation}
Two solid cylinders of radius $R$ have axes that cross at a right angle. Find the volume of their common part, and compare it with the cube of side $2R$ round it and with the ball of radius $R$ inside it.
:::

## Changes of coordinates and the Earth

::: exercise exr:mul-hyperbola-map {level=2 kind=derivation}
The region of the first quarter between the hyperbolas $xy = \ell^2$ and $xy = 4\ell^2$ and between the lines $y = x$ and $y = 4x$ has curved sides (@fig:mul-exr-hyperbolas). (a) The map $u = xy/\ell^2$, $v = y/x$ turns it into a rectangle. Which one? (b) Find $\partial(u, v)/\partial(x, y)$, and from it $\lvert J \rvert$ of @eq:mul-jacobian as a function of $u$ and $v$. (c) Find the area of the region.
:::

::: figure fig:mul-exr-hyperbolas {fig=f3-04-exr-hyperbolas width=0.8}
(a) The region between the hyperbolas $xy = \ell^2$ and $xy = 4\ell^2$ and the lines $y = x$ and $y = 4x$ (shaded), in units of $\ell$, with a few curves of constant $u$ and $v$. (b) Its image, the rectangle $1 \le u \le 4$, $1 \le v \le 4$. The area of the region is $\tfrac32\ln 4\,\ell^2 = 2.079\,\ell^2$.
:::

::: exercise exr:mul-ellipsoid {level=1 kind=computation}
(a) Stretch the unit ball by the factors $a$, $b$ and $c$ along the three axes, as in @eq:mul-stretch, and show that the ellipsoid with the semi-axes $a$, $b$ and $c$ has the volume $4\pi abc/3$. (b) The ellipsoid WGS 84 of the Earth has $a = b = \qty{6378137}{m}$ and the polar semi-axis $c = a(1 - f)$, with the flattening $f = 1/298.257223563$ [@nima2000]. Find its volume and the radius of the ball with the same volume, and compare with the mean radius $(2a + c)/3$.
:::

::: exercise exr:mul-earth-spin {level=1 kind=context}
Take $M = \const{GM_E}/\const{G}$, $\beta = 0.3307$, $R = \const{R_E_mean}$ and $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010] for the Earth. (a) Find its angular momentum $L = I\omega$ and its kinetic energy of turning $K = \tfrac12 I\omega^2$. (b) How large would $K$ be for a uniform Earth? (c) Compare $K$ with the kinetic energy of the Earth on its orbit, with the speed $\sqrt{\const{GM_sun}/\const{au}}$. (d) The tides slow the turning down. How much energy does the Earth lose when its day of $T = \qty{86164}{s}$ grows by \qty{1}{ms}?
:::

::: exercise exr:mul-shell-potential {level=3 kind=derivation}
A thin uniform spherical shell of mass $M$ and radius $R$ attracts a point at the distance $r$ from its centre. Cut the shell into rings about the line from the centre to the point; $\ell$ is the distance from the point to a ring (@fig:mul-exr-shell-potential). Show that the potential energy per mass, $\Phi = -G\int \mathrm{d}m/\ell$, is $-GM/r$ outside the shell and $-GM/R$ inside it. Then find the field inside a uniform ball, and the time a stone takes to fall through a tunnel along a diameter of a uniform Earth and back.
:::

::: figure fig:mul-exr-shell-potential {fig=f3-04-exr-shell-potential width=0.85}
(a) A shell of radius $R$ cut into rings about the axis through the point P; a ring at the angle $\theta$ is at the distance $\ell$ from P. (b) The potential energy per mass in units of $GM/R$ against $r/R$ from 0 to 4: $-1$ inside the shell and $-R/r$ outside (accent), with a kink at $r = R$.
:::

## Data and computation

::: exercise exr:mul-lab-cm {level=2 kind=data}
Use the simulated readings of @lab:mul-cardboard, or your own. (a) From the holes and the marks, find the point where the lines 1 and 2 cross. (b) Find the mean of the three crossing points and its standard uncertainty. (c) Suppose the card is thicker on the right, with the mass per area $\sigma = \sigma_0 (1 + 0.05\,x/\ell)$ and $\ell = \qty{24.0}{cm}$. By how much does the centre of mass move? Could the hanging see it? Could the count? (d) Why is a hole near the centre of mass a poor choice?
:::

::: exercise exr:mul-prem-shells {level=2 kind=data}
The file `prem-profile.csv` of the data set `prem` gives the density of PREM every \qty{10}{km}, with two rows at each boundary. (a) Find the mass, the moment of inertia and the factor of the Earth by the trapezoid rule, and compare with @ex:mul-earth-mass. (b) Find the radius of the ball that holds half the mass, and compare with a uniform Earth. (c) Repeat (a) with the rows every \qty{100}{km} and the row at the surface, first without the extra rows at the boundaries and then with them. Explain the difference.
:::

::: exercise exr:mul-go-disc {level=2 kind=computation}
The factor of a uniform disc, $\tfrac12$, is the mean of $(r/R)^2$ over the disc. Write a program that finds it in three ways, for a disc of radius 1. (a) Lay a grid of $n$ by $n$ squares over the square $-1 \le x, y \le 1$, and average $r^2$ over the centres that lie in the disc, for $n = 10$, 100 and 1000. (b) Throw $N$ random points into the same square and average $r^2$ over those that fall in the disc, for $N$ from 100 to $10^7$. How does the error fall with $N$? Compare with the grid at the same number of points (@fig:mul-exr-grid-mc). (c) Add $n$ thin rings of equal width, each at its middle radius. Show that the result is $\tfrac12 - 1/(4n^2)$.
:::

::: figure fig:mul-exr-grid-mc {fig=f3-04-exr-grid-mc width=0.8}
The error of the factor of a disc against the number of points, from $10^2$ to $10^7$, on logarithmic axes. The grid (dots, solid) falls from $8.0 \times 10^{-3}$ at 100 points to $3.7 \times 10^{-5}$ at $10^6$ and $1.9 \times 10^{-6}$ at $10^7$. The fall is uneven: a grid a little finer or coarser can miss by several times more, because the squares at the edge go in or out in jumps. The random points (open circles, the root mean square of 20 runs) fall along the dashed line $0.326/\sqrt{N}$ (accent), from $3.4 \times 10^{-2}$ to $9.7 \times 10^{-5}$.
:::

::: exercise exr:mul-card-pendulum {level=2 kind=context}
The card of @lab:mul-cardboard swings on the pin through hole C. A body that swings on a pin at the distance $d$ from its centre of mass has the period $T = 2\pi\sqrt{I/(Mgd)}$ for small swings, with $I$ about the pin. (a) Find $I_\mathrm{cm}/M$ of the card about its centre of mass, with the notch as a negative mass and the rule of @exr:mul-parallel-axis. (b) Find the period about hole C. (c) Find the period of the uncut rectangle about the same point. (d) At which $d$ is the period shortest?
:::
