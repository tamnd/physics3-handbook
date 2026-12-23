---
title: Damping
---

::: figure fig:dmp-opening {fig=m2-02-opening width=1}
Three oscillations that die away, on one time axis of 20 s. A swing of length 2.5 m keeps nearly two thirds of its amplitude after 20 s. A guitar string at 196 Hz makes too many cycles to draw, so the band between its two envelopes is shaded; the note has almost gone after 5 s. A car body on its springs and shock absorbers bounces once after a bump and is still after about 1.5 s.
:::

Push a child on a swing and then stop pushing. The swing goes on for a minute or more, but each swing is a little smaller than the last, and in the end it hangs still. A plucked guitar string sings for a few seconds. A car that hits a bump rocks once and stops. All three are oscillators, and in Chapter 1 an oscillator went on forever. In each of them something takes the energy away, and @fig:dmp-opening shows that their rates of loss differ a hundredfold.

The question of this chapter is: why does a swing stop, and how can one number say how fast?

In @sec:dmp-decay we look at the record of a swing that dies away and at the drag forces of M1, Chapter 4, which take its energy. In @sec:dmp-equation we add a drag force proportional to the velocity to the oscillator of Chapter 1 and solve the new equation with an exponential of a complex exponent. In @sec:dmp-regimes we find three kinds of motion: a slow decay with many swings, a creep with none, and the border between them. We see why a door closer and a car suspension are tuned near that border. In @sec:dmp-energy-q we follow the energy and find the number that the question asks for, the quality factor $Q$. It counts the swings that an oscillator makes before it loses most of its energy. That count runs from below 1 for a door closer to billions for the fibres that hang the mirrors of a gravitational wave detector. In @sec:dmp-friction-laws we turn to dry friction and quadratic drag, which do not take the same fraction in each swing, and find how the shape of a decay names the force. In @sec:dmp-decay-lab a bottle of sand swings in air and in water, and its decays show both laws. @sec:dmp-misconceptions collects five wrong ideas about damping.

## Goals

- Write the equation of a damped oscillator with a linear drag force, and solve it for weak, critical and strong damping.
- Define the damping rate $\gamma$ and the quality factor $Q$. Find $Q$ from a recorded decay by two methods: from the envelope, and from the number of cycles in which the amplitude falls to $e^{-\pi}$ of its start.
- Choose the damping of a door closer or a meter, and explain the choice.
- Find the energy lost in each cycle, and relate it to $Q$.
- Use the logarithmic decrement to read $\gamma$ and $Q$ from the maxima of a trace.
- Tell linear drag, dry friction and quadratic drag apart from the shape of a decay, and find the constant of each.
- Measure the decay of a pendulum in air and in water, and find its $Q$ and its drag coefficient.

## Prerequisites

You need the mass on a spring, $m\ddot{x} = -kx$, and its solution from M1, Chapter 4 (@eq:oscillator and @der:oscillator-solution), with the drag forces of the same chapter (@mod:drag). From Chapter 1 of this volume you need the amplitude, the phase, the energy $\tfrac12 kA^2$ of an oscillator, and the complex exponential $e^{i\theta} = \cos\theta + i\sin\theta$. The mathematics is the linear differential equation of second order with constant coefficients, math3:N1, Chapter 17, and complex numbers, math3:S23.

## Are you ready?

::: check chk:dmp-ready
1. A mass of $\qty{0.50}{kg}$ hangs on a spring of $k = \qty{20}{N/m}$. Find its angular frequency $\omega_0$ and its period. If you are not sure, read M1, Chapter 4, again.
2. A body moves through a fluid with the drag force $F = -bv$. What is the unit of $b$?
3. Write $e^{(-1 + 2i)t}$ as a real exponential times $\cos 2t + i\sin 2t$, and give its real part.
4. Solve $\mathrm{d}y/\mathrm{d}t = -y/\tau$ with $y(0) = y_0$. After what time is $y = y_0/e$?
:::

The answers are in the solutions at the end of the chapter.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You add more and more damping to a mass on a spring. Does it come back to rest faster and faster, or is there a best amount of damping?
2. A swing loses a quarter of its energy in each swing. Does it lose a quarter of its amplitude in each swing too?
3. Damping makes the swings smaller. Does it also make them slower, and by how much?
4. A block on a spring slides on a table with friction. Does it swing forever with smaller and smaller swings, or does it stop?
