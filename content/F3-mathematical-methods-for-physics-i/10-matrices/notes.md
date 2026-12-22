---
title: Notes
---

## History

::: note {for=history}
Elimination is old. The Chinese book *The Nine Chapters on the Mathematical Art*, from about two thousand years ago, solves systems of three equations on a counting board, column by column, in the order of @sec:mtx-elimination. In 1750 Gabriel Cramer printed his rule for the unknowns as ratios of determinants, in a book on curves. In 1805 Adrien-Marie Legendre gave the method of least squares to fit the orbits of comets. Carl Friedrich Gauss wrote in 1809 that he had used it since 1795. In 1810 he solved the normal equations for the orbit of the asteroid Pallas by the elimination that now carries his name. In 1845 Gustav Kirchhoff, then a student of 21 in Königsberg, stated the two rules of a circuit [@kirchhoff1845]. James Joseph Sylvester named the matrix in 1850, and Arthur Cayley gave the product of matrices in 1858. In 1948 Alan Turing studied the rounding errors of elimination on the first computers, and he named the condition number. In 1958 Charles David Keeling began to measure carbon dioxide at Mauna Loa, and the record of @sec:mtx-structures starts with his work [@keeling1976].
:::

## Where it goes

Chapter 11 asks which vectors a matrix only stretches, $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$. These are the eigenvectors, and they give the natural motions of coupled masses and of a tower. The stretch factors of @sec:mtx-ill-conditioned come from the eigenvalues of $\mathsf{A}^\mathsf{T}\mathsf{A}$, and for a symmetric matrix from those of $\mathsf{A}$. The lab of Chapter 13 fits a model to the voltage of a circuit by least squares, as in @sec:mtx-structures. Outside this volume, E1 uses the loop rule for circuits with many loops, and a course in mechanics uses rotation matrices for a rigid body.

## How a computer solves a large circuit

A program that designs a chip solves the circuit before anyone builds it. The program SPICE, written at Berkeley in the early 1970s, set the method that most such programs still use. It writes one equation for each junction, with the potentials as the unknowns, and gets a matrix with millions of rows. Nearly all the entries are zero, because each junction joins only a few parts. The program stores only the entries that are not zero, and it chooses the order of the elimination so that few new entries appear. A diode or a transistor makes the equations nonlinear. The program then guesses the potentials, writes the linear system of the small changes, solves it, and repeats until the changes are small.

## Other books

Strang [@strang2016] teaches linear algebra from the columns of a matrix, as in @sec:mtx-matrices, with many examples from networks and fits. Boas [@boas2006, Chapter 3] and Riley, Hobson and Bence [@riley2006, Chapter 8] give matrices, determinants and linear systems for the physical sciences, with many problems. Trefethen and Bau [@trefethen1997] explain how a computer solves a linear system, with pivoting and the condition number in detail. Horowitz and Hill [@horowitz2015, Chapter 1] treat networks of resistors from the side of the lab. The record of carbon dioxide of @sec:mtx-structures is from the Global Monitoring Laboratory of NOAA [@noaagml2026].
