---
title: Notes
---

## History

::: note {for=history}
Douglas Hartree computed the levels of atoms in 1928, two years after Schrödinger published his equation [@hartree1928]. He integrated the radial Schrödinger equation step by step, outward from the nucleus and inward from far away, and changed the energy until the two pieces joined smoothly. It was shooting on the energy, done with a desk calculator. The growing solution that @sec:bvp-shooting meets in the harmonic well is the reason he shot from both ends.
:::

::: note {for=history}
Charles Sturm studied equations of the form $(p y')' + (\lambda w - q)y = 0$ in a memoir of 1836 [@sturm1836]. He showed that the zeros of a solution move toward the start as $\lambda$ grows, so that the $k$-th mode has $k$ zeros inside. The count of sign changes of the eigenvectors in @sec:bvp-eigen is the same fact on a grid. A few years earlier he had counted the real roots of a polynomial with a sequence of polynomials, and Sturm sequences still carry his name in the bisection of tridiagonal matrices.
:::

::: note {for=history}
James Joseph Sylvester proved in 1852 that a quadratic form, however it is written as a sum of squares, always has the same number of positive and of negative squares [@sylvester1852]. He called this its inertia. Wallace Givens turned it into an algorithm in 1954 [@givens1954]. He brought a symmetric matrix to tridiagonal form by rotations, and then found any eigenvalue by bisection on the count. Barth, Martin and Wilkinson published the method with its error analysis in 1967 [@barth1967], and LAPACK still offers it.
:::

::: note {for=history}
The elimination for tridiagonal systems is often called the Thomas algorithm, after a report of Llewellyn Thomas of 1949 on difference equations over a network [@thomas1949]. The idea is simple enough to have been found more than once, and it is often traced to earlier work.
:::

::: note {for=teachers}
The three problems of this chapter can be checked against formulas: the catenary, the cooling of the pin, and the levels of the box and of the harmonic well. A class can first see each program agree to many digits, then change the problem a little, with a tip that loses heat in @exr:bvp-fin-tip or a field across the well, where the formula is gone and the program is not.
:::

::: note {for=teachers}
The rise of the error of the pin beyond $n = 5000$ surprises students who have learned that a finer grid is always better. @exr:bvp-fin-march shows that the loss of digits comes from the way the rows are written, not from the problem, and it is worth working through in class. Lienhard and Lienhard treat fins in detail, with the heat they carry and how to choose their shape [@lienhard2024].
:::

## Where it goes

The second part of this chapter checks the grid on the finite square well and the harmonic well, with the jumps of the potential at the walls, and goes on to a quartic well. It then finds the modes of a vibrating beam and measures the tones of a ruler. Chapter 11 on partial differential equations puts the second difference of @sec:bvp-differences in two dimensions, where the tridiagonal matrix becomes a sparse one. Volume F4 treats Sturm-Liouville problems and the count of zeros of their modes, and Volume Q2 the levels of wells in quantum mechanics.

## Other books

Newman [@newman2013] treats shooting and the method of relaxation in his Chapter 8, with the levels of a quantum well among the examples. Press and coworkers [@press2007] give programs for shooting from both ends and for relaxation in their chapter on two-point boundary-value problems. Golub and Van Loan [@golub2013] describe bisection by Sturm sequences, with other methods for tridiagonal eigenvalue problems, in their Chapter 8.
