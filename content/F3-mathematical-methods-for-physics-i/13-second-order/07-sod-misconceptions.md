---
title: Misconceptions
---

::: misconception mis:sod-own-frequency (A driven oscillator moves at its own frequency)
After the transient has died, a driven oscillator moves at the frequency of the drive, whatever its own frequency is. Its own frequency shows only in the transient, which beats against the drive at the start, and in the size of the steady swing, through the resonance curve. See @sec:sod-driven and @fig:sod-driven-start.
:::

::: misconception mis:sod-in-phase (At resonance the response is in phase with the drive)
At $\omega = \omega_0$ the displacement lags the force by exactly a quarter of a swing, $\varphi = \pi/2$, for every damping. It is the velocity that is in phase with the force there, which is why the drive feeds energy in at the largest rate. See @sec:sod-resonance and @fig:sod-resonance.
:::

::: misconception mis:sod-damping-frequency (Damping lowers the frequency a lot)
The frequency of a damped swing is $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, so the shift is second order in $\gamma/\omega_0$. A car whose swing loses 85 percent of its height in each period still swings at 0.957 of its natural frequency. Damping shows in the amplitude long before it shows in the period. See @sec:sod-damped and @ex:sod-car.
:::

::: misconception mis:sod-skip-transient (The transient can be left out from the start)
The steady state by itself does not meet the initial position and velocity; the transient is what makes the motion start where it does. It dies at the rate $\gamma$, so with light damping it lasts many swings, and a system with $Q$ in the thousands can take seconds to settle. See @sec:sod-driven, @eq:sod-general-driven and @ex:sod-steady.
:::

::: misconception mis:sod-infinite (With no damping the response at resonance is infinite)
The formula for $X$ grows without bound at $\omega_0$ as $\gamma$ goes to zero, but a real system always has some damping, and its swing grows only until the losses, which rise with the amplitude, match the drive. Long before that, a large swing leaves the range where the equation is linear. See @sec:sod-resonance and @sec:sod-superposition.
:::

::: misconception mis:sod-chance (The spring and the RLC circuit are alike by chance)
Both store an energy of motion, $\tfrac{1}{2}m\dot x^2$ or $\tfrac{1}{2}L\dot q^2$, and an energy of position, $\tfrac{1}{2}kx^2$ or $q^2/(2C)$, and both lose energy in proportion to the square of a rate. The same bookkeeping gives the same equation, which is why the lab measures a circuit to learn about springs. See @sec:sod-damped and @lab:sod-rc-rlc.
:::
