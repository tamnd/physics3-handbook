---
title: Misconceptions
---

Four wrong ideas about long runs, each with the evidence against it.

::: misconception mis:ham-higher-order (A method of higher order is always better for long runs)
RK4 is of order 4 and the leapfrog of order 2. Over one period of the oscillator with 64 steps, RK4 is the more accurate. It loses $8 \times 10^{-7}$ of the energy, while the energy of the leapfrog dips by up to 0.24 percent within the period. Over a million periods, RK4 keeps 45 percent of the energy, and the leapfrog stays within 0.241 percent (@sec:ham-energy). At equal cost, RK4 keeps $10^{-347}$ of it. With 32 steps a year, RK4 throws the Earth out of the Solar System in year 2169. The leapfrog keeps it for 100 000 years. Order tells how the error of a short run shrinks with the step. It says nothing about whether the error grows with the length of the run.
:::

::: misconception mis:ham-energy-test (A code that conserves energy is right)
The leapfrog with 32 steps a year keeps the energy of the Earth within 0.1 percent. Yet it turns the perihelion backward by 3.35 degrees each year (@sec:ham-orbits). With 64 steps a period it keeps the energy of the oscillator in its band, yet runs 402 periods ahead after a million. A mistake in the force does not show either. If the code used $GM$ ten percent too large, the leapfrog would keep the energy of that wrong Solar System as well. Energy is one test among several. Reversal, the order of the error, and comparison with known solutions test other things.
:::

::: misconception mis:ham-exact (The leapfrog conserves energy exactly)
It conserves the shadow Hamiltonian, not $H$ (@sec:ham-energy). On the oscillator with 64 steps a period, $H$ swings between 0.997590 and 1 of its start. With the long step $h = 1$, the band reaches down to $1 - h^2/4 = 0.75$. What the leapfrog does not do is drift: the band stays the same width for any number of steps. Even the shadow is kept only to rounding, $5.5 \times 10^{-13}$ after 64 million steps.
:::

::: misconception mis:ham-adaptive (Letting the step change can only help)
Take an orbit with $e = 0.9$. A step chosen from the distance at its start cuts the error after one orbit more than 12 000 times (@sec:ham-orbits). But it makes the leapfrog neither reversible nor symplectic. Its energy drifts, and after about 14 000 orbits a fixed step of the same cost is better. To stop the drift, a step that changes must be chosen in a symmetric way, which makes the method reversible. Or the time itself must be changed. A fixed step in the new time keeps a shadow Hamiltonian as well as stopping the drift.
:::
