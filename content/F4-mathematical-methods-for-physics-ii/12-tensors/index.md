---
title: Cartesian tensors
---

Tape two threads to a phone, \qty{6.0}{cm} apart, hang it from a shelf on threads \qty{50}{cm} long, and give it a small twist. It turns back and forth about the upright line midway between the threads. Hang it with its long edge upright, and one swing there and back takes \qty{0.98}{s}. With its short edge upright it takes \qty{2.02}{s}, and lying flat \qty{2.24}{s}. Now hang it by a corner, so that the diagonal of its face is upright (@fig:tns-opening). The diagonal lies between the long and the short edge, $26^\circ$ from the long one, and you might guess a period between the first two, perhaps near their average of \qty{1.50}{s}. It is \qty{1.25}{s}. Why that number, and how could you have found it without hanging the phone?

::: figure fig:tns-opening {fig=f4-12-opening width=1}
A phone of \qty{171}{g}, \qty{147.6}{mm} by \qty{71.6}{mm} by \qty{7.8}{mm}, on two threads \qty{6.0}{cm} apart and \qty{50}{cm} long (drawn shorter), twisting about the upright dashed line. (a) The long edge upright: one swing takes \qty{0.98}{s}. (b) The short edge upright: \qty{2.02}{s}. (c) Lying flat, the thickness upright: \qty{2.24}{s}. (d) Hung by a corner, with the diagonal of the face upright and the threads tied to a light straw: \qty{1.25}{s}. The periods are those of a uniform box of the same size and mass.
:::

On two threads the period goes as the square root of the moment of inertia $I$ about the upright line. For threads of length $\ell$ a distance $d$ apart it is $T = (4\pi/d)\sqrt{I\ell/(mg)}$, and the lab of this chapter shows why. So the four periods are four moments of inertia. Treat the phone as a uniform box. About its long edge, its short edge and its thickness the moments are \qty{7.39e-5}{kg m^2}, \qty{3.11e-4}{kg m^2} and \qty{3.84e-4}{kg m^2}. About the diagonal the moment is not the average of the first two, \qty{1.93e-4}{kg m^2}, but \qty{1.19e-4}{kg m^2}. It comes from a table of nine numbers, the inertia tensor, by one rule that works for every axis. In the axes of the phone's edges six of the nine numbers are zero. In axes that follow the diagonal they are not, and the chapter is about how such a table changes when the axes turn.

The chapter first writes vectors and their products with indices, which makes long identities short (@sec:tns-index). It then turns the axes, finds how the components of a vector and of a table change, and takes the rule for the table as the test of a tensor (@sec:tns-rotations). The inertia tensor links the angular momentum to the spin, and shows why the two need not point the same way (@sec:tns-inertia). The stress tensor gives the force on any plane cut through a loaded body, from a drink can to a bolt (@sec:tns-stress). In a crystal the heat flow and the electric field need not follow the push that drives them, and the tables that link them are tensors too (@sec:tns-media). Three numbers built from a tensor stay the same in every set of axes, and they give the principal values with no angle found first (@sec:tns-invariants). The lab hangs a phone on two threads and tests the turning rule with four periods (@sec:tns-phone-lab). The chapter ends with the mistakes people often make with tensors.

Math 3.0 gives the proofs. Tensors and the algebra behind them are in math3:A2, and the theorem that a symmetric table has three perpendicular axes is in math3:A1. Here each tensor ends in a period, a force or a stress that you can measure.

## Goals

After this chapter you can:

- write vector identities in index notation with $\delta_{ij}$, $\varepsilon_{ijk}$ and the summation convention, and prove them in a few lines;
- change the components of a vector and of a tensor of rank 2 when the axes turn, and test whether a table of numbers is a tensor;
- find the inertia tensor of a body, its principal axes and its moment of inertia about any axis;
- find the force on any plane through a stressed body, and its principal stresses;
- use the conductivity and the permittivity of a crystal, and the numbers of a tensor that do not depend on the axes;
- measure the inertia of a phone on two threads, and check the rule $I_{\hat{n}} = \hat{\mathbf{n}}\cdot\mathsf{I}\,\hat{\mathbf{n}}$.

## Are you ready?

This chapter builds on five tools of F3. Try the questions. If an answer is wrong, read the part of F3 that the question names.

::: check chk:tns-ready
1. Find $(2, 1, 0)\times(0, 1, 3)$, and check that the answer is perpendicular to both vectors. (F3, Chapter 1, The cross product)
2. Turn the vector $(1, 0)$ by $30^\circ$ with the matrix of a rotation, and check that its length stays 1. (F3, Chapter 10, Matrices as maps)
3. Find the eigenvalues and the eigenvectors of $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. At what angle are the eigenvectors? (F3, Chapter 11, Symmetric matrices)
4. Find the curl of the flow $\mathbf{v} = (-\omega y, \omega x, 0)$ of water that turns as a rigid body. (F3, Chapter 6, Turning)
5. A thin rod of mass $m$ and length $a$ turns about a line through its centre at right angles to it. What is its moment of inertia? What is it for a rectangular plate $a$ by $b$ about the line through its centre parallel to the side $b$? (F3, Chapter 11, Molecules and rigid bodies)
:::

## Predict

Before you read on, write down your answer to this question about @fig:tns-predict. A wooden cube \qty{5.0}{cm} on a side hangs on the threads of @fig:tns-opening. In turn, the line through the centres of two opposite faces, the diagonal of a face and the diagonal from one corner to the opposite corner are upright. About which of the three lines does the cube twist most slowly? @exr:tns-predict-check answers it with numbers.

::: figure fig:tns-predict {fig=f4-12-predict width=0.8}
A wooden cube \qty{5.0}{cm} on a side on two threads, with three lines through its centre that can be made upright (dashed). (a) The line through the centres of two opposite faces. (b) The diagonal of a face. (c) The diagonal from a corner to the opposite corner.
:::
