---
title: Notes
---

## History

::: note {for=history}
Thomas Simpson printed the rule of parabolas through three points in 1743 [@simpson1743]. It appeared in a book of essays on the figure of the Earth and on analysis. Its use in teaching made the rule his. The trapezoid rule is older than the calculus. Both are cases of a family of rules with equal steps, known as the rules of Newton and Cotes.
:::

::: note {for=history}
Carl Friedrich Gauss found in 1814 that a rule with $n$ freely placed points can be exact for polynomials of degree $2n - 1$ [@davis1984]. He reached the nodes through continued fractions. Carl Jacobi later tied them to the Legendre polynomials, as in @sec:qdr-gauss. In 1969 Gene Golub and John Welsch showed that the nodes and weights are the eigenvalues and eigenvectors of a small tridiagonal matrix [@golub1969]. That is how most libraries compute them today.
:::

::: note {for=history}
Werner Romberg proposed his table in 1955, in a short paper in Norway [@davis1984]. It is Richardson's deferred approach to the limit (@sec:drv-richardson) applied to the trapezoid rule. In the 1960s it became a standard routine for integrals on early computers, because each row reuses the values of the row above.
:::

::: note {for=history}
Inertial navigation grew from the guidance of rockets and the navigation of ships and submarines in the 1950s. Its accelerometers and gyroscopes once filled a cabinet. Phones now carry the same three axes on a chip of a few millimetres. Woodman [@woodman2007] derives the drift from an offset and from noise, as in @sec:qdr-twice, and shows how walking navigators reset the velocity at each step.
:::

## Where it goes

Chapter 6 integrates equations of motion, where the integrand depends on the unknown itself. The orders of this chapter return there as the orders of its steps. Chapter 10 meets the trapezoid rule for periodic functions again: the discrete Fourier transform is that rule applied to $f(\theta)e^{-im\theta}$. Chapter 12 integrates over many dimensions by random points, where the rules of this chapter need too many values. The Riemann integral is treated as mathematics in math3:N1, and the rules of this chapter with their errors in math3:C1.

## Other books

Davis and Rabinowitz [@davis1984] is the classic survey of numerical integration, with the history of the rules and the proofs of their errors. Press and his coauthors [@press2007] give practical routines in their Chapter 4, with Romberg's method, Gauss rules and changes of variable for singular integrands. Newman [@newman2013] treats integrals in his Chapter 5, with short programs in Python. Trefethen and Weideman [@trefethen2014] explain why the trapezoid rule converges so fast for periodic functions, with many examples. Trefethen [@trefethen2019] compares Gauss and Clenshaw-Curtis rules in his Chapter 19.
