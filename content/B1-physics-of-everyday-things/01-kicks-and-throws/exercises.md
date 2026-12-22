---
title: Problems
---

Give each answer with the number of significant figures of the data. Take the air to have $\rho = \qty{1.2}{kg/m^3}$ and $\eta = \qty{1.8e-5}{Pa.s}$ unless the problem gives other values, and use quadratic drag.

## Flight without air

::: exercise exr:kck-womens-shot (The women's shot) {level=1 kind=computation}
A women's shot has the mass $\qty{4.0}{kg}$ and a diameter of about $\qty{0.10}{m}$. It leaves the hand at $\qty{13}{m/s}$. Take $C_\mathrm{D} = 0.5$. (a) Find its terminal speed and the ratio $(v/v_t)^2$. (b) Use @est:kck-air-small to estimate the fraction of the range at $\qty{45}{°}$ that the air takes away. (c) Is the model without air good enough for this throw?
:::

::: exercise exr:kck-volleyball (A volleyball serve) {level=1 kind=computation}
A volleyball has a mass of about $\qty{0.27}{kg}$ and a diameter of about $\qty{0.21}{m}$. Take $C_\mathrm{D} = 0.5$. (a) Find its drag length and its terminal speed. (b) A flat serve leaves the hand at $\qty{20}{m/s}$. Treat the path as level, and find the speed of the ball after the $\qty{18}{m}$ of the court. (c) Find $(v/v_t)^2$ at the serve. Does the 10 percent test allow the model without air?
:::

## Drag on a ball

::: exercise exr:kck-linear-decay (Linear drag on a level path) {level=2 kind=derivation}
For a small, slow ball the drag is linear, $F_\mathrm{D} = bv$, with a constant $b$ (M1, @mod:drag). (a) Follow @der:kck-drag-length with this law on a level path, and show that $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) Find $v(x)$ and the distance at which the ball stops. (c) Compare with quadratic drag: does a ball under quadratic drag ever stop on a level path, by @eq:kck-speed-decay? What does this say about the limits of each model?
:::

::: exercise exr:kck-crisis-speeds (Which balls reach the crisis?) {level=2 kind=computation}
Take the critical Reynolds number of a smooth sphere as $\qty{3.5e5}{}$. (a) Find the speed at which a smooth ball reaches it, for the diameters $\qty{40}{mm}$ (a ping-pong ball), $\qty{0.12}{m}$ (a shot) and $\qty{0.40}{m}$ (a beach ball). (b) Which of these balls can cross the crisis in its game, at the speeds of @sec:kck-flight-without-air? (c) A beach ball thrown hard at $\qty{16}{m/s}$ slows as it flies. Describe what happens to its drag coefficient during the flight.
:::

::: exercise exr:kck-altitude (A free kick at altitude) {level=2 kind=computation}
In Mexico City, about $\qty{2240}{m}$ above the sea, the density of the air is about $\qty{0.98}{kg/m^3}$. Take the football of @ex:kck-curve-radius, with the same $C_\mathrm{D} = C_\mathrm{L} = 0.25$. (a) Find the drag length and the radius of the curve there. (b) Find the sideways shift over $\qty{25}{m}$, and compare it with the value at sea level. (c) A player aims a free kick as at sea level. By how much does the ball miss its target to the side?
:::

## The Magnus force

::: exercise exr:kck-spin-direction (Backspin and sidespin together) {level=1 kind=computation}
A ball moves along $x$ at $\vec v = (20, 0, 0)\ \mathrm{m/s}$, with $z$ up and $y$ to the left. It spins at $\vec\omega = (0, -30, 40)\ \mathrm{rad/s}$. (a) Find $\hat\omega$ and $\hat\omega \times \hat v$. (b) Which part of the spin is backspin and which part turns the ball to the side? (c) Into which directions does the Magnus force push the ball, and what fraction of it goes up?
:::

::: exercise exr:kck-topspin (Topspin over a table) {level=2 kind=computation}
A ping-pong ball crosses the table, $\qty{2.74}{m}$ long, at a speed near $\qty{10}{m/s}$, with topspin. Take $C_\mathrm{L} = 0.3$ and leave out the drag. (a) Find the radius of the curve that the Magnus force gives with no other force. (b) Find the drop that the Magnus force gives over the table, from @eq:kck-shift. (c) Find the drop that gravity gives in the time of the crossing, if the ball starts level. (d) Why does a player who hits hard use topspin?
:::

::: exercise exr:kck-bend-aim (How much spin for a bend of 3 m?) {level=3 kind=computation}
A player wants a free kick from $\qty{20}{m}$ to bend $\qty{3}{m}$ to the side by the goal line. (a) Find the radius of the curve that this needs, and the lift coefficient for a football of $\qty{0.43}{kg}$ and $\qty{0.22}{m}$. (b) Check the parabola against the circle at this distance. (c) Use the wind-tunnel values of @sec:kck-magnus to estimate the spin parameter, and the spin in turns a second at $\qty{25}{m/s}$.
:::

::: exercise exr:kck-tightening (A curve that tightens) {level=3 kind=derivation}
At a fixed spin $\omega$, a smaller speed gives a larger spin parameter. Suppose that $C_\mathrm{L} = kS$ with a constant $k$. (a) Show that the curvature $1/R$ of the path is proportional to $1/v$. (b) With $v = v_0 e^{-x/L_\mathrm{D}}$ from @eq:kck-speed-decay, write $1/R$ as a function of $x$. (c) For a small turn, the sideways shift obeys $\mathrm{d}^2 y/\mathrm{d}x^2 = 1/R(x)$, with $y = 0$ and $\mathrm{d}y/\mathrm{d}x = 0$ at $x = 0$. Solve for $y(x)$. (d) Take $R = L_\mathrm{D} = \qty{75.4}{m}$ at the start. Compare $y$ at $\qty{25}{m}$ with the value $\qty{4.14}{m}$ of @ex:kck-curve-radius.
:::
