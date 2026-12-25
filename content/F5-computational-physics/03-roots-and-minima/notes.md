---
title: Notes
---

## History

::: note {for=history}
Kepler found his equation while fitting the orbit of Mars to the observations of Tycho Brahe, and he printed it in 1609 [@kepler1609]. Mars has $e = 0.093$, so a few rounds of guessing and correcting gave $E$ to the accuracy of the data. Kepler wrote that he knew no direct way to solve the equation, and he asked the geometers to find one. Over the next three centuries Newton, Lagrange, Bessel and many others gave series, tables and graphical methods for it. None of them gives $E$ in a finite number of the usual functions.
:::

::: note {for=history}
Newton described his method in *De analysi*, written in 1669 and printed in 1711. His example was the cubic $x^3 - 2x - 5 = 0$, whose root is 2.0945515. He did not use the derivative. He wrote $x = 2 + p$, kept only the terms of the cubic that are linear in $p$, and solved for $p$. Then he repeated the step on a new polynomial. Joseph Raphson published a simpler form in 1690 that works on $x$ itself at each step. Thomas Simpson gave the general step with the fluxion, the derivative of today, in 1740. So the name "Newton-Raphson" is fair to Raphson and less so to Simpson.
:::

::: note {for=history}
Theodorus Dekker published the first method that mixes secant steps with bisection and keeps a bracket, in 1969. Richard Brent showed that Dekker's method can take a tiny step many times in a row and become slower than bisection. In his book of 1973 he fixed this with the test on the shrinking bracket and added inverse quadratic interpolation [@brent1973]. The book gives its programs in ALGOL 60. Its root finder and its search for a minimum are the ancestors of the functions in most libraries today.
:::

## Where it goes

The rest of this chapter finds minima with the golden section and with Newton's method on $f'$. It also solves equations from physics: Wien's law, the point L1 of the Sun and the Earth, and the levels of a finite well. Chapter 4 computes derivatives from values of $f$ with no formula for $f'$, which is what the secant slope does with two points. Chapter 5 places the nodes of the Gauss rules at the roots of the Legendre polynomials. Chapter 6 takes implicit steps; for a nonlinear equation each such step is a root to find. Chapter 9 shoots on the energy of a well, which makes each level the root of a function computed by an integrator. It also meets the roots 1.8751 and 4.6941 of the clamped beam of @exr:rts-beam. The convergence of Newton's method is treated as mathematics in math3:C1.

## Other books

Press and his coauthors [@press2007] treat root finding in their Chapter 9. It covers bisection, the secant method, Brent's method and Newton's method, with a short guide to choosing. Newman [@newman2013] treats nonlinear equations in his Chapter 6, with physics examples and short programs in Python. Brent's book [@brent1973] is the source of the safe methods of @sec:rts-secant. It gives proofs of their bounds and prints their programs.
