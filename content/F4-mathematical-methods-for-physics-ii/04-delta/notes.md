---
title: Notes
---

## History

::: note {for=history}
Paul Dirac introduced the delta in 1927, in a paper on the meaning of the new quantum mechanics [@dirac1927]. He needed the transformation between two continuous sets of states to work as a sum does for a discrete set. So he wrote a function $\delta(x)$ that is zero for $x \ne 0$ and has the integral $1$. He said openly that no ordinary function behaves so, and used it as a shorthand for a limit of narrow functions. His book of 1930 [@dirac1930] made it a working tool of physics.
:::

::: note {for=history}
The idea is older than the name. Physicists had written a point charge as the limit of a small charged ball since the days of Poisson's equation. In the 1890s Heaviside worked with a unit step in his calculus of circuits, and with its derivative, an impulse. Fourier and Cauchy wrote integrals that act as the delta does, as the limit of a narrow kernel. What Dirac added was a symbol and rules that let one compute with it directly.
:::

::: note {for=history}
For twenty years mathematicians treated the delta as a useful abuse. Laurent Schwartz gave it an exact meaning in his theory of distributions [@schwartz1950]. It has the test functions, the rule $\langle\delta, \varphi\rangle = \varphi(0)$ and the derivative by parts of @sec:dlt-distributions. Sergei Sobolev had used the same idea for weak solutions of wave equations in the 1930s. Schwartz received the Fields Medal in 1950 for this work. Lighthill [@lighthill1958] then wrote a short account for physicists and engineers, built on limits of narrow functions, much as this chapter does.
:::

## Where it goes

Chapter 5 takes the transform of the delta into the Laplace transform, where the transform of the impulse response becomes the transfer function $H(s)$. Chapter 11 builds Green's functions as the fields of point sources, with @eq:dlt-laplacian as their first case. Outside this volume, the delta normalises the states of a free particle in Q2 Quantum Mechanics. The point charge of E1 is a delta in its density.

## Data

The chapter uses no data set. The forces of the taps in @fig:dlt-opening, @fig:dlt-tap-shapes and @fig:dlt-click are models with the stated values, not measurements. So is the ring of the glass in @fig:dlt-opening. The readings of the lab in @sec:dlt-tap-lab are simulated. They use modes at \qty{880.4}{Hz} and \qty{2311}{Hz} with the decay times \qty{0.40}{s} and \qty{0.15}{s}, and $2\,\%$ of noise on each height.

## Other books

Boas [@boas2006, Chapter 8] gives the delta, its rules and the step, with exercises at the level of this chapter. Riley, Hobson and Bence [@riley2006, Chapter 13] give the delta with the Fourier transform and its use for the transforms of signals that never end. Arfken, Weber and Harris [@arfken2013, Chapter 1] give the sequences of narrow functions and the rules of @sec:dlt-rules. Bracewell [@bracewell2000] draws the comb and its transform. Griffiths [@griffiths2017, Section 1.5] derives @eq:dlt-laplacian from the divergence theorem as this chapter does. Lighthill [@lighthill1958] builds the delta and its derivatives as limits of good functions, the shortest road from this chapter to distributions. Schwartz [@schwartz1950] is the source of the theory, and math3:N7 gives its proofs.
