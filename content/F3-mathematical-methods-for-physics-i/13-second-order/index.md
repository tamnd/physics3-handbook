---
title: Second-order linear equations
---

Turn the dial of a radio and one station after another comes in, each clear while its neighbours, a few kilohertz away, stay silent. Every station reaches the aerial at once, as a sum of waves at many frequencies. Inside the radio, a coil and a capacitor form a circuit that answers strongly to one frequency and weakly to the others (@fig:sod-opening). Turning the dial changes the capacitor, and the frequency that the circuit answers to slides along the band.

::: figure fig:sod-opening {fig=f3-13-opening width=1}
The power that a tuned circuit with $Q = 50$, set to \qty{1000}{kHz}, takes from stations of equal strength every \qty{10}{kHz} (vertical lines), in units of its peak, against the frequency. The station at \qty{1000}{kHz} comes in at full power, its two neighbours at about one half and the stations \qty{30}{kHz} away at about a tenth. The curve is the resonance curve of @eq:sod-power.
:::

The circuit obeys an equation that ties the charge to its first and its second derivative, the same equation as a mass on a spring with a damper. A second-order linear equation with constant coefficients describes the bounce of a car, the swing of a pendulum at small angles, the ring of a struck glass and the sway of a footbridge. In each case the system has a frequency of its own and a rate at which its swing dies, and when it is driven it answers most strongly near its own frequency.

This chapter solves the equation. A guess of an exponential turns it into a quadratic, whose roots give the three kinds of free motion: a swing that dies, a creep back without a swing, and the critical case between them. A drive adds a part that stays, the steady state, to a part that dies, the transient, and complex numbers find the steady state with one division. The resonance curve shows how the steady state depends on the drive frequency, and its width is set by the same number $Q$ that counts the swings of a free decay. Superposition adds the answers to several drives, which is how the radio sorts its stations, and the chapter says where it fails. The lab rings a real circuit with an Arduino and fits its damping rate and frequency (@lab:sod-rc-rlc).

Math 3.0 gives the proofs. Linear equations with constant coefficients are in math3:N4, Chapter 2, with existence and uniqueness in Chapter 3; differential equations in general start in math3:N1, Chapter 17; and the series of the complex exponential is in math3:N1, Chapter 16. Here each method starts from a spring or a circuit and ends with a number that you can check.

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

Before you read on, write down your answer to this question about @fig:sod-predict. Will the body swing at its own \qty{20}{s^{-1}}, at the \qty{16}{s^{-1}} of the drive, or at a mixture of the two, and will its swing be larger or smaller than the stretch that a steady force of the same size would give? @sec:sod-driven gives the answer, and @exr:sod-predict-check asks you to compute it.
