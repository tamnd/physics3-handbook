---
title: Travelling waves and energy
---

::: figure fig:trw-opening {fig=m2-07-opening width=1}
A pulse on a light rope reaches a knot where a heavy soft spring begins, in six frames, with time growing downward. Follow the pulse into the knot, and then follow the two pulses that leave it. The frames are computed from the model of this chapter; they are not a video.
:::

Tie a light rope to the end of a long soft spring, stretch the two across a smooth floor, and send a pulse along the rope. @fig:trw-opening shows what happens at the knot. Part of the pulse goes on into the spring, smaller and slower. Part of it comes back along the rope, and it comes back upside down. The knot is not a wall, and the spring does not hold the rope still, yet the rope behaves as if it had hit something hard.

Chapter 6 found that a pulse on an ideal string keeps its shape and its speed. It did not ask what the pulse carries, or what happens where the string changes. This chapter answers both questions. A wave carries energy, and we find how much energy is on each metre of string and how fast it flows past a point. The flow sets the force that a hand needs to make a wave. The ratio of this force to the velocity of the hand is the impedance of the string, one number made from the tension and the mass per length.

The impedance decides what happens at a join. Two strings with the same impedance pass a wave without an echo, even when their speeds differ. Two strings with different impedances send part of each wave back. The same rule explains why a doctor puts gel on the skin before an ultrasound scan, why a trumpet ends in a bell, and how a thin layer can stop a reflection. In the lab you send pulses across the join of two ropes and measure the sizes of the reflected and the transmitted pulses.

## Goals

After this chapter you can:

- find the kinetic and the potential energy per length of a wave on a string, and show that they are equal in a travelling wave;
- find the power that a wave carries, $\tfrac12\mu v\omega^2A^2$ for a harmonic wave, and the intensity of a wave in space;
- define the mechanical impedance $Z = \sqrt{F_\mathrm{T}\mu}$, and use it to find the force that drives a wave;
- derive the reflection and the transmission coefficients at a join of two strings, and check that the energy is kept;
- explain how a gradual change, a quarter-wave layer and a gel reduce a reflection;
- measure the reflection of a pulse at the join of two ropes, and compare it with the impedances.

## Are you ready?

This chapter uses the harmonic waves and the wave speed of Chapter 6, the energy of an oscillator of Chapter 1, the dashpot of Chapter 2, and power from M1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:trw-ready
1. For $y = A\cos(\omega t - kx)$, find $\partial y/\partial t$ and $\partial y/\partial x$, and show that $\partial y/\partial t = -v\,\partial y/\partial x$ with $v = \omega/k$. (@sec:weq-harmonic)
2. A rope of \qty{0.20}{kg/m} is pulled with \qty{40}{N}. Find the speed of waves on it. (@eq:weq-speed)
3. A force of \qty{2.0}{N} pushes a cart that moves at \qty{3.0}{m/s} in the direction of the force. At what rate does the force do work? (M1 Chapter 6, @eq:power-force-velocity)
4. An oscillator has the energy $E = \tfrac12 kA^2$. What is the mean of its kinetic energy over a period? (@eq:sho-mean-energy)
5. A dashpot with $b = \qty{0.50}{kg/s}$ moves at \qty{0.20}{m/s}. Find the force it exerts and the power it turns into heat. (@eq:dmp-linear-drag)
:::

## Predict

::: figure fig:trw-predict {fig=m2-07-predict width=1}
(a) A pulse on a heavy rope moves toward a knot where a light string begins. (b) A pulse on a string moves toward an end tied to a light ring that slides on a smooth pole.
:::

Before you read on, write down your answers to the two questions of @fig:trw-predict. In (a), does a pulse come back from the knot? If it does, is it upright or upside down? Is the pulse that goes on into the light string smaller or larger than the pulse that came in? In (b), the ring can slide freely, so nothing holds the end. What comes back from it? @sec:trw-reflection answers both questions.
