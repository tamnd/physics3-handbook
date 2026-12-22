---
title: Matrices and linear systems
---

::: figure fig:mtx-opening {fig=f3-10-opening width=1 interactive=circuit-solver}
A network of eight resistors and a battery of \qty{9.0}{V}, with five loops. (a) The circuit diagram. The resistances are in kΩ, and each loop has its loop current $I_1$ to $I_5$ (accent arrows). (b) The size of the current in each resistor, from the solution of the system of five equations. The current in $R_8$ is less than \qty{0.2}{mA}.
:::

You build the network of @fig:mtx-opening on a breadboard: eight resistors, one battery and many wires. A multimeter can measure each current, but first you want to know what it will read. You cannot take the resistors one by one, because the current in each depends on all the others. So how do you find every current at once, without getting lost?

Each loop gives a linear equation: a sum of the unknown currents, each times a resistance, equals a voltage. Five loops give five such equations with five unknowns. Systems of this kind come up all through physics: in the forces of the bars of a bridge, or in the best straight line through a set of data points. This chapter writes such a system in one line, $\mathsf{A}\mathbf{x} = \mathbf{b}$, and solves it.

The array $\mathsf{A}$ of the numbers in front of the unknowns is a matrix. You solve the system by elimination, by hand for three unknowns and with a computer program for more. A matrix also does something to a vector: it turns, stretches or flattens it. The determinant of the matrix tells how much areas and volumes change on the way. It is zero when the system has no single answer. A rotation is a matrix that changes no length at all. At the end you see why some systems are fragile, so that a small error in the data becomes a large error in the answer.

Math 3.0 gives the proofs. Linear systems and elimination are in math3:A1, Chapter 2, matrices in Chapter 3, linear maps in Chapter 6, determinants in Chapter 7 and least squares in Chapter 11. Here each system comes from a circuit, a structure or a set of data. In the lab you build the network of the opening, measure it with a multimeter, and compare the currents with the solution of its system.

## Goals

After this chapter you can:

- write a linear problem of physics, such as a circuit, a structure or a fit, as $\mathsf{A}\mathbf{x} = \mathbf{b}$;
- solve a linear system by elimination, by hand for three unknowns and by a computer program for more, and check the answer by putting it back;
- multiply matrices, and use a matrix to turn and stretch vectors in the plane and in space;
- use the determinant to tell when a system has one answer, and read it as the change of area or volume of a map;
- check that a rotation keeps lengths, and find its inverse from its transpose;
- tell when a system is fragile, and estimate how much an error in the data changes the answer;
- measure the currents of a resistor network with a multimeter and compare them with the solution of its system.

## Are you ready?

This chapter uses the components of vectors and the dot product from Chapter 1, the Jacobian from Chapter 4, and the loop rule of a circuit. E1, Chapter 6 gives the loop rule. Try the questions, and if an answer is wrong, read the part that the question names.

::: check chk:mtx-ready
1. Find the dot product of $\mathbf{a} = 2\,\hat{\mathbf{x}} - \hat{\mathbf{y}} + 3\,\hat{\mathbf{z}}$ and $\mathbf{b} = \hat{\mathbf{x}} + 4\,\hat{\mathbf{y}} + \hat{\mathbf{z}}$. (Chapter 1, the dot product)
2. A vector of the length 5 makes the angle $\theta$ with the $x$ axis, with $\cos\theta = 0.6$. Find its components. (Chapter 1, components)
3. Find the Jacobian of the map $x = 2u + v$, $y = u + 3v$. (Chapter 4, the change of variables)
4. A resistor of \qty{2.0}{kΩ} carries a current of \qty{3.0}{mA}. Find the voltage across it. (E1, Chapter 6, Ohm's law)
5. Solve the pair of equations $x + y = 5$ and $x - y = 1$.
:::

## Predict

::: figure fig:mtx-predict {fig=f3-10-predict width=1}
Two maps of the plane, applied to a flag in two orders. (a) The flag. (b) First the quarter turn $\mathsf{R}$, counterclockwise about the origin, and then the stretch $\mathsf{S}$, which doubles each $x$. (c) First the stretch $\mathsf{S}$, and then the quarter turn $\mathsf{R}$.
:::

Before you read on, write down how the flags (b) and (c) of @fig:mtx-predict differ, and why. A student says that the order of two maps cannot matter, because the product of two numbers does not depend on their order. Is the student right? @sec:mtx-matrices gives the answers, and @exr:mtx-order asks you to check them with the matrices.
