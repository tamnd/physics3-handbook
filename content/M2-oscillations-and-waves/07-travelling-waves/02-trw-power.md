---
title: Power and intensity
---

When there is no hose, people stand in a row and pass buckets of water to a fire from hand to hand. Nobody walks, and still the water arrives. A string passes on the energy of @sec:trw-energy in the same way. Each piece does work on the next one, so some force must act between them. In this section we find that force and the rate at which it does work, the power of the wave. Then we take the same idea to waves in space.

## The force that carries the energy

Look at one point $x$ of a string that carries a wave. The string on the left of the point pulls on the string on the right with the tension $F_\mathrm{T}$, along the string. This pull is the only force between the two parts, so all the energy that flows past $x$ is work done by it.

::: derivation der:trw-power (The power that crosses a point)
At $x$ the string has the slope $\partial y/\partial x$. The pull of the left part on the right part points along the string, toward the left. Its part along $x$ is $-F_\mathrm{T}$, and its part along $y$ is $-F_\mathrm{T}\,\partial y/\partial x$ for small slopes (@fig:trw-end-force). The point moves only along $y$, with the velocity $\partial y/\partial t$. Power is force times velocity (@eq:power-force-velocity), so the left part does work on the right part at the rate
$$ P = -F_\mathrm{T}\,\frac{\partial y}{\partial x}\,\frac{\partial y}{\partial t} . $$ {#eq:trw-power}
The part $-F_\mathrm{T}$ along $x$ does no work, because the point does not move along $x$.
:::

::: lean der:trw-power
Lean takes @eq:trw-power as the definition of $P$. For $v \ne 0$, $F_\mathrm{T} = \mu v^2$ and a wave $y = f(x - vt)$ with a differentiable $f$, it shows that $P = v(u_K + u_U)$, which is @eq:trw-power-u. For $\omega \ne 0$ and the harmonic wave $y = A\cos(\omega x/v - \omega t)$, it finds the two partial derivatives. With the integral of Mathlib over one period from any start, it then shows @eq:trw-power-harmonic.
:::

The **power of a wave** $P$ at a point is the energy that the wave carries past the point in each second.

::: figure fig:trw-end-force {fig=m2-07-end-force width=0.45}
A pulse moves to the right. At a point on its front the left part of the string pulls on the right part with the tension, along the string. Compare the direction of the vertical part of the pull with the direction in which the point moves.
:::

On the front of a pulse that moves to the right, the string slopes down, so $\partial y/\partial x < 0$, and the vertical pull $-F_\mathrm{T}\,\partial y/\partial x$ points up. The point moves up too, because the pulse is about to arrive. Force and velocity point the same way, so $P > 0$ and the [energy flows]{.idx key="energy flow in a wave"} to the right, with the pulse. On the back of the pulse both signs change, and $P$ is again positive.

For a wave $y = f(x - vt)$ that moves to the right, $\partial y/\partial t = -v\,\partial y/\partial x$, and @eq:trw-power becomes $P = F_\mathrm{T}v\,(\partial y/\partial x)^2$. By @eq:trw-energy-equal this is
$$ P = v\,u . $$ {#eq:trw-power-u}
This result has a simple picture. The energy moves with the shape, at the speed $v$. In the time $\mathrm{d}t$ the energy on the length $v\,\mathrm{d}t$ crosses the point, and this energy is $u\,v\,\mathrm{d}t$.

For a harmonic wave, @eq:trw-energy-harmonic gives the mean power
$$ \langle P \rangle = \frac12\,\mu v\,\omega^2 A^2 . $$ {#eq:trw-power-harmonic}
The power grows as the square of the amplitude and as the square of the frequency.

::: example ex:trw-rope-power (The power of a wave on a rope)
A rope of $\mu = \qty{0.20}{kg/m}$ is pulled with $F_\mathrm{T} = \qty{40}{N}$. You shake its end up and down at $f = \qty{5.0}{Hz}$ with the amplitude $A = \qty{1.0}{cm}$. The rope is long, so no wave comes back. Find the wave speed, the mean energy per length and the mean power that you put into the rope.

*Solution.* The wave speed is
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \sqrt{\frac{\qty{40}{N}}{\qty{0.20}{kg/m}}} = \qty{14.1}{m/s} . $$
The angular frequency is $\omega = 2\pi f = \qty{31.4}{rad/s}$. By @eq:trw-energy-harmonic,
$$ \langle u \rangle = \frac12\,(\qty{0.20}{kg/m})\,(\qty{31.4}{rad/s})^2\,(\qty{0.010}{m})^2 = \qty{9.86e-3}{J/m} . $$
By @eq:trw-power-u, the mean power is
$$ \langle P \rangle = v\,\langle u \rangle = (\qty{14.1}{m/s})\,(\qty{9.86e-3}{J/m}) = \qty{0.139}{W} . $$
Your hand does work at this rate. The wave carries the energy away from your hand at the speed of the wave, and the rope stores \qty{9.86e-3}{J} on each metre that the wave has reached.
:::

@fig:trw-power-scaling shows the two squares. To send twice the power along the same rope, you can make the amplitude larger by $\sqrt{2}$, or shake faster by $\sqrt{2}$. A rope with more tension or more mass per length also takes more power for the same motion, because $\mu v = \sqrt{F_\mathrm{T}\mu}$. @sec:trw-impedance gives this product a name.

::: figure fig:trw-power-scaling {fig=m2-07-power-scaling width=1}
The mean power of the wave of @ex:trw-rope-power. (a) Against the amplitude, at the frequency of the example. (b) Against the frequency, at the amplitude of the example. The dot is the example in both panels.
:::

## Intensity

A wave in space spreads its power over an area. Sound in a tube spreads it over the cross-section of the tube. The **intensity** is the power that crosses a surface at right angles to the wave, per area of the surface:
$$ I = \frac{P}{S} . $$ {#eq:trw-intensity}
Its unit is $\mathrm{W/m^2}$.

A [longitudinal wave in a rod]{.idx key="rod!longitudinal wave in"} of the cross-section $A_\mathrm{c}$ follows from the string by two changes. The mass per length $\mu$ becomes $\rho A_\mathrm{c}$, and the tension $F_\mathrm{T}$ becomes $YA_\mathrm{c}$, so that the speed is $\sqrt{Y/\rho}$ as in @eq:weq-rod-speed. The displacement is now the shift $s$ of each slice along the rod. With these changes @eq:trw-power-harmonic gives $\langle P \rangle = \tfrac12\rho A_\mathrm{c} v\,\omega^2 s_0^2$, where $s_0$ is the amplitude of the shift. Divide by $A_\mathrm{c}$:
$$ \langle I \rangle = \frac12\,\rho v\,\omega^2 s_0^2 . $$
The area has dropped out. Sound in air has the same form, with the density of air and the speed of sound in air. A small source spreads its power over [larger and larger spheres]{.idx key="intensity!of a small source"}, so its intensity falls with the distance. Chapter 11 finds how it falls.

::: check chk:trw-power
1. A wave moves to the left, $y = g(x + vt)$. Show that @eq:trw-power gives $P < 0$, and say what the sign means.
2. In @ex:trw-rope-power, you double the amplitude and halve the frequency. Find the new mean power.
3. A string carries a pulse to the right. At the top of the pulse, what is the power that crosses the string there?
4. A steel rod carries a longitudinal wave of \qty{1.0}{kHz} with the amplitude $s_0 = \qty{1.0e-9}{m}$. Steel has $\rho = \qty{7.85e3}{kg/m^3}$ and $v = \qty{5.05e3}{m/s}$. Find the mean intensity.
:::
