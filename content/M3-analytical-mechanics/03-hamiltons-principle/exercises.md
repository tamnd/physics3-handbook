---
title: Exercises
---

## The action of a path

::: exercise exr:act-earth-orbit {level=1 kind=computation}
The Earth, of mass \qty{5.97e24}{kg}, moves round the Sun at \qty{29.8}{km/s} on a nearly circular orbit, in one year of \qty{3.156e7}{s}. On a circular orbit the potential energy is $U = -2K$. (a) Find the action of one year of the orbit. (b) Write it in units of $\hbar = \const{hbar}$.
:::

::: exercise exr:act-triangle {level=2 kind=computation}
A ball of \qty{0.15}{kg} is thrown straight up and caught at the same height after $T = \qty{1.0}{s}$. Try the path that rises at a steady speed to the height $h$ at $T/2$, and falls back at the same speed (@fig:act-exr-triangle). (a) Find the action of this path as a function of $h$. (b) Find the $h$ that makes it smallest, and that smallest action. (c) Compare it with the true path of @eq:act-throw with $v_x = 0$.
:::

::: figure fig:act-exr-triangle {fig=m3-03-exr-triangle width=0.6}
A trial path for a ball thrown up and caught after $T$ (ink). It goes up at a steady speed to the height $h$ at $T/2$, and down again. The true parabola with the same top is dashed.
:::

::: exercise exr:act-wrong-sign {level=1 kind=context}
A student writes the action of a ball in uniform gravity as the integral of $K + U$ instead of $K - U$. (a) Which equation of motion does a stationary value of this integral give? (b) How would a ball that obeyed it move after it left the hand?
:::

## Hamilton's principle

::: exercise exr:act-lemma {level=2 kind=derivation}
Let $f(t)$ be continuous on $t_1 \le t \le t_2$, with $\int_{t_1}^{t_2} f\eta\,\mathrm{d}t = 0$ for every smooth $\eta$ that is zero at both ends. (a) Suppose $f(t_0) > 0$ at a time between the ends. Show that $f > 0$ on some span $a < t < b$ around $t_0$. (b) Take $\eta = (t - a)^2(b - t)^2$ on that span and $\eta = 0$ outside it. Show that it is smooth enough, and that it gives a positive integral. (c) What follows for $f$?
:::

::: exercise exr:act-free-end {level=3 kind=derivation}
In Hamilton's principle both ends are fixed. Let the end place at $t_2$ be free instead, so that $\eta(t_2)$ can take any value. (a) Show that a stationary action then needs Lagrange's equation and also $\partial\mathcal{L}/\partial\dot q = 0$ at $t_2$. (b) A ball of \qty{0.15}{kg} leaves the hand upward at $t = 0$, and its height at $T = \qty{0.80}{s}$ is free (@fig:act-exr-free-end). Find the path of stationary action, its starting speed and its height at $T$. (c) Compute the action of the true paths $z = v_0 t - \tfrac12 gt^2$ as a function of $v_0$, and check that it is smallest at the speed of (b).
:::

::: figure fig:act-exr-free-end {fig=m3-03-exr-free-end width=0.6}
Throws that all leave the hand at $t = 0$, with different starting speeds, followed up to $t = T$ (grey). With the end height free, the action is stationary for the throw that reaches its top at $T$ (ink).
:::

## Stationary, not always least

::: exercise exr:act-pendulum-focus {level=1 kind=computation}
A pendulum of length \qty{0.50}{m} makes small swings. (a) After what time does the first kinetic focus of a start at the lowest point come? (b) A true path leaves the lowest point and is back there \qty{1.0}{s} later. Is its action a minimum or a saddle?
:::

::: exercise exr:act-osc-action {level=3 kind=derivation}
An oscillator of mass $m$ and angular frequency $\omega_0$ goes from $x = 0$ at $t = 0$ to $x = X$ at $t = T$. (a) Show that its true path is $x = X\sin\omega_0 t/\sin\omega_0 T$, for $\omega_0 T$ not a multiple of $\pi$. (b) Show that its action is $S = \tfrac12 m\omega_0 X^2\cot\omega_0 T$. (c) For $m = \qty{1.0}{kg}$, $\omega_0 = \pi$ in $\mathrm{rad/s}$, $X = \qty{0.10}{m}$ and $T = \qty{0.50}{s}$, compare $S$ with the action of the straight path $x = Xt/T$. (d) What happens to the true path and to $S$ as $T$ approaches half a period?
:::

