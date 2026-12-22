---
title: Exercises
---

## Work along a path

::: exercise exr:lsi-predict-check {level=1 kind=computation}
Take the two fields of @fig:lsi-predict and the unit circle $\mathbf{r}(t) = \cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, $t$ from 0 to $2\pi$. (a) Compute $\mathbf{F} \cdot \mathbf{r}'(t)$ for the swirl and for the source, and the line integral round the circle for each. (b) Do the integrals again clockwise, with $t$ from 0 to $-2\pi$. (c) Compare with your predictions, and answer the student.
:::

::: exercise exr:lsi-parabola-work {level=1 kind=computation}
Let $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}}$. (a) Find the line integral of $\mathbf{F}$ from $(0, 0)$ to $(1, 1)$ along the parabola $y = x^2$. (b) Find it along the straight line $y = x$. (c) What do the two answers tell you about $\mathbf{F}$? Check with @eq:lsi-curl-test.
:::

::: exercise exr:lsi-helix {level=2 kind=computation}
A spiral ramp in a car park winds 4 times round a vertical axis at the radius \qty{3.0}{m} and rises \qty{16}{m} (@fig:lsi-exr-helix). A person of \qty{60}{kg} walks from the bottom to the top. (a) Write the ramp as $\mathbf{r}(t)$ and find the work of gravity by @eq:lsi-parametric. Compare with @eq:lsi-gravity-work. (b) Find the length of the ramp. (c) A trolley is pushed up the ramp against a rolling force of \qty{15}{N} along the path. Find the work of the rolling force.
:::

::: figure fig:lsi-exr-helix {fig=f3-07-exr-helix width=0.6}
The spiral ramp of @exr:lsi-helix: 4 turns at the radius $r$, rising \qty{16}{m}. The parts at the back are dashed.
:::

## Fields with a potential

::: exercise exr:lsi-paths {level=1 kind=computation}
The paths of @fig:lsi-exr-paths go from O $= (0, 0)$ to P $= (2, 1)$: $C_1$ straight, and $C_2$ along the $x$ axis to $(2, 0)$ and then up. The loop $C_3$ goes round the rectangle O, $(2, 0)$, P, $(0, 1)$, counterclockwise. (a) For $\mathbf{F} = y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, find the line integral on $C_1$, $C_2$ and $C_3$, and find a potential. (b) Do the same for $\mathbf{G} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$. (c) Which field has path independence?
:::

::: figure fig:lsi-exr-paths {fig=f3-07-exr-paths width=0.7}
The paths of @exr:lsi-paths, with the arrows of the field $\mathbf{G} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$.
:::

::: exercise exr:lsi-find-potential {level=2 kind=computation}
Let $\mathbf{F} = (2x + y)\,\hat{\mathbf{x}} + (x + 3y^2)\,\hat{\mathbf{y}}$. (a) Test it with @eq:lsi-curl-test. (b) Find its potential $\varphi$ with $\varphi(0, 0) = 0$, along two legs as in @ex:lsi-find-potential. (c) Find the line integral from $(0, 0)$ to $(1, 2)$ on any path.
:::

::: exercise exr:lsi-gradient-test {level=1 kind=computation}
Which of these fields are gradients? Find a potential for each one that is. (a) $y^2\,\hat{\mathbf{x}} + 2xy\,\hat{\mathbf{y}}$. (b) $x^2\,\hat{\mathbf{x}} + y^2\,\hat{\mathbf{y}}$. (c) $y\,\hat{\mathbf{x}} + 2x\,\hat{\mathbf{y}}$. (d) $\cos y\,\hat{\mathbf{x}} - x\sin y\,\hat{\mathbf{y}}$.
:::

::: exercise exr:lsi-spring-2d {level=1 kind=computation}
A ball on a table is held by springs with the potential energy of @eq:grd-spring-2d, $k = \qty{50}{N/m}$. It moves from $(\qty{0.10}{m}, 0)$ to $(0, \qty{0.20}{m})$ along some curved path. Find the work of the springs, and say why you do not need the path.
:::

::: exercise exr:lsi-satellite {level=2 kind=computation}
A satellite of \qty{500}{kg} is lifted from the surface of the Earth, at $r = R_\mathrm{E}$, to $r = 2R_\mathrm{E}$, on a path that winds round the Earth. Use @eq:grd-gravity-potential with $GM_\mathrm{E} = \const{GM_E}$ and $R_\mathrm{E} = \const{R_E}$. (a) Find the work of gravity. (b) Compare with $mgR_\mathrm{E}$, the work if the weight stayed as at the ground, and explain the difference.
:::

