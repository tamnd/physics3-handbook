---
title: Notes
---

## History

::: note {for=history}
The hanging chain is older than the wave equation. In a paper printed in 1738 Daniel Bernoulli treated a thread loaded with beads and then a chain that hangs from one end [@bernoulli1738]. For the chain he found the shape of each mode as the series $S$ of @eq:stl-chain-series, and the lowest frequency from its first zero. It was the first appearance of the function that Chapter 10 writes $J_0$. He also saw that a thread with $n$ beads has $n$ modes.
:::

::: note {for=history}
Charles Sturm and Joseph Liouville came to the general form through heat. Fourier had solved the heat equation in a uniform bar. Sturm treated a bar whose section and conductivity change along it, and that led him to the equation $(py')' + (\lambda w - q)y = 0$. In 1836 he showed how the zeros of its solutions move as $\lambda$ grows, which gives the count of zeros of @sec:stl-eigen [@sturm1836]. In the same volume of his new journal, Liouville showed how to expand a function in these modes, with weighted overlaps [@liouville1836]. Lützen tells the story of their papers [@lutzen1984].
:::

::: note {for=history}
Lord Rayleigh found frequencies from energies [@rayleigh1877]. He guessed the shape of a motion, set the largest kinetic energy equal to the largest potential energy, and solved for the frequency. He showed that the answer is never too low, and he used the method on strings, bars and loaded springs. Walther Ritz later turned it into a way to tune a trial with free numbers, as with $a$ in @fig:stl-rayleigh.
:::

## Where it goes

Chapter 9 uses the Legendre modes on a sphere. Chapter 10 uses the Bessel modes of a drum, among them the series $S$ of the chain. In Q1 and Q2 the time-independent Schrödinger equation has the Sturm-Liouville form, with the energy as the eigenvalue. So the states of a particle are orthogonal and their energies real. The Rayleigh quotient becomes the variational method, which bounds the ground-state energy of an atom from above. F5, Computational Physics, takes up the integration of equations step by step, of which the shooting of @sec:stl-shooting is one use.

## Data

The chain of the text is ideal: perfectly flexible, with no stiffness and no air drag. A ball chain of the kind used for bath plugs comes close, because its balls turn freely on their links. A chain with a stiff link, such as a small necklace chain, has slightly higher frequencies. The cords of the string of two densities are round values for a light braided cord and a heavier one. The frame counts of the lab are made from the model, as the lab says. A phone films at a frame rate close to its label in good light, but some phones let the rate drift in dim light, which is why the lab checks it against a stopwatch. The value $g = \qty{9.81}{m/s^2}$ and copper's $D = \qty{1.16e-4}{m^2/s}$ are those of Chapter 7.

## Other books

Boas [@boas2006, Chapter 12] gives the Sturm-Liouville form, orthogonality with a weight and the series of special functions, with many worked problems. Riley, Hobson and Bence [@riley2006, Chapter 17] treat self-adjoint operators, the expansion in eigenfunctions and the Rayleigh-Ritz method. Arfken, Weber and Harris [@arfken2013, Chapter 8] give the Sturm-Liouville theory with the variational estimate. Press, Teukolsky, Vetterling and Flannery [@press2007, Chapters 9, 17 and 18] give bisection and the secant rule, the Runge-Kutta step and the shooting method, with code. Webster's horn equation [@webster1919] is the Sturm-Liouville problem of @exr:stl-horn. math3:N12 gives the proofs, and math3:N9 the spectral theorem behind them.