::: exercise exr:act-mixed-bend {level=2 kind=computation}
Bend the oscillator path of @ex:act-oscillator with $T = \qty{1.2}{s}$ by $\eta = \varepsilon_1\sin(\pi t/T) + \varepsilon_2\sin(2\pi t/T)$. (a) Show that the cross terms between the two sines vanish in @eq:act-second-variation. (b) Find the ratio $\varepsilon_2/\varepsilon_1$ for which the action does not change to second order. (c) Where are these bends in @fig:act-saddle?
:::

::: exercise exr:act-globe {level=1 kind=context}
Two towns lie on the equator, the second $200^\circ$ of longitude east of the first. (a) How long is the way along the equator to the east, in degrees of arc, and how long is the way to the west? (b) The eastern way is a great circle, so it is straight on the sphere. Why is it not the shortest? (c) Which point on it plays the part of the kinetic focus?
:::

## Why a principle of paths

::: exercise exr:act-buckyball {level=2 kind=computation}
A molecule of carbon 60, of mass \qty{1.2e-24}{kg}, flies \qty{1.0}{m} at \qty{200}{m/s} through a vacuum. (a) Find $\varepsilon_\hbar$ of @eq:act-eps-hbar for its flight. (b) Compare it with the size of the molecule, about \qty{1}{nm}. (c) Would you expect such molecules to show the spread of quantum mechanics? Give a reason.
:::

## Constraints and equivalent Lagrangians

::: exercise exr:act-lift {level=1 kind=computation}
A lift rises with the steady acceleration $A = \qty{1.5}{m/s^2}$. A ball is tossed straight up inside it, and caught at the same height above the floor \qty{0.80}{s} later (@fig:act-exr-lift). (a) Use @eq:act-lift to find how high it rises above the hand. (b) How high would it rise, with the same time of flight, in a lift at rest?
:::

::: figure fig:act-exr-lift {fig=m3-03-exr-lift width=0.5}
A ball tossed up and caught inside a lift that speeds up upward at $A$. Its path above the hand is drawn as the lift sees it (ink), next to the path for the same time in a lift at rest (dashed).
:::

::: exercise exr:act-gauge-throw {level=2 kind=computation}
A ball of \qty{0.15}{kg} is given the Lagrangian $\mathcal{L}' = \tfrac12 m\dot z^2 + mgt\dot z$ in place of $\mathcal{L} = \tfrac12 m\dot z^2 - mgz$. (a) Find $F(z, t)$ with $\mathcal{L}' = \mathcal{L} + \mathrm{d}F/\mathrm{d}t$. (b) Show that $S' = S$ for every path that starts at $z = 0$ at $t = 0$ and ends at $z = 0$. (c) A ball is thrown from the hand at $z = 0$ to a shelf \qty{1.0}{m} higher, in \qty{1.0}{s} (@fig:act-exr-shelf). Find $S' - S$ for every path between these ends, and say why both Lagrangians give the same throw.
:::

::: figure fig:act-exr-shelf {fig=m3-03-exr-shelf width=0.5}
A ball thrown from a hand at the height $z = 0$ to a shelf higher up. The true path (ink) and two other paths between the same ends at the same times (grey).
:::

::: exercise exr:act-dido {level=3 kind=derivation}
A fence of length $\ell$ runs from one point of a straight shore to another, and the land between the fence and the shore has the area $\int y\,\mathrm{d}x$ (@fig:act-exr-dido). (a) The two ends are fixed. Use a multiplier to show that the fence of the largest area for its length is an arc of a circle. (b) Let the ends move along the shore. Among arcs of a circle of length $\ell$, show that the semicircle encloses the most. (c) For $\ell = \qty{100}{m}$, compare the semicircle with the best rectangle of three sides.
:::

::: figure fig:act-exr-dido {fig=m3-03-exr-dido width=0.6}
Fences of the same length along a straight shore: three arcs of a circle with different ends (grey and ink), and a rectangle of three sides (dashed). The semicircle is drawn in ink.
:::

