---
title: Roots and minima
---

::: figure fig:rts-opening {fig=f5-03-opening width=1}
The orbit of comet 2P/Encke, with the semi-major axis $a = 2.2182$ au and the eccentricity $e = 0.84709$ [@sbdb2026encke]. The Sun sits at a focus, and the dashed circle of radius $a$ shares the centre of the ellipse. The comet is drawn on 1 January of 2025, 2026 and 2027. For each date a thin line from the centre makes the eccentric anomaly $E$ with the long axis. The comet lies on the ellipse straight below or above the point where that line meets the circle. The mean anomaly $M$ grows evenly with time, but $E$, and the comet with it, races round the end near the Sun.
:::

Comet 2P/Encke goes round the Sun every 3.30 years, one of the shortest periods of any comet. Its orbit is a long ellipse. At perihelion it passes 0.339 au from the Sun, inside the orbit of Mercury. At aphelion it is 4.10 au out, between the orbits of Mars and Jupiter and nearer to that of Jupiter. Suppose you want to point a telescope at it on 1 January 2027. The orbit is known to many digits [@sbdb2026encke]. The time of the last perihelion is known too. The question is where on the ellipse the comet is at a given time.

Kepler answered it in 1609 in two steps. The first step is easy. The *mean anomaly* $M = 2\pi(t - t_\mathrm{p})/P$ grows evenly with the time $t$ since perihelion, where $t_\mathrm{p}$ is the time of perihelion and $P$ the period. The second step is hard. The position follows from the *eccentric anomaly* $E$, the angle of @fig:rts-opening, and $E$ obeys Kepler's equation,

$$ M = E - e\sin E. $$ {#eq:rts-kepler}

Given $E$, the formula gives $M$ at once. Given $M$, no formula made of a finite number of the usual functions gives $E$. Encke has $e = 0.847$, so the term $e\sin E$ is far from small, and no short series in $e$ will do either. On 1 January 2027 the mean anomaly of Encke is $347.98°$. The comet is 40 days before its next perihelion, and it is moving fast. Kepler himself solved such equations by guessing and correcting.

This chapter turns guessing and correcting into methods. You start with an equation $f(x) = 0$ and a way to compute $f$. A method makes a sequence of guesses that ends close to a root. Two questions decide which method to use. How sure is it to reach the root? How many evaluations of $f$ does it need for a given accuracy? Bisection is sure and slow. Newton's method is fast near the root and can fail far from it. The secant method is nearly as fast without the derivative, and a safe mix of it with bisection gives the method used in practice. The second half of the chapter finds minima, solves equations from physics, and measures the angle of a hanging weight in a lab.

## Goals

After this chapter you can:

- solve $f(x) = 0$ by bisection, Newton's method, the secant method and a safe mix of bisection and secant steps;
- state the conditions under which each method converges;
- give the order of each method, find the number of steps it needs for a given tolerance, and compare their costs in evaluations of $f$;
- choose a tolerance that the arithmetic can reach, and stop a method by a rule that cannot loop for ever;
- recognise where Newton's method fails: a flat tangent, a cycle and a start too far away;
- solve Kepler's equation for the eccentric anomaly of a comet at a given date;
- find a minimum by the golden section and by Newton's method on $f'$;
- turn a problem of physics into a root, and solve it with the right method.

## Are you ready?

This chapter uses the gap between floats and the machine epsilon (@sec:flt-floats), the derivative and the tangent line, and the Taylor series to second order. Try the questions.

::: check chk:rts-ready
1. What is the gap between the `float64` numbers near 0.84? Use $\epsilon_\mathrm{m} = 2^{-52}$ and the rule of @sec:flt-floats.
2. Write the tangent line of $f(x) = x^2 - 2$ at $x = 1$, and find where it crosses the $x$ axis.
3. Write the Taylor series of $\sin E$ about $E = 0$ to the term in $E^3$.
4. How many times must you halve 1 to get below $10^{-12}$?
:::

## Predict

Before you read on, write down your answers. (1) A method halves an interval that holds a root at each step. Starting from an interval of length $\pi$, how many steps does it need to pin the root to $10^{-12}$: about 10, 40 or 1000? (2) A method doubles the number of correct digits at each step. Starting with one correct digit, how many steps does it need for 15? (3) Can a method that steps to where the tangent meets the axis jump between two points for ever? @sec:rts-bisection and @sec:rts-newton give the answers, and @exr:rts-predict-check asks you to check yours.
