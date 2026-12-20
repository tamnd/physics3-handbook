---
title: Exercises
---

::: exercise exr:weq-necklace {level=1 kind=computation}
A necklace has beads of mass $m = \qty{1.0}{g}$, threaded $a = \qty{2.0}{cm}$ apart on a light thread. It lies on a smooth table, stretched with the tension $F_\mathrm{T} = \qty{4.9}{N}$. (a) Find $\mu$, and the wave speed $v$ of a smooth string with the same $\mu$ and $F_\mathrm{T}$. (b) Find the link constant $\kappa$ and the highest angular frequency $2\sqrt{\kappa/m}$ of the necklace. (c) Find the speed and the frequency of a harmonic wave of wavelength \qty{0.20}{m} on the necklace, and compare them with the smooth string.
:::

::: exercise exr:weq-dimensions {level=1 kind=derivation}
Suppose that you do not know @eq:weq-speed. You know only that the speed of a wave on a string can depend on the tension $F_\mathrm{T}$, the mass per length $\mu$ and the amplitude $A$ of the wave. (a) Write $v = C\,F_\mathrm{T}^{p}\,\mu^{q}A^{r}$ with a number $C$, and find $p$, $q$ and $r$ from the units. (b) Now let the speed depend on the length $L$ of the string too. Show that the units can no longer rule out a dependence on the amplitude. Which argument of @sec:weq-string still rules it out?
:::

::: exercise exr:weq-guitar-strings {level=1 kind=context}
The six strings of a guitar have the same vibrating length and almost the same tension. The lowest string sounds at \qty{82.4}{Hz} and the highest at \qty{329.6}{Hz}, two octaves higher. A string sounds at the frequency $v/(2L)$, as @ex:weq-guitar says. (a) By what factor must $\mu$ of the low string be larger than $\mu$ of the high string? (b) If both strings were plain steel, what would the ratio of their diameters be? (c) A common set has the diameters \qty{0.25}{mm} and \qty{1.17}{mm}. The low string is a steel core with a wire wound round it. Give two reasons why the ratio of the diameters is larger than in (b).
:::

::: exercise exr:weq-rail {level=1 kind=computation}
A worker hits a long steel rail with a hammer. You stand \qty{12}{m} away with one ear on the rail, and hear the blow twice. Use @eq:weq-rod-speed, which holds for a thin rod, and the speed \qty{343}{m/s} of sound in air. (a) Find the time that each sound takes to reach you, and the time between them. (b) Take it that the ear hears two sounds as separate when they are at least \qty{0.10}{s} apart. How far from the hammer must you be for that?
:::

::: exercise exr:weq-read-wave {level=1 kind=computation}
@fig:weq-exr-read shows a snapshot of a harmonic wave on a string at $t = 0$, and the history of the point at $x = 0$. (a) Read off the amplitude, the wavelength and the period, and find $k$, $\omega$ and the wave speed. (b) Which way does the wave move? Compare the slope of the snapshot at $x = 0$ with the velocity of the point there. (c) Write $y(x, t)$. (d) Find the largest speed of a point of the string.
:::

::: figure fig:weq-exr-read {fig=m2-06-exr-read width=1}
(a) A snapshot of a harmonic wave on a string at $t = 0$. (b) The history of the point at $x = 0$. Both have a fine grid for reading.
:::

::: exercise exr:weq-which-solve {level=1 kind=derivation}
Take $v = \qty{2.0}{m/s}$, with $x$ in metres and $t$ in seconds. Which of these functions solve @eq:weq-wave? Write each one that does in the form of @eq:weq-general. (a) $(x - 2t)^2$. (b) $\sin x\cos 2t$. (c) $x^2 + 4t^2$. (d) $e^{-(x^2 - 4t^2)}$. (e) $\ln(x + 2t)$, where $x + 2t > 0$.
:::

::: exercise exr:weq-one-way {level=2 kind=derivation}
You want to start a pulse of the shape $y_0(x)$ that moves only to $+x$. (a) Use @der:weq-initial to show that the string must have the velocity $u_0(x) = -v\,y_0'(x)$ at $t = 0$. (b) Draw $u_0$ for a triangle of height $h$ and half-width $w$. Which part of the string moves up at the start? (c) What happens if you give the string the velocity $u_0 = +v\,y_0'$ instead?
:::

::: exercise exr:weq-meet {level=2 kind=computation}
@fig:weq-exr-meet shows two triangular pulses on a long string at $t = 0$. Each moves at $v = \qty{1.0}{m/s}$ in the direction of its arrow. (a) Draw the string at $t = \qty{0.75}{s}$, \qty{1.0}{s} and \qty{2.0}{s}. (b) At $t = \qty{1.0}{s}$, find the velocity of the string between $x = \qty{-0.50}{m}$ and $x = \qty{0.50}{m}$.
:::

