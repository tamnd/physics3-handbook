---
title: The simple harmonic oscillator
---

::: figure fig:sho-opening {fig=m2-01-opening width=1}
(a) A phone in a zip bag hangs from a soft spring. (b) The vertical acceleration that the phone records for half a minute after a pull of a few centimetres. Compare the time of the first swing with the time of the last swing, and the sizes of the two swings. The record is computed for a period of 0.60 s and a slow loss of energy; it is not a measurement.
:::

Hang your phone from a soft spring, pull it down a few centimetres, and let it go. It bobs up and down. Open the accelerometer of phyphox and record for half a minute. The trace of @fig:sho-opening repeats again and again. Its size falls slowly, because the spring and the air take a little energy at each swing. Now measure the time of one swing at the start and at the end. The two times agree to a few milliseconds, although the last swing is less than half as large as the first.

Galileo wrote in 1638 that a pendulum takes the same time for a large swing and for a small one. He was nearly right, and in @sec:sho-examples you will see how nearly. Huygens built the first good pendulum clock on this idea, because a clock needs a motion whose period does not change when the swing gets smaller. This chapter finds the reason. The force of a spring grows in proportion to the stretch, as Hooke's law says in M1 Chapter 4. A force of this kind gives a motion with one period for every size of swing.

The same equation of motion turns up in many places. A pendulum, a floating log, the air in a bottle and two atoms in a molecule all obey it, and so does the charge in a circuit of a coil and a capacitor. The chapter solves it once, describes the solution by three numbers, and finds its energy. It also brings in a tool that the rest of the volume uses at every step, the complex amplitude, which turns each derivative into a product. In the lab you hang your phone on a spring, find the spring constant from the period, and find how much of the mass of the spring moves with the phone.

## Goals

After this chapter you can:

- recognise a linear restoring force, and write the equation $\ddot{x} = -\omega_0^2 x$ for a mass on a spring, a pendulum, a floating body, the air in a bottle and a molecule;
- describe an oscillation by its amplitude, its angular frequency and its phase constant, and find them from the position and the velocity at one time;
- prove that the position and the velocity at one time fix the motion for all times;
- use the circle of reference and the complex amplitude to find velocities and to add oscillations of the same frequency;
- compute the kinetic and the potential energy of an oscillator and their means over a period;
- measure a spring constant and the effective mass of a spring from the period of a hanging phone.

## Are you ready?

This chapter uses Hooke's law and the motion on a spring from M1 Chapter 4, the energy of M1 Chapter 6, the moment of inertia of M1 Chapter 8, and complex numbers. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:sho-ready
1. A spring with $k = \qty{40}{N/m}$ is stretched by \qty{5.0}{cm}. Find the size of its force and the energy that it stores. (M1 Chapter 4, @eq:hooke, and M1 Chapter 6, @eq:u-spring)
2. Show that $x = A\cos(\omega t)$ solves $\ddot{x} = -\omega^2 x$ for every constant $A$. (M1 Chapter 4, @der:oscillator-solution)
3. Write $e^{i\pi/3}$ in the form $a + ib$, and find the size of $3 + 4i$. (math3:S23)
4. Find the mean value of $\sin^2 t$ over $0 \le t \le 2\pi$. (math3:N1)
5. A thin uniform rod has the mass $M$ and the length $L$. Find its moment of inertia about an axis through one end, at right angles to the rod. (M1 Chapter 8, @eq:i-rod-centre and @eq:parallel-axis)
:::

## Predict

::: figure fig:sho-predict {fig=m2-01-predict width=1}
(a) The same phone on the same spring, pulled down by \qty{2}{cm} and by \qty{4}{cm} before it is let go. (b) The same pendulum, let go from $10^\circ$ and from $60^\circ$.
:::

Before you read on, write down your answers to the two questions of @fig:sho-predict. In (a), which motion takes longer for one full swing, the small one or the large one, or do they take the same time? In (b), ask the same question for the pendulum. Then say why your two answers are the same or different. @sec:sho-restoring-force answers the first question, and @sec:sho-examples answers the second.
