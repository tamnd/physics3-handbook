---
title: Second-order linear equations
---

Turn the dial of an old radio, and one station after another comes in and fades again. All of them reach the aerial at once, as a sum of waves at many frequencies. You hear one of them, because a coil and a capacitor inside the radio form a circuit. It answers strongly to one frequency and weakly to the others (@fig:sod-opening). The dial changes the capacitor, and with it the frequency that the circuit answers to.

::: figure fig:sod-opening {fig=f3-13-opening width=1}
The power that a tuned circuit takes from stations of equal strength every \qty{10}{kHz} (vertical lines), against the frequency and in units of its peak. The circuit has $Q = 50$ and is set to \qty{1000}{kHz}. The station at \qty{1000}{kHz} comes in at full power, its two neighbours at about one half and the stations \qty{30}{kHz} away at about a tenth. The curve is the resonance curve of @eq:sod-power.
:::

The charge in this circuit obeys an equation that contains the charge, its first derivative and its second. A mass on a spring with a damper obeys the same equation. So do a bouncing car, a pendulum that swings through small angles, a struck glass that rings and a footbridge that sways. Each of them has a frequency of its own, and a rate at which its swing dies. Drive one of them, and it answers most strongly near its own frequency.

This chapter solves that equation once, for all of them. The guess of an exponential turns it into a quadratic, whose roots give three kinds of free motion. The body swings and the swing dies, or it creeps back without a swing. The critical case lies between the two. A drive adds a second part. The free motion dies, so it is called the transient, and the part that stays is the steady state. Complex numbers find the steady state with one division. The resonance curve then shows how it depends on the drive frequency. One number, $Q$, sets both the width of that curve and the number of swings in a free decay. Several drives at once are no harder, because their answers add. That is how the radio can sort its stations, and you will also see where it fails. In the lab you ring a real circuit with an Arduino and fit its damping rate and frequency (@lab:sod-rc-rlc).

Math 3.0 gives the proofs. For linear equations with constant coefficients, read math3:N4, Chapter 2; Chapter 3 there shows that a solution exists and is unique. Differential equations in general start in math3:N1, Chapter 17, and the series of the complex exponential is in math3:N1, Chapter 16. Here each method starts from a spring or a circuit and ends with a number that you can check.

## Goals

After this chapter you can:

- solve a linear equation with constant coefficients through its characteristic equation, with real, double and complex roots, and fix the two constants from two initial values;
- use the three cases of the damped oscillator, and read the damping rate, the natural frequency and $Q$ from a measured decay;
- solve the driven oscillator with a complex amplitude, and separate the transient from the steady state;
- draw and read a resonance curve: its peak, its width at half power and its phase;
- use superposition for several drives, and say when it fails;
- charge an RC circuit and ring an RLC circuit with an Arduino, and fit the time constant, the damping rate and the frequency.

## Are you ready?

This chapter uses the complex numbers of Chapter 1, the derivatives of Chapter 2 and the first-order linear equations of Chapter 12. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:sod-ready
1. Write $e^{(-1 + 2i)t}$ as a real exponential times a cosine plus $i$ times a sine. (@eq:vec-euler)
2. Find the modulus and the argument of $3 + 4i$, and of $1/(3 + 4i)$. (@eq:vec-polar)
3. Write $3\cos\omega t + 4\sin\omega t$ as one cosine $X\cos(\omega t - \varphi)$. (@ex:vec-one-cosine)
4. Differentiate $x = t\,e^{-2t}$ twice. (@sec:ser-rates)
5. Solve $\dot y + 2y = 6$ with $y(0) = 0$. (@sec:fod-linear)
:::

## Predict

::: figure fig:sod-predict {fig=f3-13-predict width=0.8}
A body on a spring with its own angular frequency \qty{20}{s^{-1}}, driven from rest by a force at \qty{16}{s^{-1}} (top). The motion of its first half second is drawn below it; the rest is hidden. At which angular frequency does it swing after five seconds?
:::

Before you read on, write down your answer to this question about @fig:sod-predict. Will the body swing at its own \qty{20}{s^{-1}}, at the \qty{16}{s^{-1}} of the drive, or at a mixture of the two? A steady force of the same size would stretch the spring by a certain length. Say also whether the swing will be larger or smaller than that stretch. @sec:sod-driven gives the answer, and @exr:sod-predict-check asks you to compute it.
