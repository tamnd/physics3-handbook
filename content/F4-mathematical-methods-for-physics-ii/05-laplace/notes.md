---
title: Notes
---

## History

::: note {for=history}
Pierre-Simon Laplace used integrals of the form $\int f(t)\,e^{-st}\,\mathrm{d}t$ in his treatise on probability of 1812 [@laplace1812]. For him they were generating functions, a way to turn a sequence or a function into a function of a new variable. Euler had used similar integrals earlier to solve linear equations. Neither treated the transform as a tool for circuits, which did not yet exist.
:::

::: note {for=history}
Oliver Heaviside, a telegraph engineer, solved the equations of cables and circuits in the 1890s by a calculus of his own [@heaviside1893]. He replaced the derivative $\mathrm{d}/\mathrm{d}t$ by a letter $p$ and did algebra with it, much as @sec:lpl-derivatives does with $s$. His answers for a switch closed at $t = 0$ were right, but he gave no proofs. Mathematicians of the Royal Society distrusted the method, and they refused the third part of his paper.
:::

::: note {for=history}
Thomas Bromwich showed in 1916 that Heaviside's rules follow from an integral along a vertical line in the complex plane [@bromwich1916]. That integral is @eq:lpl-inverse, and closing it round the poles gives the partial fractions of @sec:lpl-partial-fractions. Gustav Doetsch then built the theory on Laplace's integral in his German books from 1937 on [@doetsch1974]. After that, engineers wrote $s$ in place of Heaviside's $p$, and the transfer function and the $s$ plane became the language of control.
:::

## Where it goes

The delays of @sec:lpl-shifts return in control, where a dead time $e^{-sd}$ in a loop limits how fast feedback can act. The impedances of @sec:lpl-circuits extend to any network of parts, and the poles of the network follow from its divider. In E1, the step responses of RC, LR and RLC circuits are the transients of this chapter. Engineers design feedback, as in @exr:lpl-inverted-control, by moving the poles of a transfer function to the left half plane.

## Data

This chapter uses no data set. The circuit of the opening, with \qty{200}{\Omega}, \qty{100}{mH} and \qty{1.0}{\mu F}, is a model with the stated values. Its peak current of \qty{10.4}{mA} suits the output of a microcontroller. So does the charging current of @ex:lpl-rc-charge, at most \qty{0.4}{mA}. The stick of @ex:lpl-unstable is an ideal point mass on a light rod. The readings of @sec:lpl-rlc-lab are values of the model of @ex:lpl-rlc-step at the stated values, every \qty{110}{\mu s}, with no noise and no rounding. They are not a measurement. Their rate is that of analogRead on an Arduino Uno at its usual settings, near \qty{9}{kHz}. The pulse of @ex:lpl-rc-pulse and the circuits of the exercises are models too.

## Other books

Boas [@boas2006, Chapter 8] solves linear equations with the Laplace transform and a table, at the level of this chapter. Riley, Hobson and Bence [@riley2006, Chapter 13] give the transform beside the Fourier transform, with the rules and the inversion by partial fractions. Arfken, Weber and Harris [@arfken2013, Chapter 20] give the Bromwich integral and its evaluation by residues. Oppenheim and Willsky [@oppenheim1997, Chapter 9] treat the region of convergence, the transfer function, its poles and zeros and stability, as an engineer uses them. Doetsch [@doetsch1974] gives the proofs of existence and uniqueness, and math3:N4 gives them in Math 3.0.
