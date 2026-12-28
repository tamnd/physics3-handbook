---
title: Exercises
---

## Systems and Euler's method

::: exercise exr:ode-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Where does Euler's method with steps of one day put Encke after one orbit? Why does the error carry the comet outwards? (b) The step of RK4 is halved. By what factor does its error fall, on the oscillator of @ex:ode-oscillator and on the orbit of Encke? (c) How much longer is the longest adaptive step than the shortest, for the tolerance $10^{-10}$?
:::

::: exercise exr:ode-drag {level=1 kind=computation}
A ball is thrown with the velocity $(10, 10)$ m/s, along and up. It feels the drag $-(k/m)|\mathbf{v}|\mathbf{v}$ with $k/m = 0.01\ \mathrm{m^{-1}}$, and $g = 9.81\ \mathrm{m/s^2}$. (a) Write its motion as a system for the state $(x, z, v_x, v_z)$. (b) Take one Euler step of 0.1 s from the origin. (c) Compare $v_z$ with the step without drag.
:::

::: exercise exr:ode-blowup {level=2 kind=derivation}
Take $y' = y^2$ with $y(0) = 1$. (a) Separate the variables and find $y(t)$. Where does it become infinite? (b) Show that $f(y) = y^2$ satisfies a Lipschitz condition on $|y| \le Y$ with $L = 2Y$. Why does the theorem of @sec:ode-first-order still allow the blow-up? (c) Euler's method with $h = 0.1$, 0.01 and 0.001 gives $y(1) = 6.13$, 30.4 and 193. What do these numbers tell you, and how could a program notice the trouble?
:::

::: exercise exr:ode-euler-energy {level=2 kind=derivation}
(a) Use @eq:ode-euler-growth to show that Euler's method multiplies the amplitude of the oscillator by $(1 + h^2)^{T/(2h)}$ over the time $T$. Show that this is close to $e^{hT/2}$ for a short step. (b) Which step keeps the growth below 1 percent over ten periods, $T = 20\pi$? How many steps is that? (c) RK4 shrinks the amplitude by about $h^6/144$ a step. Which step keeps that loss below 1 percent over the same time, and how many steps is that?
:::

## Runge-Kutta methods

::: exercise exr:ode-heun {level=2 kind=derivation}
Heun's method takes $k_1 = f(t_n, y_n)$, $k_2 = f(t_n + h, y_n + h k_1)$ and $y_{n+1} = y_n + h(k_1 + k_2)/2$. (a) Show by the expansion of @sec:ode-runge-kutta that it has order 2. (b) What does it become when $f$ depends on $t$ only? (c) Show that for $y' = \lambda y$ it multiplies $y_n$ by $1 + z + z^2/2$, as the midpoint method does.
:::

::: exercise exr:ode-rk4-stability {level=3 kind=derivation}
For $y' = \lambda y$, RK4 multiplies $y_n$ by the factor $R(z)$ of @eq:ode-rk4-linear, with $z = h\lambda$. (a) Take $\lambda < 0$, a decay. Show that $R(-2) = 1/3$ and $R(-3) = 1.375$. Find the most negative $z$ for which $|R(z)| \le 1$, to three digits. (b) For the oscillator, $z = ih$. Show that RK4 shrinks the amplitude for $h < 2\sqrt{2}$ and lets it grow for $h > 2\sqrt{2}$. (c) A decay has the rate $1000\ \mathrm{s^{-1}}$. What is the longest step for which RK4 does not let the computed solution grow?
:::

::: exercise exr:ode-order-measure {level=1 kind=computation}
Use the table of RK4 and the midpoint method on the orbit of Encke in @sec:ode-runge-kutta. (a) Find the ratios of successive errors of the midpoint method. Which order do they show? (b) How many fixed steps of RK4 reach an error of $10^{-10}$ au? (c) How many steps of the midpoint method would reach the same?
:::

## Adaptive steps

::: exercise exr:ode-doubling-order {level=2 kind=derivation}
(a) Repeat the derivation of @eq:ode-doubling for the midpoint method, whose local error is of the order $h^3$. Which number replaces 15? Which power replaces $1/5$ in @eq:ode-new-step? (b) Do the same for a method of order $p$.
:::

::: exercise exr:ode-tol-steps {level=2 kind=computation}
Use the table of `ExampleSolver` in @sec:ode-adaptive. (a) For each tolerance, divide the error at the end, in au, by the tolerance. (b) Estimate the tolerance and the number of steps that give an error of $10^{-10}$ au at the end. A run with $\mathrm{Tol} = 5.4 \times 10^{-14}$ takes 1123 steps and 2 lost, and ends $9.97 \times 10^{-11}$ au off. (c) Compare its slopes with those of the fixed step of @exr:ode-order-measure (b).
:::

::: exercise exr:ode-energy-check {level=3 kind=context}
On a Kepler orbit, the energy per unit mass $E = v^2/2 - \mu/r$ and the angular momentum per unit mass $L = x v_y - y v_x$ stay constant. (a) Show this from $\mathbf{r}' = \mathbf{v}$ and $\mathbf{v}' = -\mu\mathbf{r}/r^3$. (b) RK4 with 1207 fixed steps follows Encke from perihelion. In the first ten days it changes $E$ by $+7.4 \times 10^{-6}$ of itself, and $L$ by $-6 \times 10^{-8}$. Both then hold until the last days. By Kepler's third law the period goes as $|E|^{-3/2}$. How much shorter is the period of the computed orbit? (c) The comet ends $5.4 \times 10^{-4}$ au from perihelion, almost wholly along the orbit and ahead of it. Its speed at perihelion is 0.0401 au/day. Explain the error with (b). (d) In the last days, near perihelion again, the steps take back half the change of $E$. Why does a check of $E$ only at the end mislead? (e) A code keeps $E$ and $L$ to $10^{-12}$. Does that show that its positions are right? Name a fault that this check would miss.
:::
