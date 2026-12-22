---
title: Cylindrical and spherical coordinates
---

Few of the things that roll, spin or orbit are boxes. A can and a pipe are round in one direction, and a ball and a planet are round in every direction. Two systems of coordinates fit them. Cylindrical coordinates add a height to the polar ones, for a can, a pipe or a wire. Spherical coordinates use a distance and two angles, for a ball, a shell or a planet. This section finds the volume element of each from its three sides, and with it the volume and the moment of inertia of a ball. Then it runs the race of the opening.

## Cylindrical coordinates

Keep the height $z$, and replace $x$ and $y$ by polar coordinates in each horizontal plane:
$$ x = s\cos\varphi , \qquad y = s\sin\varphi , \qquad z = z . $$ {#eq:mul-cylindrical}
The coordinate $s$ is the distance from the $z$ axis. This book writes $s$ and not $r$ for it, because in spherical coordinates $r$ will be the distance from the origin. The two are different for any point off the $xy$ plane. The element is the polar element of @eq:mul-polar-element with a height $\mathrm{d}z$ added (@fig:mul-cylindrical-element): its sides are $\mathrm{d}s$, $s\,\mathrm{d}\varphi$ and $\mathrm{d}z$, and
$$ \mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z . $$ {#eq:mul-cylindrical-element}

::: figure fig:mul-cylindrical-element {fig=f3-04-cylindrical-element width=0.85}
The cylindrical element at the distance $s$ from the $z$ axis, the angle $\varphi$ and the height $z$ (accent), with its three sides $\mathrm{d}s$, $s\,\mathrm{d}\varphi$ and $\mathrm{d}z$. It is the polar element of @fig:mul-polar-element raised to the height $\mathrm{d}z$.
:::

A uniform solid cylinder of radius $R$ and height $h$ has the volume $\int_0^h \int_0^{2\pi} \int_0^R s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \pi R^2 h$. Its moment of inertia about its axis is $\tfrac12 MR^2$, the same as for a disc. A cylinder is a stack of discs, and the height does not change the distance of any piece from the axis. A thick pipe with the inner radius $R_1$ and the outer radius $R_2$ needs only new limits for $s$:
$$ I = \int_0^h \int_0^{2\pi} \int_{R_1}^{R_2} s^2 \rho\, s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \frac{\pi\rho h}{2}\left(R_2^4 - R_1^4\right) = \frac12 M\left(R_1^2 + R_2^2\right) , $$ {#eq:mul-pipe}
with $M = \pi\rho h (R_2^2 - R_1^2)$. A pipe of \qty{2.0}{kg} with the radii \qty{45}{mm} and \qty{50}{mm} has $I = \qty{4.53e-3}{kg m^2}$, 90 percent of the value $MR_2^2$ of a thin ring of the outer radius. Test the formula on two cases that you know: for $R_1 = 0$ it gives the cylinder, and for $R_1 \to R_2$ the thin ring.

## Spherical coordinates

Two angles, the latitude and the longitude, tell a ship where it is on the Earth. Add the distance from the centre, and you can name any point of space. Physics uses the distance $r$ from the origin, the angle $\theta$ from the $+z$ axis, and the angle $\varphi$ of the shadow of the point on the $xy$ plane, measured from the $x$ axis:
$$ x = r\sin\theta\cos\varphi , \qquad y = r\sin\theta\sin\varphi , \qquad z = r\cos\theta , $$ {#eq:mul-spherical}
with $r \ge 0$, $0 \le \theta \le \pi$ and $0 \le \varphi < 2\pi$. On the Earth, with $z$ along the axis to the North Pole, $\varphi$ is the longitude and $\theta$ is the angle from the North Pole, $90^\circ$ minus the latitude. The distance of the point from the $z$ axis is $s = r\sin\theta$.

The element has three sides at right angles (@fig:mul-spherical-element). Along the radius the side is $\mathrm{d}r$. When $\theta$ grows by $\mathrm{d}\theta$, the point moves along a meridian, a circle of radius $r$ through the poles, so the side is $r\,\mathrm{d}\theta$. When $\varphi$ grows by $\mathrm{d}\varphi$, the point moves along a circle of latitude. The radius of that circle is not $r$ but the distance from the axis, $r\sin\theta$, so the side is $r\sin\theta\,\mathrm{d}\varphi$. The product of the three sides is
$$ \mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$ {#eq:mul-spherical-element}
Look at a globe to see the factor $\sin\theta$. Its meridians are spread out at the equator and meet at the poles: a step of one degree in longitude is \qty{111}{km} at the equator and zero at a pole. So the elements near the poles are thin. The factor $r^2$ makes the elements large far from the centre, as the factor $r$ did in a plane. On the surface of a sphere of radius $R$ the area element is one face of the small box, $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, and its sum is $R^2 \cdot 2 \cdot 2\pi = 4\pi R^2$, the area of the sphere.

::: figure fig:mul-spherical-element {fig=f3-04-spherical-element width=0.9}
The spherical element at $(r, \theta, \varphi)$ (accent), with its sides $\mathrm{d}r$ along the radius, $r\,\mathrm{d}\theta$ along the meridian and $r\sin\theta\,\mathrm{d}\varphi$ along the circle of latitude. The circle of latitude has the radius $r\sin\theta$ (dashed), its distance from the $z$ axis. Near the pole the same $\mathrm{d}\theta$ and $\mathrm{d}\varphi$ give a thinner element.
:::

::: example ex:mul-ball-volume (The volume of a ball and the density of the Earth)
Find the volume of a ball of radius $R$ in spherical coordinates. Then take the Earth as a ball of the mean radius $R = \const{R_E_mean}$ with the mass $M = \qty{5.972e24}{kg}$, and find its mean density.

*Estimate.* A ball fits in a cube of side $2R$, with the volume $8R^3$, and fills about half of it. For the Earth, $8R^3/2$ is about $\qty{1.0e21}{m^3}$.

*Volume.* The limits are constants, so the three integrals separate:
$$ V = \int_0^{2\pi} \int_0^\pi \int_0^R r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = \frac{R^3}{3} \cdot 2 \cdot 2\pi = \frac{4\pi R^3}{3} . $$
The integral of $\sin\theta$ from 0 to $\pi$ is 2.

*The Earth.* $V = 4\pi R^3/3 = \qty{1.083e21}{m^3}$, and the mean density is $\bar\rho = M/V = \qty{5513}{kg/m^3}$.

*Check.* The volume is $4.19\,R^3$, near the estimate $4R^3$. Pick up a stone, and its density is about half of that mean: granite and basalt, the rocks of the surface, have \qty{2700}{kg/m^3} to \qty{3000}{kg/m^3}. So the inside of the Earth must be much denser than its surface. @sec:mul-earth finds out how much.
:::

## A ball as shells

Peel an orange with a thick skin, and less is left than you would guess. The outer shells of a ball hold most of it. When the density depends only on $r$, we can add whole shells. The integrals over the two angles give $\int_0^{2\pi}\int_0^\pi \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = 4\pi$ at once, and a sum of thin shells is left (@fig:mul-ball-shells). A shell of radius $r$ and thickness $\mathrm{d}r$ has the area $4\pi r^2$, so
$$ \mathrm{d}V = 4\pi r^2\,\mathrm{d}r . $$ {#eq:mul-shell-element}
This is the three-dimensional form of the rings of @eq:mul-ring-element. In a uniform ball the shells get heavier as $r^2$, and half the mass lies outside $0.79\,R$, the radius where $r^3 = R^3/2$. The outer fifth of the radius holds half of the ball.

::: figure fig:mul-ball-shells {fig=f3-04-ball-shells width=1}
(a) A ball cut open to show its shells; one shell of radius $r$ and thickness $\mathrm{d}r$ (accent) has the volume $4\pi r^2\,\mathrm{d}r$. (b) The mass of a uniform ball inside the radius $r$, as a fraction of the whole, against $r/R$: the curve $(r/R)^3$. Half of the mass is outside $0.79\,R$ (dashed).
:::

::: example ex:mul-ball-inertia (The moment of inertia of a ball)
A billiard ball is a uniform ball with the mass $M = \qty{0.170}{kg}$ and the radius $R = \qty{0.028575}{m}$. Find its moment of inertia about an axis through its centre.

*Estimate.* Seen along its axis, a ball looks like a disc with more mass near the middle, because the ball is thickest there. The answer is less than the $\tfrac12 MR^2$ of a disc, and the value $MR^2 = \qty{1.39e-4}{kg m^2}$ is an upper limit.

*Set-up.* Take the axis along $z$. A piece at $(r, \theta, \varphi)$ is at the distance $r\sin\theta$ from it, so by @eq:mul-solid-inertia and @eq:mul-spherical-element
$$ I = \int_0^{2\pi} \int_0^\pi \int_0^R (r\sin\theta)^2 \rho\, r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = \rho\,\frac{R^5}{5} \int_0^\pi \sin^3\theta\,\mathrm{d}\theta \cdot 2\pi . $$
*The angle.* Write $\sin^3\theta = \sin\theta\,(1 - \cos^2\theta)$ and substitute $u = \cos\theta$: the integral becomes $\int_{-1}^{1} (1 - u^2)\,\mathrm{d}u = \tfrac43$. So $I = \tfrac{8\pi}{15}\rho R^5$. The mass of the ball is $\tfrac{4\pi}{3}\rho R^3$, so this is $\tfrac25 MR^2$.

*The billiard ball.* $I = \tfrac25 MR^2 = \qty{5.55e-5}{kg m^2}$.

*Check.* A second route gives the factor without the angle. For any piece, $x^2 + y^2 + z^2 = r^2$, so the three moments of inertia about the $x$, $y$ and $z$ axes add up to twice $\int r^2\,\mathrm{d}m$. For a uniform ball that integral is $\rho\,4\pi R^5/5 = \tfrac35 MR^2$. The three moments are equal by symmetry, so each is a third of $\tfrac65 MR^2$, which is $\tfrac25 MR^2$. The same route for a thin shell, where every piece has $r = R$, gives $\tfrac13 \cdot 2MR^2 = \tfrac23 MR^2$.
:::

The race needs both results: a uniform ball has $I = \tfrac25 MR^2$ and a thin spherical shell has $I = \tfrac23 MR^2$. The Earth needs the second one, in @sec:mul-earth. A thin uniform shell of radius $r$ and mass $\mathrm{d}m$ adds $\tfrac23 r^2\,\mathrm{d}m$ to the moment of inertia about any axis through its centre.

## The moment of inertia factor

For each body of this chapter the moment of inertia is a number times $MR^2$. That number,
$$ \beta = \frac{I}{MR^2} , $$ {#eq:mul-inertia-factor}
depends only on how the mass is spread, and not on the size or the mass of the body. @fig:mul-inertia-bars compares the four bodies of the race. The ring has all its mass at the distance $R$, so $\beta = 1$, the largest value for a body inside the radius $R$. The shell has all its mass at the distance $R$ from the centre, but not from the axis, so $\beta = \tfrac23$. The disc has $\tfrac12$ and the ball $\tfrac25$. The more mass near the axis, the smaller the factor. A ball whose mass is packed towards its centre has a factor below $\tfrac25$, and the Earth is such a ball (@sec:mul-earth).

::: figure fig:mul-inertia-bars {fig=f3-04-inertia-bars width=0.85}
The moment of inertia factor $\beta = I/(MR^2)$ of four bodies about an axis through the centre: a ring 1, a thin spherical shell $\tfrac23$, a disc $\tfrac12$ and a uniform ball $\tfrac25$ (grey bars). Each bar carries a sketch of its body, with the axis dashed.
:::

## The race

A body of mass $M$, radius $R$ and moment of inertia $I = \beta MR^2$ rolls without slipping down a slope at the angle $\alpha$. Two forces act along the slope: the component of the weight, $Mg\sin\alpha$, down the slope, and friction at the point of contact, $F$, up the slope. Friction makes the body turn: without it, the body would slide. Newton's second law for the centre of mass, and the law of rotation about the centre, are
$$ M a_\mathrm{cm} = Mg\sin\alpha - F , \qquad F R = I\dot\omega . $$
Rolling without slipping means that the point of contact is at rest, so the centre moves by $R$ times the angle turned, and $a_\mathrm{cm} = R\dot\omega$. Then $F = I a_\mathrm{cm}/R^2 = \beta M a_\mathrm{cm}$, and
$$ a_\mathrm{cm} = \frac{g\sin\alpha}{1 + \beta} . $$ {#eq:mul-rolling}
The mass and the radius cancel. Only the factor $\beta$ is left, so only the way the mass is spread decides the race. A body that slides without friction has $a_\mathrm{cm} = g\sin\alpha$. The acceleration of a rolling body is smaller by the factor $1 + \beta$, because part of the work of gravity goes into turning. That part is $\beta/(1 + \beta)$ of the kinetic energy: half for the ring, a third for the disc, $\tfrac27$ for the ball.

::: example ex:mul-rolling-race (The race of four bodies)
A ring, a disc, a thin spherical shell and a uniform ball start together from rest on a slope at the angle $\alpha = \qty{10}{\degree}$ and roll without slipping for $d = \qty{2.00}{m}$ (@fig:mul-rolling-race). Find when each arrives.

*Estimate.* A body that slides without friction would take $\sqrt{2d/(g\sin\alpha)}$, about \qty{1.5}{s}. Each rolling body is slower.

*Accelerations.* By @eq:mul-rolling, with $g = \const{g}$ and $g\sin\alpha = \qty{1.703}{m/s^2}$, the accelerations are $g\sin\alpha/2 = \qty{0.852}{m/s^2}$ for the ring, $g\sin\alpha/(3/2) = \qty{1.136}{m/s^2}$ for the disc, $g\sin\alpha/(5/3) = \qty{1.022}{m/s^2}$ for the shell and $g\sin\alpha/(7/5) = \qty{1.217}{m/s^2}$ for the ball.

*Times.* From rest the distance rolled is $\tfrac12 a_\mathrm{cm} t^2$, so the time to roll $d$ is $\sqrt{2d(1 + \beta)/(g\sin\alpha)}$:
$$ t_\mathrm{ring} = \sqrt{\frac{2d \cdot 2}{g\sin\alpha}} = \qty{2.17}{s} , \qquad t_\mathrm{disc} = \sqrt{\frac{2d \cdot 3/2}{g\sin\alpha}} = \qty{1.88}{s} , $$
$$ t_\mathrm{shell} = \sqrt{\frac{2d \cdot 5/3}{g\sin\alpha}} = \qty{1.98}{s} , \qquad t_\mathrm{ball} = \sqrt{\frac{2d \cdot 7/5}{g\sin\alpha}} = \qty{1.81}{s} . $$

*Check.* The order is the order of $\beta$: the ball first, then the disc, the shell and the ring. When the disc arrives, the ring has rolled $\tfrac12 (g\sin\alpha/2)\,t_\mathrm{disc}^2 = \qty{1.50}{m}$, three quarters of the way, as in @fig:mul-opening. The ratio of the times of the ring and the disc is $\sqrt{2/(3/2)} = 1.155$, the same on any slope.
:::

::: figure fig:mul-rolling-race {fig=f3-04-rolling-race width=1 interactive=rolling-race}
(a) The positions of the four bodies on the slope of @ex:mul-rolling-race at $t = \qty{1.88}{s}$, when the disc arrives. (b) The distance rolled against the time for the ball, the disc, the shell and the ring, four parabolas $d = \tfrac12 a_\mathrm{cm} t^2$. They reach \qty{2.00}{m} at the arrival times \qty{1.81}{s}, \qty{1.88}{s}, \qty{1.98}{s} and \qty{2.17}{s} (accent marks). On the site the reader picks two bodies and a slope, and they roll side by side.
:::

## The answers to the prediction

Now go back to @fig:mul-predict. The four bodies arrive in the order ball, disc, shell, ring, at \qty{1.81}{s}, \qty{1.88}{s}, \qty{1.98}{s} and \qty{2.17}{s} on the slope of @ex:mul-rolling-race. The ball beats the disc, because more of its mass is near the axis: all the parts of the ball near the two ends of the axis are close to it. The shell beats the ring for the same reason. A ring of twice the mass arrives at the same time as before: by @eq:mul-rolling the mass cancels, as it does for a falling stone. A disc of twice the radius arrives at the same time too. Many people guess that the heavier body wins, or the smaller one. Neither rule holds, for a falling body or for a rolling one. Only $\beta$ matters.

The calculation hides three assumptions. The first is that the bodies roll without slipping. That needs the friction $F = \beta Mg\sin\alpha/(1 + \beta)$, and the floor can give at most the coefficient of friction times $Mg\cos\alpha$. On a steep slope the ring, which needs the most friction, slips first. The second is that the bodies are rigid. A can of thin soup is not. The soup hardly turns, so the can moves almost like a sliding block with a light ring round it, and it beats an empty can. The third is that nothing else takes energy. On a real slope, rolling resistance and air take a few percent, and you can see it in a phone video of the race.

::: check chk:mul-cylindrical-spherical
1. Find the moment of inertia of a uniform solid cylinder of radius $R$ and height $h$ about its axis with @eq:mul-cylindrical-element. Why does $h$ not appear in the factor?
2. A hollow ball has the inner radius $R_1 = R/2$ and the outer radius $R$. Find its factor $\beta$. Where is it between $\tfrac25$ and $\tfrac23$?
3. A disc and a ball race down a slope of $5^\circ$ that is \qty{1.0}{m} long. By how much time does the ball win?
:::
