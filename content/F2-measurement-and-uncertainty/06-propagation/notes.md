---
title: Notes
---

## History

::: note {for=history}
Carl Friedrich Gauss gave the rule for the error of a function of several observations in his work on least squares of the 1820s. He wrote the mean square error of the result as the sum of the mean square errors of the observations, each times the square of a partial derivative. That is @eq:prp-law in other words. Surveyors used it for a century to plan their angles and baselines, much as @sec:prp-design plans the sighting of a tree. Cavendish gave the density of the Earth in 1798 [@cavendish1798]. The constant $G$ that his density implies came into use only late in the nineteenth century. The GUM of 1993 made the law, with its sensitivity coefficients and its covariance terms, the standard method of evaluating an uncertainty [@jcgm2008gum].
:::

## Where it goes

Chapter 7 keeps the covariance terms of @eq:prp-var-linear for inputs that share an error, such as the three heights of the lab that share the eye height and the zero of the inclination. The sign of $c_i c_j$ then decides whether a correlation helps or hurts. Chapter 8 combines the three heights into one value. Chapter 11 propagates whole distributions by simulation, which replaces the second-order rule for the tower and handles any model. Chapter 12 turns to the modern measurements of $G$ and their disagreement. Chapter 13 turns $u_\mathrm{c}$ into a coverage interval.

## Other books

The GUM [@jcgm2008gum] gives the law for independent inputs in its section 5.1.2 and the second-order terms in the note to that section. Its section 5.1.6 gives the rule for products of powers. Its section 5.1.3 gives the sensitivity coefficients, and its section 5.2 the covariance terms of Chapter 7. Taylor [@taylor1997] builds the rules step by step in his Chapter 3 and gives the general formula in its section 3.11. Hughes and Hase [@hughes2010] set the calculus approach beside the approach of one input at a time in their Chapter 4.
