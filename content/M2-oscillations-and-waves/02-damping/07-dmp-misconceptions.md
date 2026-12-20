---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about damping"} about damping are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:dmp-period-changes (Damping makes the period much longer)
Damping makes the swings smaller, but it hardly makes them slower. By @eq:dmp-shift the period grows only by the fraction $1/8Q^2$: 0.1 percent for $Q = 10$, and 3 percent even for $Q = 2$ (@sec:dmp-equation). Dry friction does not change the period at all, because each half swing is half a cycle of the free oscillator (@sec:dmp-friction-laws). The period grows by much only close to critical damping, where there are hardly any swings to time. In the lab of @sec:dmp-decay-lab the period in water is 80 percent longer than in air, but the cause is the buoyancy and the added mass of the water. The damping adds only about half a percent.
:::

::: misconception mis:dmp-heavy-bob (A heavier bob stops sooner because it has more friction)
The drag of a fluid depends on the size, the shape and the speed of a body, not on its mass. With the same drag constant $b$, the damping rate is $\gamma = b/m$ (@eq:dmp-gamma, @sec:dmp-equation). A bob of twice the mass has half the damping rate and twice the $Q$, so it swings for twice as long. Its energy at the same amplitude is twice as large, and the same drag takes it away at the same rate. Quadratic drag behaves in the same way, since $\kappa = 4B\omega_0/3\pi m$ (@eq:dmp-kappa). A bottle full of sand swings for many minutes; an empty bottle of the same shape stops in less than a minute.
:::

::: misconception mis:dmp-critical-strongest (Critical damping is the strongest damping)
Critical damping is the border between the motions with and without swings, $\gamma = 2\omega_0$, not the most damping that is possible (@sec:dmp-regimes). An oscillator can have any damping above it. With more, it creeps back more slowly, at the rate $\omega_0^2/\gamma$ when $\gamma \gg \omega_0$, as @fig:dmp-return-time shows. The word "critical" means "at the border", as in the [critical point]{.idx key="critical point of a liquid"} of a liquid. What is special about critical damping is that it gives the fastest return to rest with no overshoot.
:::

::: misconception mis:dmp-same-amount (The amplitude falls by the same amount in each swing, in every system)
That is true only for dry friction, where each half swing takes off $2F_\mathrm{f}/k$ (@eq:dmp-coulomb-step). Linear drag takes the same fraction in each swing, so the amount gets smaller as the swing shrinks. Quadratic drag takes a fraction that itself gets smaller (@sec:dmp-friction-laws). The three laws give a straight line on three different plots, $A$, $\ln A$ and $1/A$ against time, and that is how a record of a decay tells them apart (@fig:dmp-friction-tests).
:::

::: misconception mis:dmp-q-material (Q is a property of the material only)
$Q$ belongs to the whole oscillator: its material, its shape, the way it is held, the fluid around it and, unless the loss is linear, its amplitude (@sec:dmp-energy-q). A quartz tuning fork has $Q$ near $10^4$ in vacuum and near $10^3$ in air [@friedt2007]. The bottle of the lab has $Q \approx 620$ in air and between 2.5 and 20 in water, with the same sand and the same plastic (@sec:dmp-decay-lab). The material sets an upper limit through its internal friction. The rest of the oscillator decides how close to that limit it comes.
:::
