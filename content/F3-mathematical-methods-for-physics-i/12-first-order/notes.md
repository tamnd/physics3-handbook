---
title: Notes
---

## History

::: note {for=history}
Isaac Newton published his rule of cooling in 1701, in a short Latin paper of the Philosophical Transactions that carried no author's name [@newton1701]. Its aim was a scale of temperature that reached beyond the range of the thermometers of the time, up to a fire of coals. Newton heated a piece of iron, laid it in a steady wind, and timed how long it took to cool past the melting points of several metals and alloys. He took the heat that the iron loses in equal times to be in proportion to its excess of heat over the air, so that equal times of cooling meant equal ratios of the excess, and the times gave the high degrees. Leonhard Euler gave the method of small steps in the first volume of his integral calculus in 1768 [@euler1768], in the chapter on the integration of differential equations by approximation: on each short interval the rate is held at its value at the start, and the steps are joined.
:::

## Where it goes

The equations of this chapter come back as the first-order parts of larger problems. Chapter 13 solves equations of second order, the damped spring and the RLC circuit, with the same split into a steady state and a transient and the same exponential, now with a complex rate. Chapter 11 turns the coupled equations of motion of several masses into independent normal modes with the eigenvectors of a matrix. Outside this volume, the cooling law is the start of the theory of heat flow in T1 Thermal Physics, the RC circuit of the circuits in E1 Electricity and Magnetism, and the decay law of the nuclear physics in H1 Nuclear and Particle Physics; F5 Computational Physics takes up the methods of solving by computer, their rounding and the stiff equations of @exr:fod-stable.

## Data

The U.S. Standard Atmosphere of 1976 [@ussa1976] fixes the temperature of the air as a broken straight line in the height up to \qty{86}{km}, and gives the pressure and the density from the weight of the air above. The data set `ussa1976` holds its values every kilometre, computed from the defining constants of the standard and checked against its printed tables. @ex:fod-half-pressure and @exr:fod-troposphere use it.

## Other books

Boas [@boas2006, Chapter 8] solves separable and linear first-order equations, with many problems from physics. Riley, Hobson and Bence [@riley2006, Chapter 14] treat first-order equations in more depth, and [@riley2006, Chapter 27] gives numerical methods for them. Krane [@krane1988, Chapter 6] treats radioactive decay, with chains of decays that need the linear equation with a source.
