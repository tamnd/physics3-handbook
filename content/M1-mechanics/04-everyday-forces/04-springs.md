---
title: Springs
---

In Chapter 3 you measured forces with springs, and you needed no law for it: equal stretches of equal springs gave equal forces. But one spring with a ruler is a far more useful tool, if you know how its force grows with its stretch. The rule is simple. For small stretches the force is proportional to the stretch. This rule is a model, and like the model of friction it has a range where it holds and a limit where it fails.

## Hooke's law

Hang a spring from a hook and add masses to its lower end, one at a time. Each mass hangs at rest, so the spring pulls up on it with a force equal to its weight, $mg$. Measure the stretch $x$ of the spring from its relaxed length for each load. @fig:hooke-data shows such a record.

::: figure fig:hooke-data {fig=m1-04-hooke-data width=0.9}
(a) The force on a steel spring against its stretch, for loads of 0 to 0.60 kg in steps of 50 g. A simulated run, with a reading uncertainty of 1 mm on each stretch. The line is the weighted fit to the first 11 points, with the slope $k = 24.4 \pm 0.1\ \mathrm{N/m}$. Past about 5 N the spring passes its elastic limit, and the last two points lie to the right of the line. (b) The stretch minus the stretch of the fit, in mm, with the error bars of 1 mm. The first 11 points scatter about zero within their bars.
:::

Up to about 5 N the points lie on a straight line through the origin. A double load gives a double stretch. This is the rule that [Robert Hooke]{.idx key="Hooke, Robert"} published in 1678.

