---
title: Notes
---

## History

::: note {for=history}
The eigenvalue problem came from mechanics and astronomy. In the 1750s Leonhard Euler found the principal axes of a rigid body, and Joseph-Louis Lagrange wrote the small vibrations of a system of masses as a set of linear equations. Pierre-Simon Laplace and Lagrange used the same equations for the slow changes of the orbits of the planets, and they needed the roots of a characteristic equation to be real, or the orbits would not be stable. In 1829 Augustin-Louis Cauchy proved that the roots are real for any symmetric matrix, for the axes of a surface of second degree, and he saw that the same theorem settles the questions of mechanics and astronomy [@hawkins1975]. In 1846 Carl Gustav Jacobi gave the method of turning the matrix step by step until it is diagonal, to solve the equations of the slow changes of the orbits by numbers [@jacobi1846]. Lord Rayleigh's *Theory of Sound* of 1877 treated the modes of strings, bars and plates, with his quotient [@rayleigh1877]. The German word "eigen" came in with David Hilbert's work on integral equations in 1904. Gerhard Herzberg collected the vibrations of molecules in 1945 [@herzberg1945], and the wave numbers of CO$_2$ in @sec:eig-molecules are his.
:::

## Why the eigenvalues are real

@sec:eig-symmetric proved that the eigenvalues of a symmetric 2 by 2 matrix are real. For any size, let $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, where $\lambda$ and $\mathbf{v}$ may be complex, and let $\bar{\mathbf{v}}$ be the column of the complex conjugates. Then $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v} = \lambda\,\bar{\mathbf{v}}^\mathsf{T}\mathbf{v}$. The number $\bar{\mathbf{v}}^\mathsf{T}\mathbf{v} = |v_1|^2 + \dots + |v_n|^2$ is real and positive. The number $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v}$ is real too, because it equals its own conjugate when $\mathsf{A}$ is real and symmetric. So $\lambda$ is a ratio of two real numbers. The proof in full, with the spectral theorem, is in math3:A1, Chapter 12.

## Where it goes

Chapter 13 solves the equation of one oscillator with damping and a drive. Each mode of this chapter is such an oscillator, so a tower shaken at its base answers most near its mode frequencies. In Chapter 14 a sum of sines builds any periodic signal, as a sum of modes builds any motion here. The lab of the next pages measures the modes of the tower of @sec:eig-tower. Outside this volume, the energy levels of a quantum system are the eigenvalues of a matrix, and the states are its eigenvectors. Engineers find the modes of a building, a bridge or a car body with the same method, with thousands of floors and springs.

## How a computer finds eigenvalues

A program never forms the characteristic polynomial of a large matrix, because the roots of a polynomial change a great deal when its coefficients are rounded. Jacobi's method turns the matrix by one plane rotation after another, each one setting one entry off the diagonal to zero. The program `sims/M2/chain` and the package `examples/F3/towermodes` use it, and it suits small matrices. Large symmetric matrices are first turned into a matrix with three diagonals, and then the QR algorithm of the 1960s takes it to a diagonal. For the huge sparse matrices of a building or a molecule, a program finds only the lowest few modes, with methods that need only the products $\mathsf{K}\mathbf{x}$.

## Other books

Strang [@strang2016, Chapter 6] teaches eigenvalues with many pictures and with the differential equations they solve. Boas [@boas2006, Chapter 3] and Riley, Hobson and Bence [@riley2006, Chapter 8] give eigenvalues, diagonalization and normal modes for the physical sciences, with many problems. French [@french1971waves] treats coupled oscillators and normal modes with measured examples. Trefethen and Bau [@trefethen1997] explain how a computer finds eigenvalues. The vibrations of CO$_2$ are from the Computational Chemistry Comparison and Benchmark Database of NIST [@cccbdb2022].
