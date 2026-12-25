---
title: The Lagrangian
---

::: figure fig:lag-opening {fig=m3-02-opening width=1}
A double pendulum of two equal rulers, computed. (a) Let go at small angles, it swings calmly; the rulers are drawn at equal steps of time, and the lower end traces a narrow band. (b) Let go with both rulers at $90^\circ$, it whirls and tumbles; the curve is the path of the lower end over six seconds.
:::

Hang a ruler from a nail through a hole at one end, and hang a second ruler from the lower end of the first with a bolt, so that both can turn freely. Pull the lower end a little to the side and let go. The two rulers swing together, in a pattern that repeats (@fig:lag-opening, a). Now lift both rulers to the side, level with the nail, and let go. The lower ruler whirls over the top, stops, turns back, and never repeats its path (@fig:lag-opening, b).

Try to find the equations of motion of this toy by Newton's laws. Each ruler needs a force and a torque equation. The bolt pushes on both rulers with a force that changes size and direction all the time. The nail pushes on the upper ruler too. That makes six equations, and four of the unknowns are forces that you do not want. Chapter 1 removed such forces with d'Alembert's principle, but it still needed the acceleration of every particle. Is there one recipe that gives the equations of motion of every mechanical system, straight from a few lines of algebra?

There is, and Lagrange published it in 1788. The recipe needs two scalar functions of the generalized coordinates and their rates: the kinetic energy $K$ and the potential energy $U$. Their difference is the Lagrangian, and one equation for each coordinate follows from it by differentiation. No force of constraint enters, no vector has to be resolved, and the coordinates can be any that fit the constraints.

The chapter derives the recipe from @eq:cns-dalembert-q, and then uses it on systems that Newton's laws make long: an Atwood machine with a heavy pulley, a pendulum on a sliding support, the double pendulum of rulers, and a bead on a turning hoop. Each result is checked against a case that you already know. Later sections get back the forces of constraint when you want them, with Lagrange multipliers, and add friction and drives, which come from no potential. The lab films the double pendulum of rulers and compares it with the equations.

The chapter uses the generalized coordinates and the kinetic energy of Chapter 1 (@sec:cns-generalized-coordinates), d'Alembert's principle (@sec:cns-dalembert), the normal modes of M2, Chapter 4, and the centrifugal potential of M1, Chapter 13.

## Goals

After this chapter you can:

- derive Lagrange's equations from d'Alembert's principle, for holonomic constraints and forces that come from a potential;
- write the Lagrangian of a system in a few lines, and get its equations of motion: the pendulum, the bead on a wire, the Atwood machine with a heavy pulley, the pendulum on a moving support, the double pendulum;
- treat a constraint that moves, and find the balances of a bead on a turning hoop from its effective potential;
- find the forces of constraint with Lagrange multipliers when they are wanted;
- add forces that come from no potential, with generalized forces and Rayleigh's dissipation function;
- film and track a double pendulum, and compare it with the Lagrangian equations at small and large angles.

## Are you ready?

This chapter uses partial derivatives, the kinetic energy in generalized coordinates, rotation about a fixed axis and normal modes. Try the questions. If an answer is wrong, read @sec:cns-generalized-coordinates, M1, Chapter 8 (@eq:rotational-kinetic-energy and @eq:parallel-axis) or M2, Chapter 4 (@eq:cpl-det) again, or the part of math3:N2 on partial derivatives.

::: check chk:lag-ready
1. Let $f(x, v) = \tfrac12 m v^2 x^2$. Find $\partial f/\partial v$ and $\partial f/\partial x$. Then let $x$ and $v$ depend on $t$, and find $\mathrm{d}f/\mathrm{d}t$ by the chain rule.
2. A bead slides on a hoop of radius $R$, at the angle $\theta$ from the bottom. Write its kinetic energy and its potential energy, with $U = 0$ at the height of the centre.
3. A uniform rod of mass $m$ and length $l$ turns about one end at the rate $\omega$. Use @eq:i-rod-centre and @eq:parallel-axis to find its kinetic energy.
4. Two blocks of \qty{1.0}{kg} sit between three springs of \qty{100}{N/m} in a row, fixed at both ends. Use @eq:cpl-det to find their two normal angular frequencies.
5. A bead turns with a hoop at the steady rate $\Omega$ about a vertical axis, at the distance $\rho$ from the axis. How fast does it move? What is its centrifugal potential energy by @eq:centrifugal-potential?
:::

## Predict

::: figure fig:lag-predict {fig=m3-02-predict width=0.55}
The double pendulum of two equal rulers, hanging at rest. A finger pushes the lower end of the lower ruler sideways.
:::

Before you read on, look at @fig:lag-predict. The two rulers hang at rest, and you push the lower end sideways with a finger. Which way does each ruler start to turn, and does the joint between them move with your finger, against it, or not at all? Write down your guess and a reason. @sec:lag-worked-systems answers it in two lines.
