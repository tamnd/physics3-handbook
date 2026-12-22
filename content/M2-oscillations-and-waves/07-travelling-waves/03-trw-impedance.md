---
title: Impedance
---

Shake the end of a thin cord, and then the end of a heavy rope, in the same rhythm. Both push back on your hand, and the heavy rope pushes back harder. In this section we find how hard. The answer is one number for each string, its impedance. The impedance sets the power that a source puts into a string, and @sec:trw-reflection shows that it also decides what happens where two strings meet.

## Driving the end of a string

Put the end of a long string at $x = 0$, on a [light ring]{.idx key="ring on a smooth pole"} that slides on a smooth pole (@fig:trw-drive-end). A hand moves the ring up and down with the velocity $w(t)$. The string is so long that no wave comes back from its far end, so the string carries one wave, $y = f(x - vt)$, which moves away from the hand.

::: figure fig:trw-drive-end {fig=m2-07-drive-end width=1}
(a) The end of a long string is a light ring on a smooth pole. A hand moves the ring with the velocity $w$, and a wave moves away from the ring at the speed $v$. (b) The force of the hand against the velocity of the ring.
:::

::: derivation der:trw-impedance (The force on the end of a string)
The string pulls on the ring along the string, with the tension $F_\mathrm{T}$. Its part along $y$ is $F_\mathrm{T}\,\partial y/\partial x$, taken at $x = 0$. The ring has no mass, so the net force on it is zero, and the hand must exert the force
$$ F = -F_\mathrm{T}\,\frac{\partial y}{\partial x}\bigg|_{x = 0} . $$
The ring moves with the string, so $w = \partial y/\partial t$ at $x = 0$. For a wave that moves to the right, $\partial y/\partial x = -(1/v)\,\partial y/\partial t$. So $F = (F_\mathrm{T}/v)\,w$.
:::

::: lean der:trw-impedance
Lean checks this derivation for $\mu > 0$, $v > 0$ and $F_\mathrm{T} = \mu v^2$. For a wave $y = f(x - vt)$ with a differentiable $f$, it shows that $-F_\mathrm{T}\,\partial y/\partial x = (F_\mathrm{T}/v)\,\partial y/\partial t$ at each point and time. It also shows @eq:trw-z.
:::

The force of the hand is proportional to the velocity of the ring, at each instant and for any shape of the wave:
$$ F = Z w . $$ {#eq:trw-impedance}

::: definition def:trw-impedance (Mechanical impedance)
The **mechanical impedance** $Z$ of a string is the force needed to move its end divided by the velocity of the end, for a wave that moves away from the end. For a string with the tension $F_\mathrm{T}$ and the mass per length $\mu$,
$$ Z = \frac{F_\mathrm{T}}{v} = \sqrt{F_\mathrm{T}\mu} = \mu v . $$ {#eq:trw-z}
:::

The three forms are equal because $v = \sqrt{F_\mathrm{T}/\mu}$. The unit of $Z$ is $\mathrm{N/(m/s)} = \mathrm{kg/s}$. A string with more tension or more mass per length has a larger impedance: it is harder to move.

@fig:trw-drive-end (b) shows that the string acts on the hand like a [dashpot]{.idx}. A dashpot with the constant $b$ needs the force $bw$ to move it at the velocity $w$ (@eq:dmp-linear-drag), and the string needs $Zw$. The hand does work at the rate
$$ P = Fw = Z w^2 . $$
For a dashpot this power becomes heat. For a string it goes away along the string as the energy of the wave. The two agree: with $w = \partial y/\partial t$, $Zw^2 = \mu v\,(\partial y/\partial t)^2 = v\,u$ by @eq:trw-energy-equal, which is @eq:trw-power-u again. For a harmonic motion of the end, the velocity has the amplitude $\omega A$, and the mean power is $\tfrac12 Z\omega^2A^2$, as in @eq:trw-power-harmonic.

The string does not know what moves its end. It needs the force $Zw$ from a hand, a motor or another string. The reverse is also true. If a dashpot with $b = Z$ holds the end of a string, it pushes on the end exactly as more string would. A wave that reaches the dashpot then goes into it as if the string went on, and nothing comes back. @sec:trw-reflection checks this.

::: example ex:trw-guitar-z (The impedance of a guitar string)
The [plain steel string]{.idx key="guitar string"} of @ex:weq-guitar has $\mu = \qty{5.55e-4}{kg/m}$ and $F_\mathrm{T} = \qty{70}{N}$. Find its impedance. A driver moves one end of it up and down at a velocity of amplitude \qty{0.20}{m/s}. Assume that no wave comes back from the far end. Find the amplitude of the force on the string, and the mean power that goes into it.

*Solution.* By @eq:trw-z,
$$ Z = \sqrt{F_\mathrm{T}\mu} = \sqrt{(\qty{70}{N})\,(\qty{5.55e-4}{kg/m})} = \qty{0.197}{kg/s} . $$
The force has the amplitude $Zw_0 = (\qty{0.197}{kg/s})\,(\qty{0.20}{m/s}) = \qty{0.039}{N}$, about the weight of \qty{4}{g}. The mean of $w^2$ is $\tfrac12 w_0^2$, so the mean power is
$$ \langle P \rangle = \frac12 Z w_0^2 = \frac12\,(\qty{0.197}{kg/s})\,(\qty{0.20}{m/s})^2 = \qty{3.9e-3}{W} . $$
A string has a small impedance, so it takes little power from the hand. For the same reason it gives little power to the air, and a guitar needs a [body]{.idx key="guitar!body"} to make a loud sound. Chapter 8 returns to this.
:::

::: check chk:trw-impedance
1. Find the impedance of the rope of @ex:trw-rope-power in two ways, from $\sqrt{F_\mathrm{T}\mu}$ and from $\mu v$.
2. Two strings have the same tension. One has four times the mass per length of the other. Compare their wave speeds and their impedances.
3. Show that the unit of $\sqrt{F_\mathrm{T}\mu}$ is $\mathrm{kg/s}$.
4. A long string with $Z = \qty{0.50}{kg/s}$ is driven at its end. At one instant the end moves at \qty{0.30}{m/s}. Find the force on the end and the power that goes into the string at that instant.
:::
