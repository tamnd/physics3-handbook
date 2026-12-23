---
title: Misconceptions
---

Most of these six ideas come from looking at a part of the record only. You see the start without the end, or the height of the swing without its timing. For each one, ask which part of the record was left out.

::: misconception mis:sod-own-frequency (A driven oscillator moves at its own frequency)
After the transient has died, a driven oscillator moves at the frequency of the drive, whatever its own frequency is. Its own frequency shows in two places only. It is there in the transient, which beats against the drive at the start. It also sets the size of the steady swing, through the resonance curve. See @sec:sod-driven and @fig:sod-driven-start.
:::

::: misconception mis:sod-in-phase (At resonance the response is in phase with the drive)
At $\omega = \omega_0$ the displacement lags the force by exactly a quarter of a swing, $\varphi = \pi/2$, for every damping. The velocity, not the displacement, is in phase with the force there. The force then pushes along the motion all the time, and the drive feeds energy in at the largest rate. See @sec:sod-resonance and @fig:sod-resonance.
:::

::: misconception mis:sod-damping-frequency (Damping lowers the frequency a lot)
The frequency of a damped swing is $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, so the shift is second order in $\gamma/\omega_0$. A car whose swing loses 85 percent of its height in each period still swings at 0.957 of its natural frequency. Damping shows in the amplitude long before it shows in the period. See @sec:sod-damped and @ex:sod-car.
:::

::: misconception mis:sod-skip-transient (The transient can be left out from the start)
The steady state by itself does not meet the initial position and velocity. The transient makes up the difference, so that the motion starts where it does. It dies at the rate $\gamma$, so with light damping it lasts many swings. A system with $Q$ in the thousands can take seconds to settle. See @sec:sod-driven, @eq:sod-general-driven and @ex:sod-steady.
:::

::: misconception mis:sod-infinite (With no damping the response at resonance is infinite)
The formula for $X$ grows without bound at $\omega_0$ as $\gamma$ goes to zero, but a real system always has some damping. The losses rise with the amplitude, and the swing stops growing when they match the drive. Often a large swing leaves the range where the equation is linear before that. See @sec:sod-resonance and @sec:sod-superposition.
:::

::: misconception mis:sod-chance (The spring and the RLC circuit are alike by chance)
Both store an energy of motion, $\tfrac{1}{2}m\dot x^2$ or $\tfrac{1}{2}L\dot q^2$, and an energy of position, $\tfrac{1}{2}kx^2$ or $q^2/(2C)$. Both lose energy at a rate that goes as the square of $\dot x$ or $\dot q$. Write down the change of the energy for each, and you get the same equation. So you can measure a circuit in the lab and learn about springs. See @sec:sod-damped and @lab:sod-rc-rlc.
:::
