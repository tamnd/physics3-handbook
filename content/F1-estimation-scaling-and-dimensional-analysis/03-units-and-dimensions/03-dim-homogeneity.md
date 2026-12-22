---
title: Dimensional homogeneity
---

Each equation of physics has **dimensional homogeneity**: each term on each side has the same dimension. The reason is the units. A true equation must stay true when you measure lengths in feet in place of metres. A change of unit multiplies each term by a power of the factor, and the power is the exponent of $\mathsf{L}$ in the term. If two terms had different dimensions, the change would multiply them by different factors, and an equation that was true in metres would be false in feet. So 3 m + 2 m is 5 m, and 3 m + 2 s is not a quantity at all.

The rule gives a check that needs no physics. Write the dimension of each term, and if one term differs, the equation is wrong. @fig:dim-homogeneity shows this check on the equations of the next two examples.

::: example ex:dim-suvat (A check of an equation of motion)
A body moves on a line with the constant acceleration $a$. Its speed goes from $u$ to $v$ while it moves the distance $s$, and $v^{2} = u^{2} + 2as$. Check that the equation is homogeneous.

*Each term.* $\dim v^{2} = \dim u^{2} = (\mathsf{L}\mathsf{T}^{-1})^{2} = \mathsf{L}^{2}\mathsf{T}^{-2}$. The factor 2 is a pure number, so $\dim(2as) = \mathsf{L}\mathsf{T}^{-2} \times \mathsf{L} = \mathsf{L}^{2}\mathsf{T}^{-2}$.

*Result.* The three terms have one dimension, so the equation passes the check.
:::

::: example ex:dim-pendulum-error (An error found by dimensions)
A student writes the period of a pendulum of length $L$ as $T = 2\pi\sqrt{g/L}$. Find the error.

*The dimension.* $\dim(g/L) = \mathsf{L}\mathsf{T}^{-2}/\mathsf{L} = \mathsf{T}^{-2}$, so $\dim\sqrt{g/L} = \mathsf{T}^{-1}$. The left side is a time, $\mathsf{T}$. The two sides differ, so the formula is wrong.

*The repair.* The fraction is upside down: $\sqrt{L/g}$ has the dimension $\mathsf{T}$. The formula for small swings is $T = 2\pi\sqrt{L/g}$, and for $L = \qty{1.00}{m}$ it gives 2.01 s. The wrong formula gives 19.7 for the same pendulum, and with the wrong dimension it is not a time in seconds.
:::

::: figure fig:dim-homogeneity {fig=f1-03-homogeneity width=1}
Two equations with the dimension of each term written under it. In $v^{2} = u^{2} + 2as$ all three terms have $\mathsf{L}^{2}\mathsf{T}^{-2}$. In the wrong formula of the pendulum the two sides differ, and the term that does not match is in the accent colour.
:::

## Functions need a pure number

Some functions take only a pure number. The exponential function is the series $\exp x = 1 + x + x^{2}/2 + \dots$, which adds $x$ to $x^{2}$. If $x$ were 2 s, the series would add seconds to square seconds. So the argument of $\exp$ must be dimensionless, and so must the arguments of $\ln$, $\sin$ and $\cos$, for the same reason. In $x = A \sin(\omega t)$ the product $\omega t$ is a pure number, so $\omega$ has the dimension $\mathsf{T}^{-1}$. In $N = N_0 \exp(-t/\tau)$ the time $t$ is divided by a time $\tau$. In $\ln(p/p_0)$ the logarithm takes the ratio of two pressures. The logarithm of 5 m has no meaning, but the logarithm of $(5\ \mathrm{m})/(1\ \mathrm{m})$ does.

## What the check cannot find

A homogeneous equation can still be wrong. The equation $s = ut + at^{2}$ passes the check, but the true equation for a constant acceleration from the speed $u$ has $\frac{1}{2}at^{2}$. A pure number such as $\frac{1}{2}$ or $2\pi$ has no dimension, so the check cannot see it. The check finds a wrong power or a missing quantity. It cannot find a wrong pure number. Chapter 4 turns the check into a method to find a formula up to such a number, the method of [[dimensional-analysis>]].

::: check chk:dim-homogeneity
1. Is $x = vt + at^{2}$ homogeneous, with $x$ a length, $v$ a speed, $a$ an acceleration and $t$ a time?
2. Check the dimensions of $E = mc^{2}$.
3. Which of $t/\tau$, $t$ and $v/c$ can be the argument of $\exp$, with $t$ and $\tau$ times and $v$ and $c$ speeds?
:::
