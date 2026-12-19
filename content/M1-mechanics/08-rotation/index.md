---
title: Rotation about a fixed axis
---

::: figure fig:rolling-race-opening {fig=m1-08-opening-rolling-race width=1}
Four bodies of the same radius roll from rest down four equal boards, $\qty{1.0}{m}$ long at $\qty{10}{°}$: a full can of soup, a solid ball, an empty can and a thin ring. The faint circles show each body every $\qty{0.2}{s}$, and the dark body shows where it is when the full can reaches the end. The times on the right come from the theory of this chapter. The full can wins, and the ring comes last.
:::

Put a board at a small slope and let four round things roll down it side by side. They are a full can of soup, a solid ball, an empty can and a ring cut from a pipe. All of them have about the same radius. Before you try it, guess the order. Most people expect that the heavy bodies win, or that the order is random. It is not. Each time you run the race, the order is the same, as @fig:rolling-race-opening shows. The full can wins, the ball comes second, the empty can third and the ring last. A full can and an empty can of the same size do not arrive together. Why does the full can roll faster than the empty one?

A body that rolls moves in two ways at once. Its centre goes down the slope, and the body turns about its centre. The fall gives energy to both motions. The energy that goes into the turn does not move the body down the board, so a body that needs much energy to turn is slow. This chapter finds how much energy a turn needs. The answer is a property of the body and its axis, the moment of inertia. It depends on where the mass is: mass far from the axis needs much more energy than mass near it. The soup in the full can is a surprise. It hardly turns with the can, so most of the mass of the can moves down the board without a turn.

The chapter starts with a body that turns about a fixed axis. It defines the angle, the angular velocity and the angular acceleration, and finds the moment of inertia of many bodies by integration. Then it gives the law of motion for the turn: the torque of the forces sets the angular acceleration, as the force sets the acceleration in Newton's second law.

## Goals

After this chapter you can:

- use the angular position, the angular velocity and the angular acceleration, and relate them to the speed and the acceleration of a point of a turning body;
- compute the moment of inertia of a body by a sum or an integral, and with the parallel-axis and the perpendicular-axis theorems;
- compute the torque of a force about a point and about an axis, and use $\tau = I\alpha$ for a body on a fixed axis;
- predict the order and the times of a rolling race to 3 percent, and measure them.

## Are you ready?

This chapter uses circular motion from Chapter 2, the centre of mass from Chapter 5, and kinetic energy and work from Chapter 6. From Math 3.0 it uses the cross product and integrals in polar and spherical coordinates. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:rotation-ready
1. A point moves on a circle of radius $\qty{2.0}{m}$ at a constant speed of $\qty{3.0}{m/s}$. What is the size of its acceleration, and where does it point? (Chapter 2, @eq:acceleration-parts)
2. Masses of $\qty{1.0}{kg}$ and $\qty{3.0}{kg}$ sit at $x = 0$ and $x = \qty{2.0}{m}$. Where is their centre of mass? (Chapter 5, @def:centre-of-mass)
3. A body of $\qty{2.0}{kg}$ moves at $\qty{3.0}{m/s}$. What is its kinetic energy? (Chapter 6, @def:kinetic-energy)
4. Compute $\mathbf{a}\times\mathbf{b}$ for $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (0, 1, 0)$, and the size of $\mathbf{a}\times\mathbf{b}$ for two vectors of sizes 2 and 3 at $\qty{30}{°}$ to each other. (math3:A1, Chapter 1)
5. Compute $\int_0^R 2\pi r^3\,\mathrm{d}r$. In polar coordinates, what is the area of the thin ring between the radii $r$ and $r + \mathrm{d}r$? (math3:N2, Chapter 11)
:::

## Predict

A solid ball and a thin ring have the same mass and the same radius. They start from rest side by side at the top of one slope and roll down it without slipping, as @fig:predict-ball-ring shows.

::: figure fig:predict-ball-ring {fig=m1-08-predict-ball-ring width=0.7}
A solid ball and a ring of the same mass and radius at the top of a slope, ready to roll down from rest.
:::

Before you read on, write down your answer. Which one reaches the bottom first, or do they arrive together? Does your answer change if the ball is made of lead and the ring of plastic? @sec:rolling gives the answer, and @sec:moment-of-inertia gives the main idea.
