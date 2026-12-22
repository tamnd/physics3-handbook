---
title: Inductance and AC circuits
---

::: figure fig:lac-opening {fig=e1-11-opening width=1}
(a) The current after a switch closes, in units of its final value $I_\mathrm{f}$, against the time in units of $\tau$. With a resistor and no coil the current jumps to its final value at once (dashed). With a coil in the circuit it grows smoothly (solid). (b) The current in a tuned circuit against the frequency of the signal, for a circuit tuned to $\qty{999}{kHz}$ with a quality factor of 100. The grey bars mark radio stations every $\qty{9}{kHz}$. The circuit takes one station and gives its neighbours less than half of the current.
:::

Wind a few hundred turns of thin wire on a pencil, and put the coil in series with a battery, a switch and a lamp. Close the switch, and the lamp seems to light at once. But the current needs a short time to grow, as in @fig:lac-opening (a), too short for your eye with so small a coil. Open the switch, and a small spark can jump across its contacts, although the battery gives only a few volts. A coil opposes every change of its current.

Now turn the dial of an old radio. The air round you carries the signals of many stations at once, on frequencies a few kilohertz apart. The radio gives you one station and drops the others. Inside it a coil and a capacitor make a circuit that answers strongly to one frequency and weakly to the rest, as in @fig:lac-opening (b).

The question of this chapter is: why does a coil resist a change of its current, and how does a radio pick one station out of many?

The answer to both parts is the same law, Faraday's law of Chapter 10, applied to the field of a coil through the coil itself. In @sec:lac-inductance we measure this effect with one number, the inductance, and compute it for a few coils. In @sec:lac-lr we see the current of a coil grow and die away, and why it sparks. In @sec:lac-energy we find the energy that the coil stores in its magnetic field. In @sec:lac-lc a coil and a capacitor pass this energy to and fro, as a mass on a spring does, and a resistance makes the swing die away. In @sec:lac-ac an alternating voltage drives such a circuit, and we find the resonance that tunes the radio. In @sec:lac-power we find the power of an AC circuit, and see where a real transformer loses energy. In the lab of @sec:lac-transformer-lab you wind a transformer on a nail and tune a coil with a capacitor.

## Goals

After this chapter you can:

- Define self and mutual inductance, and compute $L$ for a solenoid and a toroid.
- Solve the LR, LC and RLC circuits, and compute the energy of a magnetic field.
- Use complex impedance for AC circuits, and compute the resonance, the bandwidth and the quality factor.
- Compute the power of an AC circuit with the RMS values and the power factor.
- Build a transformer from two coils on a nail and measure its voltage ratio with the phone.

## Prerequisites

You need Faraday's law and Lenz's law from Chapter 10, the field of a long solenoid from Chapter 8, and the RC circuit and Kirchhoff's rules from Chapter 6. The energy of a capacitor comes from Chapter 5. From M1 Mechanics you need the energy of a mass on a spring (M1, Chapter 6). The mathematics is the linear differential equation of second order with constant coefficients (math3:N4, Chapter 2) and the complex exponential $e^{i\theta}$ (math3:N1, Chapter 16).

## Are you ready?

::: check chk:lac-ready
1. A flat loop of area $\qty{20}{cm^2}$ sits in a uniform magnetic field at a right angle to the loop. The field grows at $\qty{0.50}{T/s}$. Find the emf round the loop (Chapter 10).
2. A long solenoid has 1000 turns on a length of $\qty{0.50}{m}$ and carries $\qty{2.0}{A}$. Find the field inside it (Chapter 8).
3. A capacitor of $\qty{100}{\mu F}$ discharges through a resistor of $\qty{10}{k\Omega}$. Find the time constant, and the fraction of the charge that is left after one time constant (Chapter 6).
4. Show that $x(t) = x_0\cos(\omega t)$ solves $\ddot{x} = -\omega^2 x$. What are $x$ and $\dot{x}$ at $t = 0$? (math3:N4, Chapter 2)
:::

The answers are in the solutions at the end of the chapter.

## Predict

In 1832 Joseph Henry saw a spark when he broke the circuit of a large coil [@henry1832]. @fig:lac-predict shows a test of the same effect. A battery feeds two branches in parallel. Branch A has a large coil with an iron core and a lamp. Branch B has a resistor and an equal lamp. The resistor has the same resistance as the wire of the coil, so a long time after you close the switch the two lamps glow equally.

::: figure fig:lac-predict {fig=e1-11-predict width=0.6}
A battery $\mathcal{E}$ and a switch $S$ feed two branches in parallel. Branch A is a coil $L$ with an iron core and a lamp. Branch B is a resistor $R$ and an equal lamp. $R$ equals the resistance of the wire of the coil.
:::

Before you read on, write down your answers. You close the switch. Does lamp A light at the same moment as lamp B, before it, or after it? Then you open the switch again. Does lamp B go out at once? @sec:lac-lr answers the first question, and an exercise at the end of the chapter answers the second.