::: model mod:hooke (Hooke's law) {lean="none: an empirical model of a spring; the evidence is the record of fig:hooke-data"}
**Hooke's law**: a spring whose free end is moved by $x$ from its relaxed position pulls the end back with the force
$$ F_x = -kx. $$ {#eq:hooke}
The **spring constant** $k > 0$ is a property of the spring, in N/m. The model assumes that the spring has no mass, that it is inside its [elastic limit]{.idx}, and that it is at rest or changes slowly.
:::

The minus sign gives the direction. Stretch the spring ($x > 0$) and it pulls back toward $-x$. Compress it ($x < 0$) and it pushes out toward $+x$. In both cases the force points back to the relaxed position. A stiff spring has a large $k$, and a soft spring has a small $k$. The fit in @fig:hooke-data gives $k = 24.4 \pm 0.1\ \mathrm{N/m}$ for its spring: the force increases by 24.4 N for each metre of stretch, which is 0.244 N for each centimetre.

Why does the law hold at all? A spring at its relaxed length is at equilibrium: its force there is zero. For any force that changes smoothly with $x$, the first term of its [Taylor series]{.idx} about the equilibrium is $F_x \approx F_x'(0)\,x$. So close enough to equilibrium, every smooth force is a Hooke force, with $k = -F_x'(0)$. The same argument holds for the bonds between atoms, for a stretched rubber band and for a bent ruler. This is why Hooke's law appears in so many places, and also why it holds only for small displacements.

*The elastic limit.* Past the elastic limit, the steel of the coils starts to flow. The stretch grows faster than the force, and the spring does not return to its relaxed length when you take the load off. A spring scale is useful only below this limit, and a good scale has a stop that keeps it there.

## The spring scale

A [spring scale]{.idx} is a spring with a pointer and a ruler, as in @fig:spring-scale. The spring pulls on the load, and by the third law the load pulls on the hook of the spring with the same force. The load hangs at rest, so this force equals its weight. Hooke's law makes the marks of the ruler equally spaced, so you can calibrate the scale with two loads and draw the other marks with a ruler.

::: figure fig:spring-scale {fig=m1-04-spring-scale width=0.6}
(a) A spring scale with $k = \qty{100}{N/m}$ and a load of 0.50 kg. The marks are 1 cm apart, one for each newton, and the pointer is at 4.9 N. (b) The free-body diagram of the load: the weight $\mathbf{F}_g$ and the pull of the spring $\mathbf{F}_\text{spring}$ are equal and opposite.
:::

A scale measures the force on its hook, not a mass. A scale marked in kilograms divides that force by $g = \qty{9.81}{m/s^2}$, as the bathroom scale of @sec:weight-and-normal-force does. In a lift that speeds up, or on the Moon, the same mass gives a different reading.

## Springs in series and in parallel

Two springs can share a load in two ways, as in @fig:springs-series-parallel. [In series]{.idx key="spring!in series"}, one hangs from the other. [In parallel]{.idx key="spring!in parallel"}, they hang side by side and both hold the same bar.

::: figure fig:springs-series-parallel {fig=m1-04-springs-series-parallel width=0.9}
(a) Two springs in series hold a load: both carry the full force $F$, and their stretches add. (b) Two springs in parallel hold a bar that stays level: both have the same stretch $x$, and their forces add. In each case the pair acts as one spring with the constant $k$ shown below it.
:::

*In series.* The joint between the two springs has no mass, so the net force on it must be zero. The lower spring pulls it down with $F$, so the upper spring pulls it up with $F$. Both springs carry the full force. Their stretches are $F/k_1$ and $F/k_2$, and the total stretch is their sum:
$$ \frac{F}{k} = \frac{F}{k_1} + \frac{F}{k_2}, \qquad \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}. $$ {#eq:springs-series}
The pair is softer than either spring. Two equal springs in series have half the constant of one. A long spring is softer than a short spring of the same coil, because it is many short springs in series.

*In parallel.* The bar stays level, so both springs have the same stretch $x$. Their forces add: $F = k_1 x + k_2 x$, so
$$ k = k_1 + k_2. $$ {#eq:springs-parallel}
The pair is stiffer than either spring. A car rests on four springs in parallel, one at each wheel.

::: example ex:springs-series (Two springs in series)
A spring with $k_1 = \qty{200}{N/m}$ hangs from a hook. A second spring with $k_2 = \qty{300}{N/m}$ hangs from the first, and a mass of 2.0 kg hangs at rest from the second. Find the stretch of each spring and the constant of the pair.

@fig:ex-springs-series shows the free-body diagrams. The mass is at rest, so the lower spring pulls it up with $F = mg = \qty{2.0}{kg} \times \const{g} = \qty{19.62}{N}$. The joint has no mass, so the upper spring also carries 19.62 N. The stretches are
$$ x_1 = \frac{\qty{19.62}{N}}{\qty{200}{N/m}} = \qty{9.81}{cm}, \qquad x_2 = \frac{\qty{19.62}{N}}{\qty{300}{N/m}} = \qty{6.54}{cm}. $$
<!-- phb:allow U003 the spring constants 200, 300 and 120 are in N/m, so 1/k is in m/N -->
The total stretch is 16.35 cm. @eq:springs-series gives $1/k = 1/200 + 1/300 = 1/120$, so $k = \qty{120}{N/m}$, and $\qty{19.62}{N} / \qty{120}{N/m} = \qty{16.35}{cm}$ again. The softer spring stretches more, and the pair is softer than either spring.
:::

::: figure fig:ex-springs-series {fig=m1-04-ex-springs-series width=0.8}
@ex:springs-series. (a) Two springs in series with a mass of 2.0 kg. (b) The free-body diagram of the mass: the weight of 19.6 N and the pull of the lower spring. (c) The free-body diagram of the joint, a point with no mass: the two springs pull it with equal forces.
:::

## A mass on a spring

Put a block of mass $m$ on a level table with no friction, and fix it to a wall with a spring, as in @fig:mass-on-spring. Pull the block out and let it go. The weight and the normal force cancel, and the only horizontal force is the spring force. With $x$ measured from the relaxed position, Newton's second law gives
$$ m\ddot{x} = -kx. $$ {#eq:oscillator}
You met this equation in school as the equation of [simple harmonic motion]{.idx} (S17). Its solution is a cosine.

::: derivation der:oscillator-solution (The motion of a mass on a spring)
<!-- phb:allow U003 A is the amplitude, a length, not an area -->
Try $x(t) = A\cos(\omega t - \varphi)$, with constants $A$, $\omega$ and $\varphi$. Its derivatives are $\dot{x} = -A\omega\sin(\omega t - \varphi)$ and $\ddot{x} = -A\omega^2\cos(\omega t - \varphi) = -\omega^2 x$. Put this into @eq:oscillator: $-m\omega^2 x = -kx$ for all $t$. This holds when
$$ \omega = \sqrt{\frac{k}{m}}. $$ {#eq:oscillator-omega}
<!-- phb:allow U003 A is the amplitude, a length, not an area -->
So $x(t) = A\cos(\omega t - \varphi)$ solves $m\ddot{x} = -kx$ for every [amplitude]{.idx} $A$ and every phase $\varphi$. The position and the velocity at $t = 0$ fix $A$ and $\varphi$. The motion repeats after the [period]{.idx sub="of a mass on a spring"} $T = 2\pi/\omega = 2\pi\sqrt{m/k}$.
:::

::: lean der:oscillator-solution
Lean checks this derivation for a body of mass $m > 0$ on a spring with $k > 0$ and $\omega = \sqrt{k/m}$: for each amplitude $A$ and phase $\varphi$, the motion $x(t) = A\cos(\omega t - \varphi)$ satisfies $m\ddot{x} = -kx$ at each time $t$. It also shows that this motion satisfies the equation of motion of the harmonic oscillator of Physlib (ClassicalMechanics.HarmonicOscillator). Lean does not show that each solution has this form; that step needs the uniqueness of the solution for a given start, which Volume M2 takes up.
:::

::: derivation der:oscillator-units (The unit of the angular frequency)
The spring constant has the unit $\mathrm{N/m} = \mathrm{kg\,m\,s^{-2}/m} = \mathrm{kg\,s^{-2}}$. So $k/m$ has the unit $\mathrm{s^{-2}}$, and $\omega = \sqrt{k/m}$ has the unit $\mathrm{s^{-1}}$. Then $\omega t$ has no unit, as the argument of a cosine must, and $T = 2\pi/\omega$ is a time.
:::

::: lean der:oscillator-units
Lean checks the dimensions with the dimensions of Physlib: $k$ has the dimension $MT^{-2}$ of a force over a length, so $\omega = \sqrt{k/m}$ has the dimension $T^{-1}$, and the phase $\omega t$ has no dimension.
:::

::: figure fig:mass-on-spring {fig=m1-04-mass-on-spring width=1.0}
(a) A block on a table with no friction, fixed to a wall by a spring, with the free-body diagram at the stretch $x$: the weight, the normal force and the spring force $-kx$. (b) The position against time for $m = \qty{0.50}{kg}$, $k = \qty{20}{N/m}$, released from rest at $x = \qty{5}{cm}$: $x = A\cos\omega t$ with $\omega = \qty{6.32}{s^-1}$ and $T = \qty{0.99}{s}$.
:::

The period does not depend on the amplitude. A heavy block swings slowly and a stiff spring swings fast, as $T = 2\pi\sqrt{m/k}$ says. For the block of @fig:mass-on-spring, $\omega = \sqrt{20/0.50}\ \mathrm{s^{-1}} = \qty{6.32}{s^-1}$ and $T = \qty{0.99}{s}$. A mass that hangs from a vertical spring swings with the same period about its new position of rest, which is lower by $mg/k$. Volume M2 studies oscillations in full: damping, driving, resonance and waves.

::: check chk:springs
1. A spring stretches 4.0 cm under a load of 0.20 kg. Find its spring constant.
2. You cut this spring into two equal halves. What is the constant of each half?
3. The two halves hang side by side and hold one bar. What is the constant of the pair?
4. A mass of 0.20 kg swings on the whole spring. Find the period.
:::
