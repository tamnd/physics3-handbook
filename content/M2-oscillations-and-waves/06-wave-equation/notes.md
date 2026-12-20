---
title: Notes
---

## History

::: note {for=history}
Brook Taylor found the frequency of the lowest mode of a string in 1713, by assuming the shape of its motion. In 1747 d'Alembert wrote the motion of a string as a partial differential equation, one of the first in physics, and solved it as the sum of two shapes that move in opposite directions [@dalembert1747]. He held that the shapes must be smooth curves given by a formula. Euler answered in 1748 that the string can start from any shape that a hand can draw, a triangle with a corner included, as in @fig:weq-pluck-split. In 1753 Daniel Bernoulli claimed that every motion of a string is a sum of its modes. The three men argued for decades about what a function is. Fourier settled much of the argument in the next century, and Chapter 9 starts from his answer.
:::

## Where it goes

This chapter took the string as so long that its ends play no part. Chapter 7 adds the ends. A pulse that reaches a fixed end comes back upside down. A pulse that reaches a joint with a different string is partly sent on and partly sent back, by amounts that the impedance $Z = \sqrt{F_\mathrm{T}\mu}$ sets. Chapter 7 also finds the energy and the power that a wave carries. Chapter 8 puts two ends on the string and finds its standing waves, the modes $\omega_n = n\pi v/L$ of @sim:weq-chain, and the sound of a pipe. Chapter 9 writes every shape of a string as a sum of the harmonic waves of @sec:weq-harmonic. Chapter 10 drops the condition that all wavelengths move at one speed: the chain of @sec:weq-continuum, a stiff wire and the waves on water have dispersion, and a pulse on them spreads. Outside this volume, E1 Chapter 13 solved the same equation for light, and M6 derives the speed of sound from the gas laws. The volumes on quantum mechanics meet a wave equation that is first order in time.

## A chain on a computer

To solve the wave equation on a computer, we go back from the string to the chain. Put points a distance $\Delta x$ apart, step the time by $\Delta t$, and replace both second derivatives by second differences. The rule for the next step is
$$ y_j^{n+1} = 2y_j^n - y_j^{n-1} + \left(\frac{v\,\Delta t}{\Delta x}\right)^2\left(y_{j+1}^n - 2y_j^n + y_{j-1}^n\right) , $$
where $y_j^n$ is the displacement of point $j$ at step $n$. Courant, Friedrichs and Lewy showed in 1928 that the rule is stable only when $v\,\Delta t \le \Delta x$. In one step, no signal may move further than one spacing, the distance that the rule can see. With $v\,\Delta t = \Delta x$ the rule gives d'Alembert's solution exactly at the points, because the characteristics then pass through the points of the grid. The figures of this chapter that follow a pulse on a chain use the equation of the beads (@eq:weq-chain), with a time step far below the period of the fastest mode.

::: simulation sim:weq-string (The wave equation on a grid) {sim=string}
The program `sims/M2/string` uses this rule on a string of length $L$ with 200 cells, in units where $L = 1$ and $v = 1$. It starts a pulse at rest and compares the grid at $t = 0.3$ with @eq:weq-dalembert. With $v\,\Delta t/\Delta x = 1$ the two agree to $1.1 \times 10^{-15}$ of the height of the pulse, the round-off of the computer. With $v\,\Delta t/\Delta x = 0.8$ and $0.5$ the largest error is $1.2 \times 10^{-3}$ and $2.5 \times 10^{-3}$, and it falls as $(\Delta x)^2$ on finer grids. The energy stays constant to $5 \times 10^{-15}$ while $v\,\Delta t \le \Delta x$. With $v\,\Delta t/\Delta x = 1.02$ the shortest wave of the grid grows by the factor 1.4884 in each step, and after 400 steps the largest displacement is $9 \times 10^{51}$.
:::

So a smaller time step does not always help. When $v\,\Delta t < \Delta x$, the short waves of the grid move too slowly, as on the chain of @sec:weq-continuum, and only $v\,\Delta t = \Delta x$ removes this error. @exr:weq-grid-exact shows why.

## The exact mass of a spring

The notes of Chapter 1 promised the exact condition for the lowest mode of a spring that carries a load. @exr:weq-spring-mass derives it from the wave equation of the spring: $\beta\tan\beta = M/m$, with $\beta = \omega\sqrt{M/k_\mathrm{s}}$. For a light spring it gives back the effective mass $M/3$ of @eq:sho-spring-mass. The derivation makes no assumption about the shape of the motion. The shape comes out of the equation: a quarter of a sine wave or less, which is close to a straight line for a light spring.

## Other books

French [@french1971waves] derives the wave equation of a string and of a rod, and solves it by d'Alembert's method, at the level of this volume. Georgi [@georgi1993] builds the waves on a string as the limit of the normal modes of a chain of beads, as this chapter does, and uses the language of modes throughout. Ling, Sanny and Moebs [@ling2016, Chapter 16] treat the waves on a string, the wave speed and the wave equation at a first-year level, with many worked numbers.
