---
title: The Lorentz transformation
---

::: figure fig:lrt-opening {fig=r1-04-opening width=1}
A rocket passes the Earth at $0.6c$ and fires a probe forward at $0.6c$ relative to itself. The Galilean rule of Chapter 1 adds the two speeds and gives $1.2c$ for the Earth. The same rule gave the wrong speed for light in Chapter 2, so it cannot be trusted here. The chapter finds the right rule.
:::

A rocket passes the Earth at $0.6c$. It fires a probe forward at $0.6c$, measured by its own crew (@fig:lrt-opening). The rule of @eq:gal-velocity adds the two speeds and gives $1.2c$ for the Earth. Yet the same rule failed for light in Chapter 2, which has the speed $c$ in every frame. How fast does the probe move for the Earth? The answer needs a rule for how the place and the time of an event change from one frame to another.

Chapters 2 and 3 found three rules. A moving clock runs slow, a moving rod is short, and the clocks of a moving train are out of step. Each rule came from its own thought experiment, with a light clock, a passing clock or a train. This chapter puts the three into one transformation of the coordinates of an event, the Lorentz transformation. It follows from three demands: the map is linear, the principle of relativity holds, and light has the speed $c$ in both frames. The three rules then come out of it, and so does the rule for adding velocities. Fizeau measured that rule on light in moving water in 1851, half a century before relativity explained his numbers.

The chapter uses the Galilean transformation of Chapter 1 (@eq:gal-transformation), the Lorentz factor (@eq:pst-gamma), time dilation (@eq:tdl-dilation) and length contraction (@eq:tdl-contraction). It writes the transformation as a matrix and uses products of matrices, their inverses and the determinant, from math3:A1.

## Goals

After this chapter you can:

- derive the Lorentz transformation from linearity, the principle of relativity and the constancy of the speed of light;
- find the coordinates of an event in a second frame, and check them with the quantity $c^2t^2 - x^2$, which both frames agree on;
- recover time dilation, length contraction and the lag of moving clocks from the transformation;
- write a boost as a matrix, find its inverse, and combine two boosts into one;
- add velocities along a line, and show that two speeds below $c$ add up to a speed below $c$;
- combine boosts with the rapidity, and follow a rocket with a constant acceleration in its own frame;
- find the drag of light by moving water from the addition of velocities, and compare it with Fizeau's numbers.

## Are you ready?

This chapter uses the Galilean transformation, the Lorentz factor, the two effects of Chapter 3 and a little of matrices. Try the questions. If an answer is wrong, read @sec:gal-transformation, @sec:pst-light-clock and @sec:tdl-length-contraction again, or the matrices in math3:A1.

::: check chk:lrt-ready
1. Write the Galilean transformation from $S$ to a frame $S'$ that moves at $v$ along $x$. What is its inverse?
2. Find $\gamma$ at $\beta = 0.6$ and at $\beta = 0.8$.
3. A clock moves at $0.8c$ for \qty{10}{\micro s} of the clocks of a laboratory. What time does it read?
4. A rod \qty{1.00}{m} long at rest moves at $0.8c$ along its length. How long is it in the laboratory?
5. Multiply the matrix with the rows $(2, 1)$ and $(1, 1)$ by the column $(1, 3)$. What is its determinant?
:::

## Predict

Before you read on, make a guess about the probe of @fig:lrt-opening. Its speed for the Earth must be more than $0.6c$, since it moves forward from the rocket. The failure of the Galilean rule for light suggests that it is not $1.2c$. Is it nearer $0.6c$ or nearer $c$? Write down a number and a reason. @sec:lrt-matrix finds a first answer from two boosts, and the fourth section of the chapter finds the rule for any two speeds.
