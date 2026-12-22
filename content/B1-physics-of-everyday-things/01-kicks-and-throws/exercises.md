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

## Paths with drag and spin

::: exercise exr:kck-rk4-simpson (RK4 and Simpson's rule) {level=2 kind=derivation}
Suppose that the slope depends only on the time, $\mathrm{d}v/\mathrm{d}t = f(t)$. RK4 then takes $a_1$ at $t_n$, $a_2$ and $a_3$ at $t_n + h/2$, and $a_4$ at $t_n + h$. (a) Show that $a_2 = a_3$, and that @eq:kck-rk4 becomes Simpson's rule, $v_{n+1} = v_n + (h/6)\,[f(t_n) + 4 f(t_n + h/2) + f(t_n + h)]$. (b) Simpson's rule gives the area under the parabola through the three points of @fig:kck-exr-simpson. Take $t_n = 0$ and show that it is exact for $f = 1$, $t$, $t^2$ and $t^3$. (c) Find the error of one step for $f = t^4$. (d) Over a fixed time $T$ there are $T/h$ steps. How does the total error grow with $h$? Compare with the slope of the RK4 line in @fig:kck-step-error.
:::

::: figure fig:kck-exr-simpson {fig=b1-01-exr-simpson width=0.7}
A slope $f(t)$ over one step (solid), its values at the start, the middle and the end (dots), and the parabola through the three dots (dashed).
:::

## Five sports

::: exercise exr:kck-wall-height (Over the wall and under the bar, with no air) {level=2 kind=computation}
Take a free kick with no air, and treat the ball as a point that starts on the ground at the speed $v_0$ and the angle $\theta$. The wall is $\qty{2.0}{m}$ high at $\qty{9.15}{m}$, and the crossbar is $\qty{2.44}{m}$ high at $\qty{25}{m}$ [@ifab2026]. (a) Write the height $z(x)$ of the path with $T = \tan\theta$ and $u = g/(2 v_x^2)$, where $v_x = v_0 \cos\theta$. (b) Write the two conditions, over the wall and under the bar, as inequalities in $T$ and $u$. Show that both hold only if $v_x$ is less than about $\qty{25.3}{m/s}$. (c) Find $\theta$ and $v_0$ for the kick with the largest $v_x$, and its time of flight to the goal line. (d) @fig:kck-exr-wall shows a kick at $\qty{30}{m/s}$ and $\qty{16}{°}$. Find its heights at the wall and at the goal line. What does the drag of @sec:kck-sports change?
:::

::: figure fig:kck-exr-wall {fig=b1-01-exr-wall width=0.9}
The free kick of @exr:kck-wall-height, seen from the side, with the wall and the crossbar. The path is the kick at $\qty{30}{m/s}$ and $\qty{16}{°}$, with no air.
:::

::: exercise exr:kck-net-clear (A level shot over the net) {level=2 kind=computation}
A tennis player hits the ball level, with no spin, from $\qty{1.0}{m}$ above the baseline. Leave out the air and treat the ball as a point. The net is $\qty{0.914}{m}$ high at $\qty{11.89}{m}$, and the court is $\qty{23.77}{m}$ long [@itf2024court]. (a) Find the smallest speed at which the ball clears the net, and the point where the ball then lands. (b) Find the largest speed at which the ball lands in the court, and its height at the net. (c) @fig:kck-exr-net shows a level shot at $\qty{40}{m/s}$. Can any level shot from $\qty{1.0}{m}$ clear the net and land in? What must the player do?
:::

::: figure fig:kck-exr-net {fig=b1-01-exr-net width=0.9}
The level shot of @exr:kck-net-clear at $\qty{40}{m/s}$ from $\qty{1.0}{m}$ above the baseline, with no air, drawn up to the net.
:::

::: exercise exr:kck-reverse-swing (Which way does it swing?) {level=1 kind=context}
@fig:kck-exr-reverse draws the flow round a cricket ball at a high speed, with the seam tilted toward the upper side as in @fig:kck-cricket. (a) On which side does the flow leave the ball first? Toward which side is the wake turned? (b) Toward which side is the ball pushed? Is this conventional swing or reverse swing? (c) Take $C_\mathrm{S} = -0.1$, inside the range of @sec:kck-sports, and find the swing of a ball that bounces $\qty{17}{m}$ from the release. Compare with the swing for $C_\mathrm{S} = 0.3$ over the same length.
:::

::: figure fig:kck-exr-reverse {fig=b1-01-exr-reverse width=0.65}
A drawing of the flow round the cricket ball of @exr:kck-reverse-swing, seen from above, with the air coming from the left. The dots mark the points where the flow leaves the ball.
:::

::: exercise exr:kck-swing-drag (Swing with drag) {level=3 kind=derivation}
A cricket ball moves on a level path, seen from above, with $x$ along its first direction and $y$ to the side. Per unit mass, the drag is $-(v/L_\mathrm{D})\,\vec v$ and the swing force has the size $v^2/R$, at right angles to $\vec v$ and toward $+y$, with a constant $R = 2m/(\rho C_\mathrm{S} A)$. (a) Write $\mathrm{d}v_x/\mathrm{d}t$ and $\mathrm{d}v_y/\mathrm{d}t$. (b) Let $p = \mathrm{d}y/\mathrm{d}x = v_y/v_x$. Show that $\mathrm{d}p/\mathrm{d}x = (1 + p^2)^{3/2}/R$, with no $L_\mathrm{D}$ in it. (c) What path is this, and what does it give for small $p$? Compare with @eq:kck-swing. (d) The drag still matters for a real ball. Why? Use the values of $C_\mathrm{S}$ in @sec:kck-sports.
:::

## The lab

::: exercise exr:kck-lab-sidespin (Sidespin on the lab ball) {level=2 kind=data}
Use the mean lift coefficient of your record in @lab:kck-spinning-ball, or $C_\mathrm{L} = 0.252 \pm 0.005$ of the sample record (simulated readings). Throw the same ball level, at the same spin parameter, with the spin axis vertical, as in @fig:kck-exr-sidespin. Leave out the change of the speed, so that $C_\mathrm{L}$ stays constant. (a) Find the radius of the curve. (b) Find the sideways shift $y$ after $\qty{3}{m}$ by @eq:kck-shift, and its uncertainty from the uncertainty of $C_\mathrm{L}$. (c) Check the parabola against the circle. (d) Find the drag length of the ball with $C_\mathrm{D} = 0.5$, and the speed after $\qty{3}{m}$ as a fraction of the starting speed. At a fixed spin, does the loss of speed make the shift larger or smaller? Take $C_\mathrm{L}$ to grow with $S$, as in @sec:kck-magnus.
:::

::: figure fig:kck-exr-sidespin {fig=b1-01-exr-sidespin width=0.9}
The lab ball of @exr:kck-lab-sidespin, thrown with sidespin and seen from above, with $C_\mathrm{L} = 0.252$ from the sample record (simulated readings). The dashed line is the line of the throw. The arrow marks the shift $y$ after $\qty{3}{m}$.
:::