::: exercise exr:lsi-closed-zero {level=2 kind=derivation}
Let $\mathbf{F} = -\nabla U$ with $U$ a function that has continuous partial derivatives. (a) Show that the work of $\mathbf{F}$ along any path from A to B is $U(\mathrm{A}) - U(\mathrm{B})$, from the chain rule. (b) Show that the work round any closed path is zero. (c) Use (b) to show that friction is not a force of the form $-\nabla U$.
:::

## Circulation

::: exercise exr:lsi-shear {level=2 kind=computation}
Near the bank of a river the water flows along the bank with the speed $v = ky$, with $y$ the distance from the bank and $k = \qty{0.20}{s^{-1}}$ (@fig:lsi-exr-shear). (a) Find the circulation round a square loop of side \qty{2.0}{m} that stands on the bank, counterclockwise. (b) Which side gives the circulation? (c) A small paddle wheel in this flow: does it turn, and which way? Use the ratio of @sec:lsi-circulation.
:::

::: figure fig:lsi-exr-shear {fig=f3-07-exr-shear width=0.6}
The flow near a river bank of @exr:lsi-shear, faster away from the bank, and a square loop on the bank.
:::

::: exercise exr:lsi-wire-square {level=2 kind=computation}
A long wire carries \qty{5.0}{A} out of the page through the centre of a square loop of half side $d$ (@fig:lsi-exr-wire-square). (a) Find the line integral of $\mathbf{B}$ along one side, by @eq:lsi-parametric with the field of @eq:lsi-wire-b. (b) Find the circulation round the whole square, and compare with @eq:lsi-ampere. (c) Does the answer depend on $d$?
:::

::: figure fig:lsi-exr-wire-square {fig=f3-07-exr-wire-square width=0.6}
A square loop round a long wire with the current out of the page, for @exr:lsi-wire-square. The grey circles are field lines.
:::

::: exercise exr:lsi-wire-any-circle {level=2 kind=derivation}
Let $\mathbf{F}$ be the field of @eq:lsi-wire-field. (a) Show that its circulation round the circle of radius $R$ about the origin is $2\pi$ for each $R > 0$. (b) Show that its circulation round any circle that does not go round the origin is zero, by the polar angle of @ex:lsi-wire-test. (c) Explain why this field passes @eq:lsi-curl-test and still has no potential on the plane without the origin.
:::

## Flux

::: exercise exr:lsi-cube {level=2 kind=computation}
A cube of side $a = \qty{0.10}{m}$ has one corner at the origin and its edges along the axes (@fig:lsi-exr-cube). The electric field is $\mathbf{E} = (E_0 x/a)\,\hat{\mathbf{x}}$ with $E_0 = \qty{200}{N/C}$. (a) Find the flux out of each of the six faces. (b) Find the total flux out of the cube. (c) Find the total flux of a uniform field through the cube, and explain the answer.
:::

::: figure fig:lsi-exr-cube {fig=f3-07-exr-cube width=0.6}
The cube of @exr:lsi-cube in a field along $x$ that grows with $x$.
:::

::: exercise exr:lsi-panel {level=2 kind=computation}
Sunlight brings \qty{1000}{W/m^2} to a surface that faces the sun (a model value for a clear day). The sun is $50^\circ$ above the horizon. A solar panel of \qty{1.6}{m^2} leans at $30^\circ$ to the ground, toward the sun (@fig:lsi-exr-panel). (a) Find the power that reaches the panel as a flux. (b) Find the power if the panel lies flat. (c) Find the best tilt, and the power at that tilt.
:::

::: figure fig:lsi-exr-panel {fig=f3-07-exr-panel width=0.6}
A solar panel seen from the side, tilted toward the sun, with its normal $\hat{\mathbf{n}}$, for @exr:lsi-panel.
:::

::: exercise exr:lsi-pipe {level=2 kind=computation}
Water flows slowly through a round pipe of radius $a = \qty{1.0}{cm}$. The speed is $v = v_0\,(1 - s^2/a^2)$, with $s$ the distance from the axis and $v_0 = \qty{0.40}{m/s}$. (a) Find the volume per second through a cross-section, with the area element of a disc in polar coordinates. (b) Give it in litres per minute. (c) Find the mean speed, and compare it with $v_0$.
:::

::: exercise exr:lsi-windscreen {level=2 kind=estimation}
Rain of \qty{10}{mm/h} falls at \qty{6.0}{m/s}. A car has a windscreen of \qty{1.0}{m^2} that leans back at $60^\circ$ from the vertical. (a) Estimate the water that falls on the windscreen per hour when the car is parked. (b) Estimate it at \qty{25}{m/s}, with @eq:lsi-umbrella. (c) Why do wipers need a faster setting on a motorway?
:::

## Curved and closed surfaces

