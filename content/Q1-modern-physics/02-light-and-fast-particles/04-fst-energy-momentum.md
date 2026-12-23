---
title: The energy-momentum relation
---

A detector often measures the momentum of a particle, from the bend of its track in a magnet, and not its speed. So we want a relation between energy and momentum with no speed in it. The energy and the momentum of the last section both contain $\gamma$. Remove $\gamma$, and one relation is left between $E$, $p$ and $m$. It holds at every speed. We derive it, draw it as a triangle, and find the speed from $E$ and $p$. Then we let the mass go to zero. With zero mass the relation gives back the momentum of light of @sec:fst-momentum-of-light.

## The relation

::: derivation der:fst-energy-momentum (Energy, momentum and mass)
Take a free body of the mass $m$ with the speed $v$, and use @eq:fst-momentum and @eq:fst-energy, $p = \gamma mv$ and $E = \gamma mc^2$. Then

$$
E^2 - (pc)^2 = \gamma^2m^2c^4 - \gamma^2m^2v^2c^2 = \gamma^2m^2c^4\left(1 - \frac{v^2}{c^2}\right) = m^2c^4,
$$

because $\gamma^2(1 - v^2/c^2) = 1$ by @eq:fst-gamma. So

$$
E^2 = (pc)^2 + (mc^2)^2.
$$ {#eq:fst-energy-momentum}
:::

This is the **energy-momentum relation**. It holds for a free body, at each speed, in each inertial frame. In a frame that moves, $E$ and $p$ of the body are different, but $E^2 - (pc)^2$ is the same, $(mc^2)^2$. Volume R1 shows that this is the length of a vector in spacetime. Here it is a tool: it gives one of the three quantities from the other two.

The relation has the form of Pythagoras's theorem. Draw a right triangle with the sides $pc$ and $mc^2$; the third side is $E$, @fig:fst-triangle. For a body at rest, $p = 0$ and the triangle is flat, with $E = mc^2$. As the body speeds up, $pc$ grows, and $E$ grows with it. For a fast body, $pc$ is much longer than $mc^2$, and $E$ is nearly equal to $pc$.

::: figure fig:fst-triangle {fig=q1-02-triangle width=0.8 interactive=energy-triangle alt="Three right triangles for an electron, one above the other, all to one scale. Each has a vertical side m c squared of the same length 0.511 MeV, a horizontal side p c, and a slanted side E. In the first, p c is 0.3 MeV; in the second, 1.42 MeV; in the third, 5.49 MeV. The longer p c is, the closer the slanted side E is to p c in length."}
The energy-momentum relation as a right triangle, for an electron at three momenta. The side $mc^2 = \qty{0.511}{MeV}$ stays the same; $pc$ grows with the speed; $E$ is the longest side. In the moving version you set $pc$ and the triangle changes; a second control sets $m = 0$, and the triangle becomes a line with $E = pc$.
:::

## The speed from energy and momentum

Often we know the energy and the momentum and want the speed. Divide $p = \gamma mv$ by $E = \gamma mc^2$:

::: derivation der:fst-velocity (The speed from the energy and the momentum)
$$
\frac{pc}{E} = \frac{\gamma mvc}{\gamma mc^2} = \frac{v}{c}.
$$ {#eq:fst-velocity}

The factor $\gamma$ and the mass both cancel.
:::

In the triangle, $v/c$ is the ratio of the side $pc$ to the side $E$. It is less than 1, because $pc < E$ when $m > 0$, and it nears 1 as $pc$ grows. This is the speed limit of @law:fst-speed-limit in a new form.

From the kinetic energy, $E = K + mc^2$, and @eq:fst-energy-momentum gives the momentum,

$$
pc = \sqrt{E^2 - (mc^2)^2} = \sqrt{K^2 + 2Kmc^2}.
$$ {#eq:fst-pc-from-k}

For $K \ll mc^2$ the first term under the root is small, and $pc = \sqrt{2Kmc^2}$, which is $p = \sqrt{2mK}$ of M1.

Particle physicists give a momentum by its value of $pc$ in MeV, and they write it as so many $\mathrm{MeV}/c$. An electron of the momentum $\qty{1}{MeV}/c$ has $pc = \qty{1}{MeV}$. @sec:fst-units gives the value in SI units.

::: example ex:fst-five-mev (An electron of 5 MeV)
An electron has the kinetic energy $K = \qty{5.00}{MeV}$. Find its energy, its momentum in $\mathrm{MeV}/c$, and its speed.

$E = K + m_\mathrm{e}c^2 = \qty{5.00}{MeV} + \qty{0.511}{MeV} = \qty{5.511}{MeV}$. By @eq:fst-pc-from-k, $pc = \sqrt{5.511^2 - 0.511^2}\ \mathrm{MeV} = \qty{5.487}{MeV}$, so $p = 5.487\ \mathrm{MeV}/c$. By @eq:fst-velocity, $v/c = 5.487/5.511 = 0.9957$. The momentum is only 0.4 percent less than $E/c$.
:::

## Zero mass

Put $m = 0$ in @eq:fst-energy-momentum and in @eq:fst-velocity:

$$
E = pc, \qquad v = c.
$$ {#eq:fst-massless}

A particle with $m = 0$ is a **massless particle**. It carries energy and momentum, with $E = pc$, and it moves at $c$, whatever its energy. It has no frame in which it is at rest, and it cannot be slowed down in vacuum; it can only be absorbed. The formulas $p = \gamma mv$ and $E = \gamma mc^2$ do not apply to it, because $\gamma$ is infinite and $m$ is zero. @eq:fst-energy-momentum and @eq:fst-velocity still apply.

This is the momentum of light of @eq:fst-light-momentum, which E1 found from Maxwell's equations with no relativity in them. Two different theories give one result. Chapter 4 shows that light comes in particles, the photons, each with the energy $h\nu$ for the frequency $\nu$. Each photon then has the momentum $h\nu/c$ by @eq:fst-massless, and Compton's experiment of Chapter 5 measures it.

::: example ex:fst-photon-momentum (A photon with the momentum of the electron)
Find the energy of a photon that has the momentum of the electron of @ex:fst-five-mev.

For the photon $E = pc = \qty{5.487}{MeV}$. The electron with the same momentum has the energy $\qty{5.511}{MeV}$, more than the photon by $\qty{0.024}{MeV}$. Its kinetic energy, $\qty{5.00}{MeV}$, is less than the energy of the photon. At this momentum the rest energy of the electron makes only a small difference to its energy.
:::

## Bodies near the speed of light

When $E \gg mc^2$, the body behaves nearly as a massless particle: $E \approx pc$, and $v$ is near $c$. How near? From @eq:fst-velocity and @eq:fst-energy-momentum, $v/c = \sqrt{1 - (mc^2/E)^2}$. For a small $x$, $\sqrt{1 - x} \approx 1 - \frac{1}{2}x$, so

$$
1 - \frac{v}{c} \approx \frac{1}{2}\left(\frac{mc^2}{E}\right)^2 \qquad (E \gg mc^2).
$$ {#eq:fst-near-c}

::: example ex:fst-fifteen-mev (The electron of 15 MeV)
How much slower than light is an electron with $K = \qty{15}{MeV}$, the last run of Bertozzi? Where does its energy go?

$E = \qty{15}{MeV} + \qty{0.511}{MeV} = \qty{15.511}{MeV}$, and by @eq:fst-near-c, $1 - v/c = \frac{1}{2}(0.511/15.511)^2 = 5.43 \times 10^{-4}$, 0.054 percent. Over $\qty{8.4}{m}$ the electron arrives $\qty{1.5e-11}{s}$ after light, too little for the oscilloscope of 1964 to see. Its energy is 30 times its rest energy, $\gamma = 30.4$, and its momentum is $p = \gamma m_\mathrm{e}v = 30.4\,m_\mathrm{e}v$. The energy goes into $\gamma$: into the momentum and the energy, which have no limit, and not into the speed, which has one.
:::

This is the answer to the question of the chapter. @fig:fst-hyperbola shows it for all momenta. For a body with mass, $E$ against $pc$ is a hyperbola that starts at $mc^2$ and approaches the line $E = pc$ of light. Far out, a large change of $E$ and $p$ is only a small change of the slope $\mathrm{d}E/\mathrm{d}p$, and that slope is the speed.

::: figure fig:fst-hyperbola {fig=q1-02-hyperbola width=0.8 alt="A plot of the energy E against p c, both in MeV from 0 to 6. A solid curve for an electron starts at 0.511 MeV on the vertical axis, curves upward, and approaches a dashed straight line E equal to p c through the origin, labelled light. A point on the curve marks the electron of 5 MeV kinetic energy at p c 5.49 MeV and E 5.51 MeV. A short tangent near the start of the curve is labelled d E over d p equal to v."}
The energy $E$ against $pc$ for an electron (solid) and for light (dashed). The curve starts at $E = m_\mathrm{e}c^2$ for $p = 0$ and approaches the line $E = pc$. The point is the electron of @ex:fst-five-mev. The slope of the curve, $\mathrm{d}E/\mathrm{d}p$, is the speed $v$; it is near $c$ on most of the curve.
:::

That the slope is the speed follows from @eq:fst-energy-momentum: $2E\,\mathrm{d}E = 2pc^2\,\mathrm{d}p$, so $\mathrm{d}E/\mathrm{d}p = pc^2/E = v$ by @eq:fst-velocity.

::: check chk:fst-energy-momentum
1. A proton has $E = 2m_\mathrm{p}c^2$. Find $pc$ in units of $m_\mathrm{p}c^2$, and $v/c$.
2. A particle has $E = \qty{10}{MeV}$ and $pc = \qty{6}{MeV}$. What is its rest energy?
3. Why can a massless particle not move slower than $c$ in vacuum?
:::
