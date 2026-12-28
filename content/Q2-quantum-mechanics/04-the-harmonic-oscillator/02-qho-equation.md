---
title: The equation without units
---

Now the swing gets its wave function. We could solve the equation for carbon monoxide, and then again for the next molecule and for an atom in a trap. It is better to solve it once. In this section the units drop out, and one equation is left for all springs. Its lowest state is a gift.

## The equation

A particle of the mass $m$ sits on a spring with the angular frequency $\omega$. For a molecule read $\mu$ for $m$. With $k = m\omega^2$ the time-independent Schrödinger equation (@eq:sst-tise) is
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + \tfrac12m\omega^2x^2\,\psi = E\,\psi . $$ {#eq:qho-tise}
A system with this equation is a **quantum harmonic oscillator**. There are no walls. The potential energy grows without limit on both sides, so every state is bound.

The equation contains three constants: $\hbar$, $m$ and $\omega$. Only one length can be made from them, and only one energy. The length is
$$ x_0 = \sqrt{\frac{\hbar}{m\omega}} . $$ {#eq:qho-length}
You can check the units. $\hbar$ is in $\unit{kg.m^2/s}$, and division by a mass and by a frequency leaves $\unit{m^2}$. The energy is $\hbar\omega$. Whatever the levels are, they must be pure numbers times $\hbar\omega$, and the waves must have a width of about $x_0$.

| Oscillator | Mass | $\omega/2\pi$ | $\hbar\omega$ | $x_0$ |
| --- | --- | --- | --- | --- |
| the bond of carbon monoxide | $\qty{6.86}{u}$ | $\qty{65}{THz}$ | $\qty{0.269}{eV}$ | $\qty{4.8}{pm}$ |
| an electron in a small trap in a crystal | $0.067\,m_\mathrm{e}$ | $\qty{0.73}{THz}$ | $\qty{3.0}{meV}$ | $\qty{19}{nm}$ |
| a calcium ion in a trap | $\qty{40.0}{u}$ | $\qty{1.0}{MHz}$ | $\qty{4.1}{neV}$ | $\qty{16}{nm}$ |
| a gram on a soft spring | $\qty{1.0}{g}$ | $\qty{1.0}{Hz}$ | $\qty{4.1e-15}{eV}$ | $\qty{1.3e-16}{m}$ |

: Four springs. The warmth of a room is about $\qty{0.026}{eV}$ for each kind of motion. {#tbl:qho-scales}

@tbl:qho-scales shows the range. For the molecule $\hbar\omega$ is ten times the warmth of a room, so the steps show even in warm gas. For the gram on a spring the length $x_0$ is smaller than a proton. No one will ever see its steps.

## Dropping the units

Measure lengths in $x_0$ and energies in $\hbar\omega$. We write $\xi$ (xi) for the length and $\varepsilon$ (epsilon) for the energy:
$$ \xi = \frac{x}{x_0} , \qquad \varepsilon = \frac{E}{\hbar\omega} . $$

::: derivation der:qho-units (One equation for all springs)
Put $x = x_0\xi$ into @eq:qho-tise. Each derivative with respect to $x$ gives a factor $1/x_0$. In front of the second derivative stands $\hbar^2/(2mx_0^2)$, and with $x_0^2 = \hbar/(m\omega)$ this is $\frac12\hbar\omega$. In front of $\xi^2\psi$ stands $\frac12m\omega^2x_0^2$, and this is $\frac12\hbar\omega$ too. So
$$ -\tfrac12\hbar\omega\,\frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} + \tfrac12\hbar\omega\,\xi^2\,\psi = E\,\psi . $$
Divide by $\frac12\hbar\omega$ and put the second derivative on one side.
:::

The result has no constant of nature left in it:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} = \bigl(\xi^2 - 2\varepsilon\bigr)\,\psi . $$ {#eq:qho-unitless}
A molecule and an ion in a trap have the same wave functions. Only the scale on the axis is different.

## What far away demands

Go far out, where $\xi$ is large. There $\xi^2$ is much larger than $2\varepsilon$, whatever the energy is. So the tails obey $\psi'' \approx \xi^2\psi$. In a finite well the tail was $e^{-\kappa x}$ with a constant $\kappa$ (@sec:sst-finite-well). Here the potential climbs higher and higher, so the tail must fall faster and faster. Try $e^{-\xi^2/2}$:
$$ \frac{\mathrm{d}}{\mathrm{d}\xi}\,e^{-\xi^2/2} = -\xi\,e^{-\xi^2/2} , \qquad \frac{\mathrm{d}^2}{\mathrm{d}\xi^2}\,e^{-\xi^2/2} = \bigl(\xi^2 - 1\bigr)\,e^{-\xi^2/2} . $$ {#eq:qho-tail}
For large $\xi$ the 1 does not matter, and this is the tail we wanted. The function $e^{+\xi^2/2}$ would also do, with $\xi^2 + 1$. But it grows beyond all bounds, and it would put the particle at infinity. A state must not contain any of it.

## The lowest state for nothing

Now look at @eq:qho-tail again. It says more than we asked. Compare it with @eq:qho-unitless: the two agree at every place, not only far out, if $2\varepsilon = 1$. So $e^{-\xi^2/2}$ is an exact solution. It has no node, and by the rule of @sec:sst-shape the state without a node is the lowest one. Its energy is
$$ E_0 = \tfrac12\hbar\omega . $$ {#eq:qho-ground}
The wave function is a Gaussian, @fig:qho-ground. Compare it with @eq:wfn-gaussian, and you have its spread and its norm:
$$ \psi_0(x) = \frac{1}{(\pi x_0^2)^{1/4}}\,e^{-x^2/(2x_0^2)} , \qquad \Delta x = \frac{x_0}{\sqrt2} . $$ {#eq:qho-psi0}

::: figure fig:qho-ground {fig=q2-04-ground width=0.9}
The lowest state of every spring: the wave function $\sqrt{x_0}\,\psi_0$ (solid) and the density $x_0\psi_0^2$ (dashed). At $x = \pm x_0$ (dotted) a ball with this energy would turn back, and there the solid curve changes from bending down to bending up.
:::

This is the answer to a question from the start of the chapter. In its lowest state the particle is most often near the middle. For carbon monoxide $E_0 = \qty{0.135}{eV}$ and $\Delta x = \qty{3.4}{pm}$. So the length of the bond has a spread of 3 %, even when the molecule has given away all the energy it can.

## Why it never rests

Why is the lowest energy not zero? A ball at rest at the bottom has no energy at all. For that it must have a sharp place and a sharp momentum at the same time, and no wave has both. We can turn this into a number.

::: derivation der:qho-cheapest (The cheapest compromise)
Take any state with the mean position 0 and the mean momentum 0. Let $s$ be the spread of its position. The mean potential energy is $\frac12m\omega^2\langle x^2\rangle = \frac12m\omega^2s^2$. A narrow wave is cheap here.

By the uncertainty relation the spread of the momentum is at least $\hbar/(2s)$. So the mean kinetic energy $\langle p^2\rangle/2m$ is at least $\hbar^2/(8ms^2)$. Here a wide wave is cheap.

Call the two parts $a$ and $b$. For any two positive numbers $a + b \ge 2\sqrt{ab}$, because $(\sqrt a - \sqrt b)^2$ is not negative. The product $ab$ is $\hbar^2\omega^2/16$, and $s$ has dropped out of it.
:::

So for every state, of any shape,
$$ \langle E\rangle \ge \frac{\hbar^2}{8ms^2} + \tfrac12m\omega^2s^2 \ge \tfrac12\hbar\omega . $$ {#eq:qho-floor}
The two parts are equal for $s = x_0/\sqrt2$, and the Gaussian of @eq:qho-psi0 has this spread. It is the best compromise there is, @fig:qho-costs. Squeeze the wave, and the motion costs more. Spread it out, and the spring costs more. This lowest energy is the zero-point energy that you met in Q1.

::: figure fig:qho-costs {fig=q2-04-costs width=0.9}
The energy of a wave of the width $s$ on a spring: the least cost of its motion (dashed), the cost of the spring (dotted) and the sum (solid). The dot is the lowest state.
:::

## A bond that is harder to break

Can one see the zero-point energy? Light shows only the differences of levels, and in a difference it drops out. But hydrogen helps. The molecules $\mathrm{H_2}$ and $\mathrm{D_2}$ have the same electrons, and the same well. D is the heavy hydrogen, with a neutron in its nucleus. Its reduced mass is twice as large, so its $\omega$ is smaller by about $\sqrt2$, and its lowest level lies deeper in the well, @fig:qho-bonds.

::: figure fig:qho-bonds {fig=q2-04-bonds width=1}
One well for two molecules [@huber1979]. The curve is a model with the measured stiffness and depth (@eq:qho-morse). (a) The arrows show the energy that breaks the molecule, starting from its lowest level: $\qty{4.48}{eV}$ for $\mathrm{H_2}$ and $\qty{4.56}{eV}$ for $\mathrm{D_2}$. (b) The bottom of the well with the two lowest levels.
:::

If the atoms could rest at the bottom, both molecules would need the same energy to break. Measured are $\qty{4.478}{eV}$ for $\mathrm{H_2}$ and $\qty{4.556}{eV}$ for $\mathrm{D_2}$, a difference of $\qty{0.078}{eV}$ [@huber1979]. Now compute it. The small swings have $\hbar\omega = \qty{0.546}{eV}$ and $\qty{0.386}{eV}$. Half of the difference is $\qty{0.080}{eV}$. The agreement is good to 2 %, and the rest is again the fault of the parabola.

The heavier hydrogen sits deeper and holds more firmly. Chemists use this. A reaction that breaks a bond to hydrogen often slows down when they put in the heavy one.

::: check chk:qho-equation
1. You make a spring four times as stiff and keep the mass. What happens to the zero-point energy and to $x_0$?
2. An electron in a trap is in its lowest state. Its wave function falls to $1/e$ of its top at $\qty{14}{nm}$ from the middle. Find $x_0$ and $E_0$. Use $\hbar^2/m_\mathrm{e} = \qty{0.0762}{eV.nm^2}$.
3. "At absolute zero all motion stops." Correct this sentence for a molecule of carbon monoxide.
:::