::: figure fig:weq-exr-meet {fig=m2-06-exr-meet width=1}
Two triangular pulses on a long string at $t = 0$, an upward pulse that moves to the right and a downward pulse that moves to the left. The grid helps you draw the string at later times.
:::

::: exercise exr:weq-sharp {level=2 kind=estimation}
A hard pluck raises the tension of a string by @eq:weq-tension-rise, so the pitch rises. (a) Show that a small rise $\Delta F_\mathrm{T}$ raises the frequency of the string by the fraction $\Delta f/f = \Delta F_\mathrm{T}/(2F_\mathrm{T})$. (b) How far must you pull the middle of the steel string of @ex:weq-guitar aside to make its note 1 percent sharp? (c) A nylon string of a classical guitar has the same length, $d = \qty{0.70}{mm}$, $Y = \qty{4.0}{GPa}$ and $F_\mathrm{T} = \qty{60}{N}$. By what fraction does its pitch rise for the same pull? Which string keeps its pitch better?
:::

::: exercise exr:weq-lab-weight {level=2 kind=data}
Use the simulated readings of @lab:weq-pulse-speed, or your own. (a) A reader has no luggage scale and takes the tension to be the weight of the load. With $\const{g}$, the five loads give 9.8, 19.6, 29.4, 39.2 and \qty{49.1}{N}. The straight line that fits $v^2$ against these tensions has the slope \qty{12.15}{m/kg}, with a standard error of \qty{0.16}{m/kg}. What value of $\mu$ does the reader get? Compare it with the kitchen scale. (b) Find the ratio of the reading of the luggage scale to the load in each row of the table. What does it tell you about the broom handle? (c) Suggest a change to the set-up that makes the tension equal to the weight of the load.
:::

::: exercise exr:weq-grid-exact {level=2 kind=derivation}
A computer solves the wave equation on a grid of points $\Delta x$ apart, at times $\Delta t$ apart, with the rule
$$ y_j^{n+1} = 2y_j^n - y_j^{n-1} + \left(\frac{v\,\Delta t}{\Delta x}\right)^2\left(y_{j+1}^n - 2y_j^n + y_{j-1}^n\right) , $$
where $y_j^n$ is the displacement of point $j$ at step $n$ (see the notes of this chapter). Take $v\,\Delta t = \Delta x$. (a) Show that the rule becomes $y_j^{n+1} + y_j^{n-1} = y_{j+1}^n + y_{j-1}^n$. (b) Let $y_j^n = f(j\,\Delta x - nv\,\Delta t)$ for any function $f$. Show that it obeys the rule of (a) exactly. Do the same for $g(j\,\Delta x + nv\,\Delta t)$. What does this say about the error of the grid at these points? (c) A program follows a string with $v = \qty{100}{m/s}$ on 200 cells over \qty{1.0}{m}. Find the largest time step for which the rule is stable.
:::

::: exercise exr:weq-hammer-energy {level=3 kind=derivation}
A string has the kinetic energy $\tfrac12\mu\,(\partial y/\partial t)^2$ per length, and the potential energy $\tfrac12 F_\mathrm{T}\,(\partial y/\partial x)^2$ per length, which is the work done to stretch it (Chapter 7 derives this). (a) Find the energy that the hammer of @fig:weq-hit gives the string. (b) Find the kinetic and the potential energy of the string at a late time, from the shape and the velocities of @chk:weq-dalembert. (c) Compare (a) and (b).
:::

::: exercise exr:weq-spring-mass {level=3 kind=derivation}
A spring of mass $M$, length $L$ and spring constant $k_\mathrm{s}$ hangs from a fixed support at $x = 0$ and carries a body of mass $m$ at $x = L$. Let $s(x, t)$ be the displacement of each coil from its place at equilibrium, so that gravity drops out as in Chapter 1. (a) Show that $s = B\sin(kx)\cos(\omega t)$ with $\omega = vk$ solves the wave equation of the spring and is zero at the support. (b) At $x = L$ the spring pulls on the body with the force $-k_\mathrm{s}L\,\partial s/\partial x$ along $x$. Use Newton's second law for the body to show that $\beta = kL$ obeys $\beta\tan\beta = M/m$, with $\omega^2 = \beta^2 k_\mathrm{s}/M$. (c) For a light spring $\beta$ is small. Use $\tan\beta \approx \beta + \beta^3/3$ to get $\omega^2 \approx k_\mathrm{s}/(m + M/3)$, the result of @eq:sho-spring-mass. (d) For $M = m$, solve $\beta\tan\beta = 1$ by trial, and find the effective mass of the spring.
:::
