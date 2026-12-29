---
title: Notes
---

## History

::: note {for=history}
Douglas Hartree computed the levels of atoms in 1928, two years after Schrödinger published his equation [@hartree1928]. He integrated the radial Schrödinger equation step by step, outward from the nucleus and inward from far away, and changed the energy until the two pieces joined smoothly. It was shooting on the energy, done with a desk calculator. The growing solution that @sec:bvp-shooting meets in the harmonic well is the reason he shot from both ends.
:::

::: note {for=history}
Charles Sturm studied equations of the form $(p y')' + (\lambda w - q)y = 0$ in a memoir of 1836 [@sturm1836]. He showed that the zeros of a solution move toward the start as $\lambda$ grows, so that mode $k$, counted from 0, has $k$ zeros inside. The count of sign changes of the eigenvectors in @sec:bvp-eigen is the same fact on a grid. A few years earlier he had counted the real roots of a polynomial with a sequence of polynomials, and Sturm sequences still carry his name in the bisection of tridiagonal matrices.
:::

::: note {for=history}
James Joseph Sylvester proved in 1852 that a quadratic form, however it is written as a sum of squares, always has the same number of positive and of negative squares [@sylvester1852]. He called this its inertia. Wallace Givens turned it into an algorithm in 1954 [@givens1954]. He brought a symmetric matrix to tridiagonal form by rotations, and then found any eigenvalue by bisection on the count. Barth, Martin and Wilkinson published the method with its error analysis in 1967 [@barth1967], and LAPACK still offers it.
:::

::: note {for=history}
The elimination for tridiagonal systems is often called the Thomas algorithm, after a report of Llewellyn Thomas of 1949 on difference equations over a network [@thomas1949]. The idea is simple enough to have been found more than once, and it is often traced to earlier work.
:::

::: note {for=history}
The clamped beam is one of the oldest eigenvalue problems. Daniel Bernoulli sent Euler the problem of an elastic ribbon fastened at one end in a wall, and Euler solved it in a paper of 1740. He treated it again in an appendix on elastic curves to his book of 1744 on the calculus of variations [@euler1744], which Oldfather, Ellis and Brown translated into English in 1933 [@oldfather1933]. There Euler found the first root of what is now $\cos b\cosh b = -1$ as 1.8751040813, and the second as 4.6940910795, both by hand and both correct to seven decimals. He drew the musical consequences himself: "a ribbon twice as long will give forth a tone two octaves lower", while a string twice as long sounds only one octave lower, and the second tone lies above the first "as 1 to 6.266891", about two octaves plus a fifth plus a half tone.
:::

::: note {for=teachers}
The three problems of this chapter can be checked against formulas: the catenary, the cooling of the pin, and the levels of the box and of the harmonic well. A class can first see each program agree to many digits, then change the problem a little, with a tip that loses heat in @exr:bvp-fin-tip or a field across the well, where the formula is gone and the program is not.
:::

::: note {for=teachers}
The rise of the error of the pin beyond $n = 5000$ surprises students who have learned that a finer grid is always better. @exr:bvp-fin-march shows that the loss of digits comes from the way the rows are written, not from the problem, and it is worth working through in class. Lienhard and Lienhard treat fins in detail, with the heat they carry and how to choose their shape [@lienhard2024].
:::

::: note {for=teachers}
The ruler lab needs nothing but a ruler, a table and a phone, and it shows a habit that matters in every lab: a model with one more parameter, here the clamp offset $\delta$, is tested by the pattern of the misses, not only by their size. Students who first fit $f = K/L^2$ see the misses run from negative at short lengths to positive at long ones, and @exr:bvp-ruler-origin asks them to read that trend. If a class has several rulers, compare a steel one 1 mm thick with an acrylic one 3 mm thick. The acrylic is three times thicker, but its $\sqrt{E/\rho}$ is only a third as large, so @eq:bvp-beam-f gives nearly the same $K$, about 0.79 Hz m$^2$, for both. The class can predict that and test it.
:::

## Where it goes

Chapter 11 on partial differential equations puts the second difference of @sec:bvp-differences in two dimensions, where the tridiagonal matrix becomes a sparse one. Volume F4 treats Sturm-Liouville problems and the count of zeros of their modes, and Volume Q2 the levels of wells in quantum mechanics.

## Other books

Newman [@newman2013] treats shooting and the method of relaxation in his Chapter 8, with the levels of a quantum well among the examples. Press and coworkers [@press2007] give programs for shooting from both ends and for relaxation in their chapter on two-point boundary-value problems. Golub and Van Loan [@golub2013] describe bisection by Sturm sequences, with other methods for tridiagonal eigenvalue problems, in their Chapter 8. Fletcher and Rossing [@fletcher1998] give the bending modes of bars with clamped and free ends in their Chapter 2, with the ratios of their tones.
