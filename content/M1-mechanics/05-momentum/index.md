---
title: Momentum
---

::: figure fig:opening-cart-momenta {fig=m1-05-opening-cart-momenta width=1}
Two toy cars on a track, seen from above at 240 frames per second. Car A moves at $\qty{0.80}{m/s}$ toward car B, which is at rest. At $t = \qty{0.30}{s}$ they collide, stick, and move on together. The graph shows the momentum $m v$ of each car and the sum of the two, each point from a fit to 12 frames. The momentum of each car changes, but the sum stays flat within its error bars. The record is computed from a model of such a run, with a position error of $\qty{1}{mm}$ in each frame; the lab of this chapter gives you a record of your own.
:::

Push a toy car along a smooth floor toward a second car that stands still. The cars hit, stick together, and roll on more slowly. How fast do they roll? Newton's second law seems to need the force between the cars at each instant. That force rises and falls in a few milliseconds, and no camera shows its shape. Yet the speed after the collision is easy to predict. The two cars have nearly equal masses, so they move on at nearly half the first speed. @fig:opening-cart-momenta shows why. The product $m v$ of each car changes, but the sum over the two cars does not change at all.

This chapter explains the flat line. The product $m\mathbf{v}$ is so useful that it has a name, the momentum of a body. A force that acts for a time changes the momentum, and the change is the area under the force-time curve. When two bodies push on each other, the third law makes their changes equal and opposite. What one body loses, the other gains, so the total momentum stays the same. This one rule predicts collisions, the recoil of a gun, the flight of the pieces of a firework, and the motion of a rocket, and it never asks for the forces inside. The same rule picks out one point of each body, the centre of mass. That point moves as if all the mass and all the outside forces were there.

## Goals

After this chapter you can:

- compute the impulse of a force from a force-time record, and the average force of a collision from the change of momentum;
- use the conservation of momentum for collisions, recoil and explosions, and say when it holds;
- find the centre of mass of a body by a sum and by an integral, and predict its motion from the outside forces;
- derive the rocket equation, and test it on the first stage of the Saturn V of Apollo 11.

## Are you ready?

1. A force of $\qty{6.0}{N}$ acts on a body of mass $\qty{2.0}{kg}$. What is its acceleration? If you are not sure, read Chapter 3, Section 3.3 again.
2. A book rests on a table. The Earth pulls the book down. What is the force that pairs with this pull in the third law, and on which body does it act? If you are not sure, read Chapter 3, Section 3.4 again.
3. Find the area under the graph of $f(t) = 3t^2$ from $t = 0$ to $t = 2$. If you are not sure, read math3:N1, Chapter 10.
4. What is the derivative of $\ln m$ with respect to $m$? What is $\ln 4 - \ln 1$? If you are not sure, read math3:N1, Chapter 16.
5. Write the area of a disc of radius $R$ as a double integral in polar coordinates. If you are not sure, read math3:N2, Chapter 10.

## Predict

::: figure fig:predict-skateboard {fig=m1-05-predict-skateboard width=1}
A person stands at rest on a skateboard and throws a heavy ball forward. What happens to the person?
:::

A person stands at rest on a skateboard on a level floor and holds a heavy ball, as in @fig:predict-skateboard. The person throws the ball forward. Does the person move? If so, which way? Is the person faster or slower than the ball, and by how much? Does the answer change if the ball is heavier? Write down your prediction before you read on. @sec:conservation-of-momentum comes back to it.
