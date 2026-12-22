---
title: Driven oscillations and resonance
---

::: figure fig:rsn-opening {fig=m2-03-opening width=1}
(a) The London Millennium Bridge seen from above, with its spans of 81, 144 and 108 m [@dallard2001]. On its opening day a crowd made the deck sway sideways, the central span at a little under 0.5 Hz and at 1.0 Hz and the south span at about 0.8 Hz. The dashed outline shows the sway, much enlarged. (b) A section across the deck of the Tacoma Narrows bridge on 7 November 1940, twisted by 35° in a wind of about 70 km/h, twelve times a minute [@fuller2000].
:::

On 10 June 2000 a new footbridge opened across the Thames in London. Within minutes of the opening, with a crowd of up to 2000 people on it, the deck began to sway from side to side, and people grabbed the rails to keep their feet. Two days later the bridge was closed, and it opened again only after the engineers had fitted it with dampers. Sixty years earlier, on 7 November 1940, the deck of the Tacoma Narrows bridge in the state of Washington twisted to and fro in a steady wind until it broke and fell into the water. Both bridges had passed every test of strength. The trouble lay in how they could swing, and @fig:rsn-opening shows how each one moved.

The question of this chapter is: why did the Tacoma Narrows bridge and the Millennium Bridge move?

In @sec:rsn-bridges we look at what the two bridges did and at the frequencies that were measured. In @sec:rsn-driven we push the damped oscillator of Chapter 2 with a force that swings at a frequency of our choice, and solve the new equation with one complex number, the complex amplitude. In @sec:rsn-response we follow the size of the motion and its lag behind the force as the frequency of the force sweeps past the natural frequency, and find the large response called resonance. In @sec:rsn-power we find the power that the force gives, and show that the width of the resonance is set by the damping only: $\Delta\omega = \omega_0/Q$. In @sec:rsn-transients we switch the force on and watch the motion grow, and find that a sharp resonance is also a slow one. Then the chapter uses these results on seismometers, watches, washing machines and tall buildings, and comes back to the two bridges. At the end you measure the resonance of a wine glass with two phones, and five wrong ideas about resonance are set right.

## Goals

- Write the equation of a damped oscillator driven by a force $F_0\cos\omega t$, and solve it with the complex amplitude.
- Split the motion into a transient, which dies away, and a steady state, which keeps the frequency of the force.
- Draw the amplitude and the phase lag of the steady state against the frequency of the force, and explain each of its three regions by the force that balances the drive.
- Compute the mean power that the force gives, and show that the full width of the resonance at half power is $\Delta\omega = \gamma = \omega_0/Q$.
- Find the time that a driven oscillator takes to reach its steady state, and relate it to the width of its resonance.
- Explain vibration isolation and the tuned mass damper.
- Measure the resonance curve of a wine glass or a bottle with two phones, and find its $Q$ in two ways.

## Prerequisites

You need the damped oscillator of Chapter 2: the equation $\ddot{x} + \gamma\dot{x} + \omega_0^2x = 0$ (@eq:dmp-standard), its weakly damped motion (@eq:dmp-underdamped), the damping rate $\gamma$ and the quality factor $Q = \omega_0/\gamma$ (@eq:dmp-q). From Chapter 1 you need the complex exponential $e^{i\theta} = \cos\theta + i\sin\theta$ and the phase of an oscillation. If you have read E1, Chapter 11, you have met the same mathematics in a circuit: the driven RLC circuit is this chapter's oscillator with charge in place of position. The mathematics is the linear differential equation with a force term, its particular and general solutions, math3:N4, and complex numbers, math3:S23.

## Are you ready?

::: check chk:rsn-ready
1. An oscillator has $\omega_0 = \qty{20}{rad/s}$ and $\gamma = \qty{0.50}{1/s}$. Find $Q$, and the time in which its free amplitude falls by the factor $e$.
2. Write $3 + 4i$ as $re^{i\theta}$. Find $r$ and $\theta$.
3. Show that $\operatorname{Re}\left(2e^{-i\pi/2}e^{i\omega t}\right) = 2\sin\omega t$.
4. A force $F = F_0\cos\omega t$ pushes a body whose velocity is $v = v_0\cos(\omega t - \varphi)$. What is the mean of $Fv$ over a period? Use $\langle\cos^2\rangle = \tfrac12$ and $\langle\cos\sin\rangle = 0$.
:::

The answers are in the solutions at the end of the chapter.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You push a child on a swing once in every swing, at the right moment. With no friction at all, how large do the swings become? With friction?
2. You shake the top of a soft spring with a mass on its end, slowly at first and then faster and faster. At high frequency, does the mass move with your hand, against it, or hardly at all?
3. Is the largest response always at exactly the natural frequency?
4. A wine glass rings for a second after a tap, and a cheap plastic cup for a fraction of a second. Which one is easier to set ringing with a pure tone, and which one answers to a wider range of tones?
