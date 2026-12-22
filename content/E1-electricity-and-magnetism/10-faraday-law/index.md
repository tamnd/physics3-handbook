---
title: Faraday's law
---

::: figure fig:far-opening {fig=e1-10-opening width=1}
A magnet falls through a copper pipe. (a) The pipe cut open. The $\mathbf{B}$ lines of the magnet (computed) cross the wall of the pipe. Below the magnet the flux through the pipe grows as the magnet comes near, and a ring of current flows one way. Above it the flux falls, and a ring of current flows the other way. Both rings push against the motion of the magnet. (b) The distance fallen against the time for the same magnet in a plastic pipe and in a copper pipe, \qty{1.0}{m} long. In the plastic pipe it falls freely and takes \qty{0.45}{s}. In the copper pipe it soon reaches a terminal speed of about \qty{0.11}{m/s} and takes \qty{9.2}{s}.
:::

Hold a strong magnet over a copper pipe and let it go. It does not stick to the pipe: copper is not magnetic, and a fridge magnet slides off a copper pan. Yet the magnet does not fall through the pipe as a stone would. It sinks slowly, as through honey, and comes out at the bottom of a pipe \qty{1.0}{m} long after about nine seconds. The same magnet falls through a plastic pipe of the same size in less than half a second. @fig:far-opening shows the two falls. Nothing touches the magnet in either pipe, and the air in the pipes is the same.

The question of this chapter is: why does a magnet fall slowly through a copper pipe that it does not stick to?

The answer is the law that Michael Faraday found in 1831. A magnetic field that changes makes an electric field, and in a metal that field drives a current. The currents in the wall of the pipe act as magnets themselves, and they push against the falling magnet. In @sec:far-induction we follow Faraday's experiments and state his law. In @sec:far-lenz we find the direction of the induced current, and with it the reason why the pipe brakes the magnet and does not speed it up. In @sec:far-motional a rod that slides on rails, and then a coil that turns in a field, make an emf: this is how most of our electric power is made. In @sec:far-induced-field we meet a new kind of electric field, whose lines close on themselves, and use it to speed up electrons. @sec:far-eddy returns to the currents in the pipe and finds how fast the magnet falls. @sec:far-transformer explains the transformer, and in @sec:far-pipe-lab you time the magnet with your phone.

## Goals

- State Faraday's law and Lenz's law, and compute the emf of a moving rod, a rotating coil and a changing field.
- Find the direction of an induced current, and explain why it must be the direction that opposes the change.
- Tell motional emf from the emf of an induced electric field, and compute the induced field of a solenoid whose current changes.
- Follow the energy in a circuit with an induced current, from the work of the push to the heat in the resistor.
- Explain the AC generator and compute its emf against the time.
- Explain eddy currents and the transformer, and find the terminal speed of a magnet in a metal pipe.
- Time a magnet in two pipes with a phone, and compare the ratio of the speeds with the prediction.

## Prerequisites

You need the electric flux of Chapter 3 (@def:gau-flux) and the work round a closed loop of Chapter 4 (@eq:pot-loop). From Chapter 6 you need current, resistance, emf and the power $I^2R$. From Chapter 7 you need the magnetic force $q\mathbf{v}\times\mathbf{B}$ on a moving charge and $I\boldsymbol{\ell}\times\mathbf{B}$ on a straight wire. From Chapter 8 you need the field of a long solenoid, $B = \mu_0 n I$ (@eq:bsv-solenoid), and the right-hand rule for the field of a loop of current. From M1 Mechanics you need work, power and kinetic energy (M1, Chapter 6). The mathematics is the derivative of a product and of $\cos\omega t$ (math3:N1, Chapter 7). You also need the first-order linear equation $\mathrm{d}v/\mathrm{d}t = -v/\tau$ (math3:N1, Chapter 17), surface integrals (math3:N2, Chapter 14) and the theorem of Stokes (math3:N2, Chapter 15).

## Are you ready?

::: check chk:far-ready
1. A proton moves at $\qty{2.0e5}{m/s}$ at a right angle to a magnetic field of $\qty{0.50}{T}$. Find the size of the magnetic force on it (@eq:mag-force-size).
2. A cell of emf $\qty{1.5}{V}$ drives a current through a resistor of $\qty{3.0}{\ohm}$. Find the current and the power in the resistor. Neglect the resistance of the cell (Chapter 6).
3. A uniform electric field of $\qty{200}{N/C}$ crosses a flat square of side $\qty{0.10}{m}$. The normal of the square makes the angle $60^\circ$ with the field. Find the electric flux through the square (@def:gau-flux).
4. Find $\mathrm{d}/\mathrm{d}t$ of $\cos\omega t$. Then check that $v = v_0e^{-t/\tau}$ solves $\mathrm{d}v/\mathrm{d}t = -v/\tau$ (math3:N1, Chapter 17).
:::

The answers are in the solutions at the end of the chapter.

## Predict

Before you read on, write down your answers. You check them in the chapter.

::: figure fig:far-predict {fig=e1-10-predict width=0.8}
Three pipes of the same size, held upright: plastic, copper, and copper with a narrow cut along its whole length. The same magnet is dropped into each at the same time. In what order do they come out at the bottom?
:::

1. Answer the question of @fig:far-predict.
2. A strong magnet rests inside a coil of wire whose ends join a sensitive meter. Does the meter show a current? Does it show one if you hold the magnet still and move the coil instead?
3. A ring of copper and a ring of plastic of the same size sit in the same magnetic field, and the field grows. In which ring is there an electric field that pushes round the ring?
