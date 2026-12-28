---
title: Four-vectors
---

::: figure fig:fvc-opening {fig=r1-07-opening width=1 interactive=fvc-components}
Three pairs of events, each drawn as an arrow from the departure of a ship at the origin, in years and light years. $A$ ends where the ship reaches a planet 4 light years away after 5 years. $L$ ends where a flash of light sent at the departure reaches the planet. $B$ ends at a beacon on the planet that flashes 2 years after the departure. (a) The diagram of the Earth, with the dashed rays of light. (b) The diagram of a frame that moves at $0.6c$. Every arrow has new components, but $c^2\Delta t^2 - \Delta x^2$ is 9, 0 and $-12$ square years in both diagrams.
:::

A ship leaves the Earth at $0.8c$ and reaches a planet 4 light years away. By the clocks of the Earth and of the planet, which rest in one frame, the trip takes 5 years. At the departure the Earth also sends a flash of light, which reaches the planet after 4 years. A beacon on the planet flashes 2 years after the departure. Each of these events forms a pair with the departure, and each pair is an arrow on the spacetime diagram of the Earth (@fig:fvc-opening).

A frame that moves at $0.6c$ gives every arrow new components. The ship arrives after 3.25 years and 1.25 light years away. The light arrives after 2 years. The beacon flashes half a year before the departure. Times, places and even the order of the events change from frame to frame. Yet for each pair the number $c^2\Delta t^2 - \Delta x^2$ comes out the same in both frames: 9, 0 and $-12$ square years.

A map gives a hint of what is going on. Turn a map, and the east and north components of a road from one town to the next change. The road does not change, and neither does its length. A law written for the road holds however the map is turned. This chapter does the same for spacetime. It treats the arrow between two events as one object, a four-vector, whose components change from frame to frame by the Lorentz matrix. It finds the product of two four-vectors that every frame agrees on, and builds the four-velocity of a body. It then builds the four-momentum of a particle, uses its conservation in decays and collisions, and measures momenta from the tracks of particles in a magnetic field.

The chapter uses the Lorentz transformation (@eq:lrt-boost) and its matrix (@eq:lrt-matrix), the addition of velocities (@eq:lrt-add-across), the interval (@eq:std-interval) and the proper time along a world line (@eq:twn-proper-time).

## Goals

After this chapter you can:

- write the coordinates of an event and the displacement between two events as four-vectors, and find their components in another frame with the Lorentz matrix;
- compute the scalar product of two four-vectors with the Minkowski metric, and sort four-vectors by the sign of their norm;
- tell a quantity that is the same in every frame from one that is conserved;
- find the four-velocity of a body, show that its norm is $c^2$ in every frame, and add velocities with it;
- build the four-momentum of a particle, and use its conservation in decays and collisions;
- use the invariants of a pair of particles to compare frames;
- find the momentum of a charged particle from the radius of its track in a magnetic field.

## Are you ready?

This chapter uses the matrix of a boost from Chapter 4, the interval of Chapter 5 and the proper time of Chapter 6. Try the questions. If an answer is wrong, read @sec:lrt-matrix, @sec:lrt-velocities, @sec:std-interval and @sec:twn-proper-time again.

::: check chk:fvc-ready
1. Write the matrix $\Lambda(\beta)$ of a boost at $0.6c$, acting on the column $(ct, x)$, with its numbers.
2. Find the interval between the events $(x, ct) = (0, 0)$ and $(5, 3)$, in light years and years. Is the pair timelike, lightlike or spacelike?
3. A clock moves at $0.6c$ for 5 years by the clocks of $S$. What does it read?
4. A body moves at $0.5c$ in a frame $S'$ that moves at $0.5c$ along $S$, in the same direction. How fast does it move in $S$?
:::

## Predict

A body moves at $0.8c$ along $x$. Put $c$ in front of its velocity to make four numbers, $(c, 0.8c, 0, 0)$. Apply to them the matrix of a boost at $0.6c$, as if they were the coordinates of an event. In the moving frame the body has some velocity $u'$. Before you read on, guess: do the four new numbers have the form $(c, u', 0, 0)$? Write down a guess and a reason. @sec:fvc-four-vectors answers the question, and @sec:fvc-four-velocity finds the four numbers that do work.
