---
title: The electric field
---

::: figure fig:efl-opening {fig=e1-02-opening width=1 interactive=fieldlines-map}
The field lines of a charge $+2q$ and a charge $-q$, computed from Coulomb's law. Twenty-four lines leave $+2q$. Twelve of them end on $-q$, and the other twelve go out to large distances, so that from far away the pair looks like one charge $+q$. To the right of $-q$, at the open circle, the field is zero. The dashed grey curve through this point divides the lines that end on $-q$ from the lines that go away. Each arrow shows the direction of the force on a small positive charge at that place.
:::

A child puts a hand on the metal dome of a charged generator in a science museum, and her hair stands up and spreads out. Nothing touches the hair, but each hair feels a force. A charged balloon pulls on small pieces of paper a few centimetres away, and a thundercloud pulls on charges in the ground a kilometre below. In Chapter 1, Coulomb's law gave the size and the direction of the force between two charges. It did not say how a charge here can push a charge there across empty space, or how fast the push arrives when one charge moves.

This chapter gives the answer of modern physics. Each charge changes the space round it: it makes an electric field there. A second charge feels the field at its own place, and only there. @fig:efl-opening is a map of the field of two charges. The lines start on the positive charge. They end on the negative charge or go far away, they never cross, and where they are close together the field is strong. You can compute the map from Coulomb's law, and you can read from it which way the force on a small charge points and where the field is zero.

At first the field is a way to organize the computation of forces. Later in the chapter it gets a life of its own: when a charge moves, the change of its field travels out at the speed of light. So for a short time the field at a distant point still shows the old place of the charge. In Chapter 13 these travelling changes of the field are light.

## Goals

After this chapter you can:

- define the electric field as the force per unit test charge, and compute the field of a set of point charges by superposition;
- draw and read field-line maps, and use the density of the lines as a picture of the strength of the field;
- compute the field of a dipole by superposition and the fields of a line, a ring, a disc and a plane by integration, and check each result in its limits;
- compute the motion of a charge in a uniform field, and the torque and the energy of a dipole in a field;
- use the field at which air breaks down to estimate the charge that makes a spark from a door handle;
- measure how the field of a charged balloon falls with the distance, with a meter made from a soda can.

## Are you ready?

::: check chk:efl-ready
1. Two small spheres \qty{10}{cm} apart each carry $+\qty{3.0}{nC}$. Find the size of the force between them, and say if it pulls them together or pushes them apart. If you are not sure, read Chapter 1 again.
2. Add the vectors $(3, 0)$ and $(0, 4)$. Give the length of the sum and its angle with the $x$ axis.
3. Find $\int_0^1 x\,(x^2 + 1)^{-3/2}\,\mathrm{d}x$ with the substitution $u = x^2 + 1$. math3:N1, Chapters 10 to 12, cover integrals and substitution.
4. Expand $(1 + x)^{-2}$ to first order in a small $x$, and compare the result with the exact value at $x = 0.01$. math3:N1, Chapter 9, covers Taylor expansions.
:::

The answers are in the solutions at the end of the chapter.

## Predict

::: figure fig:efl-predict {fig=e1-02-predict width=0.8}
A charge $+q$ and a charge $-q$, \qty{10}{cm} apart. The point M is midway between them, and the point P is \qty{5}{cm} above M.
:::

@fig:efl-predict shows a charge $+q$ and a charge $-q$ of the same size. Write down your answers before you read on. Is the field at the midpoint M zero, because the two charges have the same size? If it is not zero, which way does it point? Which way does the field point at P, above M? @ex:efl-midway answers the question for M, and @sec:efl-dipole answers it for P.
