---
title: Summary
---

- A constraint limits the positions or the velocities of a system. Its force is not given in advance: it is whatever force keeps the constraint, and Newton's laws must find it with the motion.
- The number of degrees of freedom is the number of coordinates that remain free to change. For $N$ particles with $k$ independent equations of constraint, $n = 3N - k$, or $2N - k$ in a plane. A rigid body has six, and a rigid body whose points lie on one line has five.
- Generalized coordinates are any $n$ numbers $q_1, \ldots, q_n$ that fix the position of every particle. The constraints then hold for every value of the $q_j$, and the force of the constraint drops out of the description.
- The configuration space is the set of all positions of a system, with one point for each. For a bead on a hoop it is a circle. For a double pendulum it is a torus, a square with its opposite edges glued.
- The kinetic energy in generalized coordinates is a sum of products of their rates. Its coefficients can depend on the coordinates, as in the term with $\cos(\theta_1 - \theta_2)$ of the double pendulum.
- For a bead on a hoop, Newton's laws need the force of the hoop and two equations. One coordinate and the constancy of $K + U$ give the motion in one line. The force comes after, from the radial equation: $F_\mathrm{N} = mg(2 + 3\cos\theta)$ for a bead let go at the top.
- A holonomic constraint is an equation between the positions, and perhaps the time. Each independent one removes a coordinate. A constraint that moves, such as a hoop that a motor turns, can do work, and $K + U$ is then not constant.
- A constraint that is an inequality can let go. A block on a smooth dome leaves it where $\cos\theta = 2/3$, at two thirds of the radius above the centre.
- Rolling without slipping on a line is holonomic, $x = R\phi$. Rolling in a plane is a constraint on velocities that no equation between the coordinates replaces: a nonholonomic constraint. The turns of a coin depend on its path, not on its ends, and a car can move sideways by a series of moves that never slide sideways.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n$ | the number of degrees of freedom | @sec:cns-degrees-of-freedom |
| $k$ | the number of independent equations of constraint | @sec:cns-degrees-of-freedom |
| $q_j$ | a generalized coordinate | @sec:cns-generalized-coordinates |
| $\psi$ | the heading of a coin or a car | @sec:cns-rolling |