::: exercise exr:lsi-dome {level=2 kind=computation}
A half sphere of radius $R = \qty{0.20}{m}$ stands on a flat base in a uniform field $\mathbf{E} = E_0\,\hat{\mathbf{z}}$ with $E_0 = \qty{150}{N/C}$ (@fig:lsi-exr-dome). (a) Find the flux out through the dome with @eq:lsi-sphere-area. (b) Find the flux out through the base. (c) Find the total, and explain it with @eq:lsi-gauss.
:::

::: figure fig:lsi-exr-dome {fig=f3-07-exr-dome width=0.6}
The dome of @exr:lsi-dome in cut, in a uniform field that points up, with the outward normals.
:::

::: exercise exr:lsi-cube-face {level=1 kind=computation}
A charge of \qty{2.0}{nC} sits at the centre of a cube. (a) Find the flux through the whole cube and through one face. (b) The charge moves a little away from the centre, still inside. Which of the two answers changes?
:::

::: exercise exr:lsi-line-charge {level=2 kind=computation}
A long straight wire carries the charge $\lambda = \qty{5.0}{nC/m}$. Its field points away from the wire with the size $E = \lambda/(2\pi\varepsilon_0 s)$. (a) Find the flux through the side of a cylinder of radius $s$ and length $L = \qty{0.50}{m}$ about the wire, with @eq:lsi-cylinder-area. (b) Find the flux through its two flat ends. (c) Compare the total with @eq:lsi-gauss, and say why it does not depend on $s$.
:::

::: exercise exr:lsi-sphere-flux {level=3 kind=derivation}
Let $\mathbf{F} = \mathbf{r}/r^3 = \hat{\mathbf{r}}/r^2$. (a) Show that the flux of $\mathbf{F}$ out of any sphere about the origin is $4\pi$. (b) Show that the flux through the patch of @eq:lsi-sphere-area is the solid angle $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ of the patch. (c) Explain with (b) why the flux out of a cube about the origin is also $4\pi$.
:::

## Paths from data

::: exercise exr:lsi-track {level=2 kind=data}
A short simulated track has six fixes, as $(x, y, h)$ in metres: $(0, 0, 12.0)$, $(40, 10, 15.5)$, $(75, 35, 21.0)$, $(100, 70, 26.5)$, $(130, 95, 30.0)$ and $(170, 110, 33.0)$. (a) Find the length on the map and the length along the ground. (b) Find the rise and the work of gravity on a walker of \qty{70}{kg}. (c) Each fix has a simulated error of about \qty{3}{m} on the map. Estimate how much it changes the length, with @eq:lsi-length-bias.
:::

::: exercise exr:lsi-climb {level=1 kind=context}
A running app says that a run went up \qty{410}{m} in total, and the start and the end are at the same place. A second app, on the same run, says \qty{365}{m}. (a) What is the work of gravity on the runner over the whole run? (b) Why can the two apps disagree on the total climb? (c) Which app likely smooths its heights more?
:::

## The hill lab

::: exercise exr:lsi-lab-heights {level=2 kind=data}
Use the readings $p$ of the table in @lab:lsi-two-routes, with $\rho = \qty{1.147}{kg/m^3}$ and $g = \const{g}$. (a) Find the drift from the first and the last reading at A, and take it away from each reading. How far is the middle reading at A from the first one then? (b) Find the height of B above A by the steps and by the path, and the work of gravity on a walker of \qty{60}{kg} for each climb. (c) Each mean has a random error of \qty{0.8}{Pa}. Find the uncertainty of the difference between the two heights of B, and say if the difference is real. (d) Find the total climb on the path, the sum of the rises between the stops, and compare it with the rise from A to B.
:::

::: exercise exr:lsi-lab-noise {level=1 kind=estimation}
In @lab:lsi-two-routes each mean pressure has a random error of \qty{0.8}{Pa}, and $\rho g = \qty{11.25}{Pa/m}$. (a) Find the uncertainty of a height from one reading at B and one at A. (b) The difference of the two heights of B has the uncertainty \qty{0.11}{m} for one pair of climbs. How many pairs of climbs do you need to see a difference of \qty{1}{cm}? (c) A gust of wind at \qty{3.0}{m/s} on the phone can change the reading by up to about $\tfrac12 \rho v^2$. What height is that?
:::

::: exercise exr:lsi-lab-drag {level=2 kind=context}
A runner of \qty{60}{kg} trains on the hill of @lab:lsi-two-routes at a steady \qty{3.0}{m/s} in still air. The drag of the air is $F = \tfrac12 \rho C_d A\,v^2$, against the motion, with $C_d A = \qty{0.24}{m^2}$ and $\rho = \qty{1.147}{kg/m^3}$. (a) Find the drag force. (b) Find the work of the drag and the work of gravity on the runner up the steps, \qty{62}{m}, and up the path, \qty{360}{m}, to the top \qty{24.0}{m} higher. (c) Find the two works for a run up the path and down the path again. (d) Which of the two forces has a potential?
:::
