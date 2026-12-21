---
title: Notes
---

## History

::: note {for=history}
Archimedes found the area of a slice of a parabola, about 250 BC, by filling it with triangles whose areas add to a series, and the volume of a ball by cutting it into thin slices and balancing them on a lever against a cylinder and a cone. That is the idea of the element of @sec:itg-elements, two thousand years early. Newton in the 1660s and Leibniz in the 1670s found, each on his own, that the area under a curve and the slope of a curve undo each other, the fundamental theorem of @sec:itg-sums. Leibniz gave the notation: the long S of a sum, written first in a manuscript of 1675, and the $\mathrm{d}x$ of a small step. Riemann gave the definition by the limit of sums in 1854, and later work widened it; Edwards tells this story [@edwards1979]. The Gaussian integral appears in de Moivre's work on games of chance in 1733 and in Laplace's, and Gauss used the normal distribution for the errors of astronomical observations in 1809 [@stigler1986]. In 1860 Maxwell found the distribution of the speeds of molecules [@maxwell1860], from the assumption that the three components of the velocity are independent and that the distribution depends only on the speed: the argument of @sec:itg-gaussian. Simpson's rule appears in Thomas Simpson's book of 1743 [@simpson1743].
:::

## Where it goes

Every chapter after this one uses integrals. Chapter 4 cuts bodies into small boxes, rings and shells, and turns the element of a rod into the element of a plate and of a ball; it finds the moments of inertia of a disc and of the Earth, and it gives the double integral that @sec:itg-gaussian borrowed. Chapter 7 sums the work of a force along a curved path and the flux of a field through a surface, both with the elements of this chapter. Chapter 8 links those integrals to the derivatives of the field. Chapter 12 solves the equation of cooling and of decay by integrating both sides, and Chapter 14 finds the coefficients of a Fourier series as integrals over one period. Outside this volume, M1 uses the work of a changing force and the escape speed, E1 sums the fields of charged lines, rings and discs, and a course in thermal physics starts from the Maxwell distribution. F5 returns to the rules of @sec:itg-numerical, with steps that adapt to the curve and with Gaussian quadrature, which picks the points of the sum as well as the weights.

## Integrals by sampling

The rules of @sec:itg-numerical place the points of the sum on a grid. A second way places them at random. Pick $N$ random points in the interval, and take the mean of $f$ at these points times the width: by @eq:itg-mean this tends to the integral. The error falls only as $1/\sqrt{N}$, much more slowly than with the trapezoid rule on one variable. But it falls at the same rate in any number of variables, while a grid with 10 points along each of 10 variables needs $10^{10}$ points. So physicists use random sampling, the Monte Carlo method, for integrals over many variables, as the positions of all the atoms of a liquid. The same sampling gives the area of a circle from random points in a square, and the value of $\pi$ to two digits from a few thousand points.

## Other books

Boas [@boas2006, Chapter 5] uses integrals for masses, centres of mass and moments of inertia, and [@boas2006, Chapter 11] gives the gamma function and the error function, with many problems. Feynman, Leighton and Sands [@feynman1963, Chapter 40] derive the distribution of the speeds of molecules. Maxwell's paper of 1860 [@maxwell1860] is short and clear, and its first propositions need no more than this chapter. The U.S. Standard Atmosphere [@ussa1976] gives the formulas behind the data set of @ex:itg-air-column, and the CODATA values of the constants are in Mohr and colleagues [@mohr2025].
