---
title: Linear algebra
---

::: figure fig:lin-opening {fig=f5-08-opening width=1}
The IEEE 14-bus test case, a part of the American Electric Power system in the Midwestern US as it was in February 1962. (a) The 14 buses and their 20 connections, 17 lines, and 3 transformers drawn dashed. The width of each connection grows with the power it carries in the DC model, and the arrow gives the direction. Squares mark the two buses whose generators make real power, 232.4 MW at bus 1 and 40 MW at bus 2. (b) The DC flow of each connection against the AC flow stored in the case file. The dashed line is DC = AC. The largest gap is on line 1-2, 147.8 MW against 156.8 MW.
:::

A power grid cannot send its power where it likes. A generator pushes power into the grid, and the power splits among all the lines by the laws of circuits. An operator who wants to know whether a line will overheat has to compute that split.

@fig:lin-opening shows the IEEE 14-bus test case. A *bus* is a node of the grid, where lines meet, generators feed in and loads draw power. The case has 14 buses and 20 connections between them: 17 lines and 3 transformers. Its numbers describe a part of the American Electric Power system in the Midwestern US, as it was in February 1962 [@christie1993]. Engineers use it to test their methods. It is not the state of a live grid today. Two generators make real power, 232.4 MW at bus 1 and 40 MW at bus 2. The loads take 259.0 MW. The other 13.4 MW heat the lines.

In a high-voltage grid the voltage at each bus is an alternating voltage with a phase angle $\theta$. The real power on a line depends mostly on the difference of the angles at its two ends. The *DC model* keeps only that part:

$$ P_{ij} = \frac{\theta_i - \theta_j}{x_{ij}} . $$ {#eq:lin-dc-flow}

Here $P_{ij}$ is the power from bus $i$ to bus $j$ and $x_{ij}$ is the reactance of the line. Both are in *per-unit*, the units of the case: a power of 1 means 100 MW, and $\theta$ is in radians. Despite its name, the DC model describes an AC grid. It leaves out three things [@stott2009]:

- the resistance of the lines, and so the losses;
- the sizes of the voltages, which it sets to 1 per-unit;
- the reactive power, the part of the power that flows back and forth in each cycle.

At each bus the power that comes in must leave along the lines. Let $P_i$ be the net power into bus $i$: generation minus load. Then $P_i$ is the sum of the flows @eq:lin-dc-flow from bus $i$ to its neighbours:

$$ P_i = \sum_j \frac{\theta_i - \theta_j}{x_{ij}} . $$ {#eq:lin-balance}

There is one such equation for each bus, 14 in all, and each is linear in the 14 angles. Together they form a linear system $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$. The diagonal entry $B_{ii}$ is the sum of $1/x_{ij}$ over the lines at bus $i$. The entry $B_{ij}$ is $-1/x_{ij}$ if a line joins $i$ and $j$, and 0 if none does. A transformer enters the same way, with its reactance divided by its ratio, as MATPOWER does [@zimmerman2011]. Kirchhoff wrote the same kind of system for a network of wires in 1847 [@kirchhoff1847].

The 14 equations cannot be solved as they stand. Each row of $\mathsf{B}$ sums to 0. So adding the same angle to every bus changes no difference, and no flow. If $\boldsymbol{\theta}$ is a solution, so is $\boldsymbol{\theta}$ plus any constant. A matrix with this property is *singular*: it has no inverse. Only the differences of the angles count, as only the differences of potential count in a circuit. The cure is the same as choosing a ground. Fix $\theta_1 = 0$ at bus 1 and drop its equation. Bus 1 then supplies whatever power the others need. The 13 equations left have exactly one solution. This is the first singular matrix of the chapter, and @sec:lin-condition returns to it.

The solution gives the flows of panel (a). Panel (b) compares them with the AC solution stored in the case file, which keeps everything the DC model drops. Fifteen of the 20 flows agree within 1 MW, and every one within 9 MW. The root mean square of the differences is 2.4 MW. The angles agree within 1.2 degrees.

The largest gaps sit next to the generators. The DC model has no losses, so bus 1 sends only 219.0 MW instead of 232.4 MW. In the AC solution the lines 1-2, 1-5 and 2-3 lose 9.4 of the 13.4 MW. So the DC flows on those lines fall short, by 9.0 MW on line 1-2. The model is a few percent off on the busy lines, but it is linear, and that makes it fast.

The fourteen buses are a toy. MATPOWER also holds a case of 13,659 buses with the size and complexity of the European high-voltage grid, though its numbers are made up [@josz2016]. So the chapter asks: how does a computer solve $\mathsf{A}\mathbf{x} = \mathbf{b}$ for many unknowns, what does it cost, and when can you trust the answer?

Volume F3 solved small systems by elimination (@sec:mtx-elimination) and met systems that are fragile (@sec:mtx-ill-conditioned). This chapter looks at what happens when a computer does the work, with 16 digits and many unknowns. @sec:lin-elimination shows why a tiny pivot spoils the digits and how a row swap saves them. It counts the cost, $2N^3/3$ operations for $N$ unknowns, and times it. @sec:lin-lu keeps the work of elimination for many right sides, and solves a chain of $N$ unknowns in $O(N)$ operations. @sec:lin-condition asks how many digits of an answer are right. It meets a matrix that loses all sixteen, and comes back to the singular matrix of the grid. @sec:lin-least-squares fits a polynomial to the spectrum of the cosmic microwave background. It shows why the normal equations can lose twice as many digits as QR. @sec:lin-eigen finds the vibration of a carbon atom in silicon from the eigenvalues of a chain of masses. @sec:lin-network-lab tests the whole chain of reasoning on a network of resistors built on a breadboard.

## Goals

After this chapter you can:

- write the balance of power on a grid, or of current in a network, as a linear system;
- say why that system is singular until one node is fixed;
- solve a linear system by Gaussian elimination with partial pivoting, by hand for three unknowns and by computer for many;
- explain why a zero or tiny pivot breaks elimination, and how a row swap cures it;
- count the operations of elimination and of the two triangular solves, and predict a time from a measured one;
- factor a matrix into $\mathsf{L}$ and $\mathsf{U}$ once and use the factors for many right sides;
- solve a tridiagonal system in $O(N)$ operations;
- compute the norm of a vector and of a matrix, and the condition number $\kappa(\mathsf{A})$;
- tell the residual of an answer from its error, and estimate the digits lost from $\kappa$.
- fit a model with more equations than unknowns by QR, and say why the normal equations square the condition number;
- choose the variable of a polynomial fit so that its matrix is well conditioned;
- find the largest eigenvalue by the power method, and one near a shift by inverse iteration;
- stop an iteration on the residual, not on the change from one step to the next;
- find every eigenvalue of a small symmetric matrix by Jacobi's rotations, and count the cost;
- work out before a measurement how far each cause can move the result, and then check the prediction against the readings.

## Are you ready?

This chapter uses elimination and the residual from Volume F3 (@sec:mtx-elimination), and the floating-point numbers of Chapter 2 (@sec:flt-floats). Try the questions.

::: check chk:lin-ready
1. Solve $x + y = 3$, $x - y = 1$.
2. Multiply $\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$ by the vector $(1, 2)$.
3. Three resistors of 1 kΩ meet at a node. The far ends of the three are at 5 V, 2 V and 0 V. What is the voltage of the node?
4. About how many significant decimal digits does a `float64` carry?
:::

## Predict

Before you read on, write down your answers. (1) Elimination solves 800 equations in 0.32 s. About how long does it take for 1600: 0.6 s, 1.3 s or 2.6 s? (2) A computer solves a system of 12 equations. Put the answer back in, and the two sides agree to 16 digits. How many digits of the answer are right: about 16, about 8, or none? (3) Two straight lines in a plane cross at a point. You move one of them by 0.001 without turning it. Can the crossing move by more than 0.001? By 1000 times as much? @sec:lin-elimination and @sec:lin-condition give the answers, and @exr:lin-predict-check asks you to check yours.
