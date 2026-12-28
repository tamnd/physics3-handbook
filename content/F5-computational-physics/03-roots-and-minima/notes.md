---
title: Notes
---

## History

::: note {for=history}
Kepler found his equation while fitting the orbit of Mars to the observations of Tycho Brahe, and he printed it in 1609 [@kepler1609]. Mars has $e = 0.093$, so a few rounds of guessing and correcting gave $E$ to the accuracy of the data. Kepler wrote that he knew no direct way to solve the equation, and he asked the geometers to find one. Over the next three centuries Newton, Lagrange, Bessel and many others gave series, tables and graphical methods for it. None of them gives $E$ in a finite number of the usual functions.
:::

::: note {for=history}
Newton described his method in *De analysi*, a tract that probably dates from 1669 [@ypma1995]. It went round in copies. The first printed account was in a book of John Wallis of 1685, and the tract itself was printed in 1711. Newton's example was the cubic $x^3 - 2x - 5 = 0$, whose root is 2.0945515. He used no calculus. He wrote $x = 2 + p$, kept only the terms of the cubic that are linear in $p$, and found $p = 0.1$. Then he wrote $p = 0.1 + q$ in the new cubic for $p$ and repeated the step. In the second and third editions of the *Principia*, of 1713 and 1726, he used the step over and over on Kepler's equation. That was its first iterative use on an equation that is not a polynomial.
:::

::: note {for=history}
Joseph Raphson published a simpler form in 1690. He took each correction from the original cubic at the newest estimate, as @eq:rts-newton does. Thomas Simpson in 1740 gave the step with fluxions, the derivatives of today. His rule worked for equations that are not polynomials and for systems of two equations. Ypma [@ypma1995] suggests that "Newton-Raphson-Simpson" would be a name nearer to the facts.
:::

::: note {for=history}
Several programs of the 1960s combined bisection with steps along the secant line. Brent [@brent1971] names versions by van Wijngaarden, Zonneveld and Dijkstra (1963), Wilkinson (1967), Peters and Wilkinson (1969) and Dekker (1969). On some functions Dekker's version shrinks the bracket by tiny steps only. Brent built such a function for a bracket of length 1 and the tolerance $2\delta$ with $\delta = 10^{-12}$. There Dekker's version needs about $10^{12}$ evaluations. Brent's rule of 1971 forces a bisection at least once in every $2\log_2(w/\delta)$ steps, for a bracket of length $w$. With it the method needs at most about $(\log_2(w/\delta))^2$ evaluations, 1600 in that example. He also added inverse quadratic interpolation, which saves about half an evaluation per root on average. The paper gives its programs in ALGOL 60. His book of 1973 [@brent1973] treats these methods at length, with a method of the same kind for a minimum.
:::

::: note {for=history}
Wien showed in 1893, from thermodynamics, that the peak of the spectrum of a black body moves as $1/T$ [@wien1893]. Thermodynamics could not fix the constant. Lummer and Wien proposed a closed cavity with a small hole as a black body for measurements [@lummer1895]. Planck's law of 1900 [@planck1900b] fixed the shape of the spectrum, and with it the peak at $x = 4.965114$. In 1901 Planck turned the measured constants of the spectrum into the first values of $h$ and $k$ [@planck1901]. Since 2019 the direction is reversed: $h$ and $k$ are fixed [@bipm2019], and $b$ follows from them and from the root of @eq:rts-wien.
:::

## Where it goes

Chapter 4 computes derivatives from values of $f$ with no formula for $f'$, which is what the secant slope does with two points. Chapter 5 places the nodes of the Gauss rules at the roots of the Legendre polynomials. Chapter 6 takes implicit steps; for a nonlinear equation each such step is a root to find. Chapter 9 shoots on the energy of a well, which makes each level the root of a function computed by an integrator. It also meets the roots 1.8751 and 4.6941 of the clamped beam of @exr:rts-beam. Chapter 8 fits by least squares, which finds the minimum of a sum of squares. Chapter 14 starts its runs of argon from the Lennard-Jones pair of @sec:rts-minima. The convergence of Newton's method is treated as mathematics in math3:C1.

## Other books

Press and his coauthors [@press2007] treat root finding in their Chapter 9. It covers bisection, the secant method, Brent's method and Newton's method, with a short guide to choosing. Their Chapter 10 treats minima, from the golden section and Brent's method in one variable to methods in many. Newman [@newman2013] treats nonlinear equations in his Chapter 6, with physics examples and short programs in Python. Brent's paper [@brent1971] and book [@brent1973] are the sources of the safe methods of @sec:rts-secant. Ypma [@ypma1995] tells the history of Newton's method from the original texts.
