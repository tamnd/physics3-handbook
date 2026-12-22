---
title: Dimensional analysis
---

::: figure fig:dan-opening {fig=f1-04-opening width=1}
Four pendulums: two lengths of thread, each with a light bob and a heavy bob. The two short pendulums have one period, and the two long pendulums have one period, twice as long. Find which change made a difference to the period.
:::

Hang a nut on a thread and let it swing. It goes to and fro with a steady beat, the period $T$. What sets the period? The length $L$ of the thread may matter, and so may the mass $m$ of the nut and the pull of gravity, $g$. The full answer needs the equation of motion of the pendulum. But a large part of the answer needs no equation at all. The period is a time, and the only way to make a time from $L$, $m$ and $g$ is $\sqrt{L/g}$. So $T$ is a pure number times $\sqrt{L/g}$, and the mass has no part in it.

This chapter turns that argument into a method. You list the quantities that a result can depend on. You write the result as a product of their powers. Then the rule of homogeneity of Chapter 3 gives a linear equation for each base dimension, and the equations give the powers. The method finds the form of a law. For example, it finds how the period of a pendulum grows with its length. It also finds how the year of a planet grows with its distance from the Sun, and how the speed of a water wave grows with its wavelength. It does not find the pure number in front, and @sec:dan-limits says what else it cannot find.

Chapter 3 gave the dimensions and the rule of homogeneity, and this chapter uses both on each page. Chapter 5 turns the method into the pi theorem. Math 3.0 gives linear systems in math3:A1, Chapter 2, and power functions in math3:N1.

## Goals

After this chapter you can:

- list the variables of a problem, write the law as a product of their powers, and find the exponents from the dimensions (Rayleigh's method);
- find the form of the period of a pendulum, the speed of sound in a gas, the period of an orbit, and the speed of waves on water and on a string;
- say what dimensional analysis cannot give: the dimensionless constant, a function of a dimensionless variable, and the effect of a variable that you left out;
- measure the period of a pendulum at five lengths, find the exponent from a log-log fit, and compare it with the value 1/2 that dimensional analysis gives.

## Are you ready?

This chapter uses dimensions and two linear equations in two unknowns. Try the questions. If an answer is wrong, read @sec:dim-dimensions again, and the part of math3:A1 on linear systems.

::: check chk:dan-ready
1. Write the dimension of a force and of a pressure as products of powers of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$.
2. Solve $x + y = 1$ and $x - 2y = 0$.
3. On log-log axes a line goes up by 3 when it goes across by 2. Write the power law that it shows.
:::

## Predict

Two pendulums have threads of the same length. One has a bob of 50 g and the other a bob of 200 g. You let them go together from the same small angle. Which one swings faster, or do they keep in step? Write your guess. @sec:dan-pendulum gives the answer.
