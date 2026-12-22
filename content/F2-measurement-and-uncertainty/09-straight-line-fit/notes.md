---
title: Notes
---

## History

::: note {for=history}
Adrien-Marie Legendre published the method of least squares in 1805, in an appendix to a book on the orbits of comets. He gave it as a rule that fits many equations with fewer unknowns, and he named it. Carl Friedrich Gauss published it in 1809, in his work on the motion of the planets. He claimed that he had used it since 1795, and the two men disputed the credit. Gauss also gave the method a reason: it gives the most probable values when the errors follow the normal distribution. Laplace soon gave a second reason, which needs only many small independent errors. Within twenty years astronomers and surveyors used least squares everywhere. Stigler tells the story in full [@stigler1986].
:::

## Where it goes

Chapter 10 turns the $\chi^2$ of a fit into a test of goodness of fit, with its distribution and its probability. It also makes the residual plot a tool. It also fits curves that cannot be made into lines, where the normal equations have no closed form and a program searches for the minimum. With more than two parameters, $u(A, B)$ grows into a covariance matrix, which math3:A1, Chapters 10 and 11, write as a projection. Volume Q1 uses the line of @sec:lsq-millikan for Planck's constant. CODATA finds the constants of physics by one large weighted least-squares fit of all the measurements at once.

## Other books

Taylor [@taylor1997] fits a straight line in his Chapter 8, with the uncertainties of the slope and the intercept. Hughes and Hase [@hughes2010] fit lines and plot residuals in their Chapter 5, and treat the error matrix in their Chapter 7. Orear [@orear1982] gives the effective variance for points with errors in both $x$ and $y$. The GUM [@jcgm2008gum] treats a calibration line in its Annex H.3.
