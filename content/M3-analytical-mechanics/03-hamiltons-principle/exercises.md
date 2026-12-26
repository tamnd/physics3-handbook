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
