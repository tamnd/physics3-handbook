---
title: Eigenvalues
---

::: figure fig:eig-opening {fig=f3-11-opening width=1 interactive=tower-modes}
A tower of three floors of plasticine on two ruler columns, \qty{0.200}{kg} on each floor, with each storey \qty{800}{N/m} stiff to a sideways push. (a) A push on the lowest floor sets the top floor moving in a mess, a sum of three motions. (b) The three motions, the modes of the tower, each with its shape and its frequency: \qty{4.48}{Hz}, \qty{12.55}{Hz} and \qty{18.14}{Hz}. In each mode all floors move at one frequency, with the sizes that the shape gives.
:::

Push a tower of rulers at its base and let go. The top floor shakes in a mess, with no single period, as in @fig:eig-opening (a). Film it, and the mess looks different each time you push. Yet the tower has a few clean motions. In each of them every floor swings at the same frequency, and one floor always moves the same number of times as far as another. The mess is a sum of these motions. How do you find the clean ones inside it?

They are hidden in a matrix. The tower obeys $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, where $\mathbf{x}$ lists the sideways shifts of the floors, $\mathsf{M}$ holds the masses and $\mathsf{K}$ the stiffnesses. When all floors have the same mass, a clean motion is a shape $\mathbf{a}$ that the matrix $\mathsf{K}$ does not turn: $\mathsf{K}\mathbf{a}$ points along $\mathbf{a}$. Such a direction is an eigenvector of the matrix, and the factor by which the matrix stretches it is an eigenvalue. The eigenvalues give the frequencies, and the eigenvectors give the shapes of the modes.

You met the modes of two blocks and of a chain in M2, Chapters 4 and 5. Here you learn the method behind them. You will find the eigenvalues and eigenvectors of small matrices and check them. You will also see why a symmetric matrix always has real eigenvalues, with eigenvectors at right angles. The same method then works for a tower, for a molecule of carbon dioxide and for a flat plate that turns. Math 3.0 gives the proofs in math3:A1, Chapters 8 and 12.

## Goals

After this chapter you can:

- find the eigenvalues and eigenvectors of a 2 by 2 and a 3 by 3 matrix, by hand and by computer;
- write the motion of coupled oscillators as $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, and find their normal modes as eigenvectors;
- diagonalize a symmetric matrix, and write any motion as a sum of modes;
- check eigenvalues with the trace and the determinant, and find the principal axes of a body;
- measure the three mode frequencies of a tower of rulers on phone video and compare them with the eigenvalues, in the lab at the end of the chapter.

## Are you ready?

This chapter uses matrices as maps, the determinant and the transpose (Chapter 10), and the simple harmonic oscillator (M2, Chapter 1). If you miss a question, read the part that it names.

::: check chk:eig-ready
1. Find $\mathsf{A}\mathbf{x}$ for $\mathsf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $\mathbf{x} = (1, -1)$. (Chapter 10, matrices as maps)
2. Find the determinant of $\begin{pmatrix} 3 - \lambda & 2 \\ 2 & -\lambda \end{pmatrix}$ as a polynomial in $\lambda$. (Chapter 10, the determinant)
3. Find the transpose of $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, and the dot product of $(1, 2)$ and $(2, -1)$. (Chapter 10, the transpose)
4. A mass of \qty{0.50}{kg} hangs on a spring of \qty{20}{N/m}. Find its angular frequency and its period. (M2, Chapter 1)
5. Show that $x = A\cos(\omega t)$ solves $m\ddot{x} = -kx$ when $\omega^2 = k/m$. (M2, Chapter 1)
:::

## Predict

::: figure fig:eig-predict {fig=f3-11-predict width=1}
Two equal carts joined to each other and to two walls by three equal springs, started in three ways from rest. (A) Both carts pulled \qty{1}{cm} to the right. (B) The left cart pulled \qty{1}{cm} to the left and the right cart \qty{1}{cm} to the right. (C) The left cart pulled \qty{1}{cm} to the right, the right cart held at its rest place.
:::

Before you read on, write down your answers to these questions about @fig:eig-predict. In which of the three starts do the two carts move with one frequency for all time, keeping the shape of the start? In which start is the motion faster, A or B? In C, what does the right cart do a while after the release? @sec:eig-two-masses gives the answers.
