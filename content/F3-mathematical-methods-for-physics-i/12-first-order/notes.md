---
title: Notes
---

## History

::: note {for=history}
Isaac Newton published his rule of cooling in 1701, in a short Latin paper of the Philosophical Transactions that carried no author's name [@newton1701]. He wanted a scale of temperature that went beyond the range of the thermometers of the time, up to a fire of coals. Newton heated a piece of iron and laid it in a steady wind. Then he timed how long it took to cool past the melting points of several metals and alloys. He assumed that the iron loses heat in proportion to its excess over the air. Then equal times of cooling mean equal ratios of the excess, and he could read the high temperatures from the clock.

Leonhard Euler gave the method of small steps in 1768, in the first volume of his integral calculus [@euler1768]. It stands in the chapter on the integration of differential equations by approximation. On each short interval he holds the rate at its value at the start, and he joins the steps.
:::

## Where it goes

You will meet the equations of this chapter again inside larger problems. Chapter 13 solves equations of second order, the damped spring and the RLC circuit. They split into a steady state and a transient in the same way, and the exponential is the same, now with a complex rate. Several coupled linear rate equations can be taken apart with eigenvectors, as Chapter 11 does for coupled masses.

In other volumes, the theory of heat flow in T1 Thermal Physics starts from the cooling law. The circuits of E1 Electricity and Magnetism start from the RC circuit, and the nuclear physics of H1 Nuclear and Particle Physics from the decay law. F5 Computational Physics takes up the methods of solving by computer, their rounding and the stiff equations of @exr:fod-stable.

## Data

The U.S. Standard Atmosphere of 1976 [@ussa1976] takes the temperature of the air as a chain of straight lines in the height, up to \qty{86}{km}. The pressure and the density follow from the weight of the air above. The data set `ussa1976` holds its values every kilometre, computed from the defining constants of the standard and checked against its printed tables. @ex:fod-half-pressure and @exr:fod-troposphere use it.

## Other books

Boas [@boas2006, Chapter 8] solves separable and linear first-order equations, with many problems from physics. Riley, Hobson and Bence [@riley2006, Chapter 14] treat first-order equations in more detail, and [@riley2006, Chapter 27] gives numerical methods for them. Krane [@krane1988, Chapter 6] treats radioactive decay, with chains of decays that need the linear equation with a source.