::: exercise exr:act-damped {level=3 kind=derivation}
Take the Lagrangian $\mathcal{L} = \mathrm{e}^{\gamma t}\bigl(\tfrac12 m\dot x^2 - \tfrac12 kx^2\bigr)$, with a constant $\gamma$. (a) Show that Lagrange's equation gives $m\ddot x + m\gamma\dot x + kx = 0$, the oscillator with a drag proportional to the speed. (b) Find $\partial\mathcal{L}/\partial\dot x$. How does it differ from the momentum $m\dot x$? (c) Why does this Lagrangian not undo @mis:act-covers-friction?
:::

## Paths on a grid

::: exercise exr:act-two-steps {level=1 kind=computation}
Put the throw of @ex:act-grid-throw on a grid of only $N = 2$ steps of $\Delta t = \qty{0.5}{s}$, with one inner point $q_1$ (@fig:act-exr-two-step). (a) Write $S_\mathrm{d}$ as a function of $q_1$. (b) Find the $q_1$ that makes it stationary, and the value of $S_\mathrm{d}$ there. (c) Compare both with @exr:act-triangle.
:::

::: figure fig:act-exr-two-step {fig=m3-03-exr-two-step width=0.6}
(a) A grid path of two steps for a throw: the ends are fixed and one point $q_1$ in the middle is free (ink), with the smooth parabola dashed. (b) The discrete action against $q_1$: a parabola that opens upward.
:::

::: exercise exr:act-euler-energy {level=1 kind=computation}
Take Euler's rule for the oscillator of @ex:act-two-rules, with $\Delta t = \qty{0.02}{s}$. (a) After how many steps has the energy doubled, and at what time? (b) What step would keep the growth of the energy below 1 percent over \qty{10}{s}? How many steps would that take?
:::

::: exercise exr:act-leapfrog-energy {level=2 kind=derivation}
Apply the leapfrog @eq:act-leapfrog to an oscillator, $U = \tfrac12 kx^2$. (a) Show that the quantity $E_\mathrm{d} = \tfrac12 m\bigl((x_{k+1} - x_k)/\Delta t\bigr)^2 + \tfrac12 k\,x_k x_{k+1}$ is the same at every step. (b) Show that $E_\mathrm{d}$ tends to the energy as $\Delta t \to 0$. (c) Find $E_\mathrm{d}$ for the start of @ex:act-two-rules, and compare it with the energy at the start.
:::

::: exercise exr:act-leapfrog-period {level=3 kind=derivation}
(a) Show that $x_k = \cos(k\,\Omega\,\Delta t)$ solves the leapfrog for an oscillator of angular frequency $\omega_0$, if $\sin(\Omega\,\Delta t/2) = \omega_0\Delta t/2$. (b) For $\omega_0 = \pi$ in $\mathrm{rad/s}$ and $\Delta t = \qty{0.5}{s}$, find the period of the leapfrog (@fig:act-exr-leapfrog). (c) What happens for $\Delta t > 2/\omega_0$?
:::

::: figure fig:act-exr-leapfrog {fig=m3-03-exr-leapfrog width=0.7}
An oscillator with a period of \qty{2}{s} (dashed) and the leapfrog with steps of \qty{0.5}{s} (dots). The dots lie on a cosine of a shorter period (ink), and they get ahead of the true swing.
:::

## Lab: the action of a thrown ball

::: exercise exr:act-lab-scale {level=2 kind=computation}
In the lab of @sec:act-thrown-ball-lab the scale is set 10 percent too small, so every tracked length comes out 0.9 of the true one. (a) Show that the tracked heights then follow a parabola with the downward acceleration $a' = 0.9\,g$. (b) Use the smooth action with $g$ to find the slope $b$ and the curvature $c$ of $S(\varepsilon)$ for the bend $\varepsilon\sin(\pi t/T)$. Show that the bottom lies at $\varepsilon^* = 4T^2(g - a')/\pi^3$. (c) Find $\varepsilon^*$ for $T = \qty{0.800}{s}$.
:::

::: exercise exr:act-lab-drag {level=1 kind=context}
The drag of the air on a tennis ball at \qty{5}{m/s} is about a twentieth of its weight. Yet in the lab it moves the bottom of the action by only \qty{0.24}{mm}. (a) Which way does the vertical part of the drag point while the ball rises, and while it falls? (b) Why do the two halves of the flight nearly cancel for the bend $\sin(\pi t/T)$? (c) Which bend would show the drag better?
:::
