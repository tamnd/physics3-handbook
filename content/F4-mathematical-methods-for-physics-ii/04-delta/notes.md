---
title: Notes
---

## History

::: note {for=history}
Paul Dirac introduced the delta in 1927, in a paper on the meaning of the new quantum mechanics [@dirac1927]. He needed the transformation between two continuous sets of states to work as a sum does for a discrete set, and he wrote a function $\delta(x)$ that is zero for $x \ne 0$ and has the integral $1$. He said openly that no ordinary function behaves so, and used it as a shorthand for a limit of narrow functions. His book of 1930 [@dirac1930] made it a working tool of physics.
:::

::: note {for=history}
The idea is older than the name. Physicists had written a point charge as the limit of a small charged ball since the days of Poisson's equation, and Heaviside, in the 1890s, worked with a unit step in his calculus of circuits and with its derivative, an impulse. Fourier and Cauchy wrote integrals that act as the delta does, as the limit of a narrow kernel. What Dirac added was a symbol and rules that let one compute with it directly.
:::

## Where it goes

The second part of this chapter uses the delta for the response of an oscillator to a kick, and builds the response to any force from kicks. It then says what the delta is, a rule on smooth functions rather than a function. Chapter 5 takes the transform of the delta into the Laplace transform, and Chapter 11 builds Green's functions as the fields of point sources, with @eq:dlt-laplacian as their first case. Outside this volume the delta normalises the states of a free particle in Q2 Quantum Mechanics, and the point charge of E1 is a delta in its density.

## Data

The chapter uses no data set. The forces of the taps in @fig:dlt-opening, @fig:dlt-tap-shapes and @fig:dlt-click are models with the stated values, not measured, and so is the ring of the glass in @fig:dlt-opening.

## Other books

Boas [@boas2006, Chapter 8] gives the delta, its rules and the step, with exercises at the level of this chapter. Riley, Hobson and Bence [@riley2006, Chapter 13] give the delta with the Fourier transform and its use for the transforms of signals that never end. Arfken, Weber and Harris [@arfken2013, Chapter 1] give the sequences of narrow functions and the rules of @sec:dlt-rules, and Bracewell [@bracewell2000] the comb and its transform with pictures. Griffiths [@griffiths2017, Section 1.5] derives @eq:dlt-laplacian from the divergence theorem as this chapter does.
