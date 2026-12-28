---
title: Notes
---

## History

::: note {for=history}
Gauss published least squares in 1809, in a book on the orbits of planets and comets [@stigler1986]. An orbit depends on its elements in a nonlinear way. So he corrected a rough orbit by small changes of its elements, with the model replaced by its tangent, which is the step of @sec:nlf-gauss-newton. For more than a century astronomers and surveyors fitted their models by such corrections, worked by hand.
:::

::: note {for=history}
Kenneth Levenberg worked at the Frankford Arsenal, a weapons laboratory of the US Army. In 1944 he noted that the step of Gauss-Newton can raise the sum of squares, and proposed to damp it by a term added to the diagonal [@levenberg1944]. Donald Marquardt, a statistician at DuPont, came to the same idea in 1963 and scaled the term by the diagonal itself, so that the step does not depend on the units [@marquardt1963]. He also gave the rule of raising and lowering the damping by a factor of ten. The method now runs inside most fitting programs.
:::

::: note {for=history}
NIST collected test problems for statistical software, the Statistical Reference Datasets [@nist-strd-nonlinear]. The certified values of the nonlinear problems were computed in 128-bit arithmetic, confirmed by at least two different programs, and printed to 11 digits. Some problems are real measurements, such as Eckerle4; others were built to be hard. Fitting programs are still judged by how many digits they reach from each start.
:::

::: note {for=history}
In 1981 Jorge Moré, Burton Garbow and Kenneth Hillstrom, at Argonne National Laboratory, gathered test functions for programs that minimise [@more1981]. Some came from real fits, such as the data of Kowalik and Osborne that NIST keeps as MGH09. Others had long curved valleys on purpose, like the valley of Rosenbrock. They gave each function fixed starts, so that anyone could compare programs on the same problems.
:::

## Where it goes

Chapter 7 compares models by the change of the chi-square. Chapter 8 turns the curvature of this chapter into the profile likelihood, for parameters that the question does not ask about.

The convergence of Gauss-Newton and Levenberg-Marquardt, and trust regions that choose the step by its length, are treated as mathematics in math3:C5. Newton's method, from which Gauss-Newton comes, is treated in math3:C1.

## Other books

Press and his coauthors [@press2007] give the method of Levenberg and Marquardt in a few pages, with code close to that of this chapter. Cowan [@cowan1998] derives the covariance of least-squares estimates from the curvature of the likelihood. Hughes and Hase [@hughes2010] fit nonlinear models to laboratory data and show how to read the residuals. Staacks and his coauthors [@staacks2018] describe phyphox and the experiments it runs on a phone, among them the spectrum of a sound.
