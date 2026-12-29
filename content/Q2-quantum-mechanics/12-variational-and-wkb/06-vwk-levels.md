---
title: Counting waves between turning points
---

A string sounds only at tones whose waves fit between its two ends. With the WKB wave you can do the same count for a particle in any smooth valley. You need the phase from one end to the other, and a rule for what happens at the ends.

## Two hard walls

Take a box with walls that nothing can enter. Its floor may go up and down. The wave function is zero at both walls, so between them the phase must grow by a whole number of half turns, $n\pi$:
$$ \int_{x_1}^{x_2}p(x)\,\mathrm{d}x = n\,\pi\hbar , \qquad n = 1, 2, 3, \dots $$ {#eq:vwk-hard}
For a flat floor $p$ is constant, and this gives $p = n\pi\hbar/L$. These are the exact levels of the box. For the sloping floor of Chapter 2 it gives $\qty{9.14}{eV}$ for the state number 8, the same as the computer (@ex:sst-ramp).

## A soft wall is a little further out

At a turning point there is no wall. The particle comes to rest on a slope, and its wave leaks a little beyond. So the wave does not have to be zero at $x_2$. It has a little more room, @fig:vwk-turning. How much more?

::: derivation der:vwk-quarter (The share of a soft wall)
*Every soft wall is alike.* Close to $x_2$ the potential is nearly a straight slope with the force $F$, so $U - E = F(x - x_2)$. Measure the distance from the turning point in the length
$$ \ell = \left(\frac{\hbar^2}{2mF}\right)^{1/3} , \qquad s = \frac{x - x_2}{\ell} . $$ {#eq:vwk-soft-length}
Then the Schrödinger equation is $\psi'' = s\,\psi$. It contains no number of the problem any more. So one and the same curve fits every soft wall, only stretched. Its name is the Airy function (math3:N4).

*Far from the wall.* Some way down the slope this curve is a WKB wave. Count its phase from the turning point:
$$ \psi \approx \frac{C}{\sqrt{p}}\,\sin\left(\frac1\hbar\int_{x}^{x_2}p\,\mathrm{d}x' + \beta\right) . $$ {#eq:vwk-soft-wall}
For a hard wall $\beta$ is zero. For a soft wall it is some fixed angle, and it is the same for every soft wall.

*Close the wave.* A valley has a soft wall on each side. The wave from the left end and the wave from the right end must be the same wave. This works only if the phase between the ends and the two shares $\beta$ add up to $n\pi$.

*Take the angle from a problem you know.* For the oscillator the integral of $p$ is half the area of an ellipse, $\pi E/\omega$. Its levels are $\hbar\omega$ times $\frac12, \frac32, \frac52, \dots$ (@eq:qho-levels). So the phase is $\pi E/\hbar\omega = (n - \frac12)\pi$, if you count from $n = 1$. The two walls have to supply the missing $\frac12\pi$. Each of them gives
$$ \beta = \frac{\pi}{4} . $$
:::

An angle of $\pi/4$ is an eighth of a full turn. So a soft wall acts like a hard wall that stands an eighth of a wavelength further out. With this share you can count in every valley:
$$ \int_{x_1}^{x_2}\sqrt{2m\,\bigl(E - U(x)\bigr)}\;\mathrm{d}x = \left(n - \tfrac12\right)\pi\hbar , \qquad n = 1, 2, 3, \dots $$ {#eq:vwk-rule}
Here $n$ is the number of humps, as in Chapter 2. The rule holds for two soft walls. @tbl:vwk-walls lists the other cases.

| Walls | The phase $\frac1\hbar\int p\,\mathrm{d}x$ | Example |
| --- | --- | --- |
| two hard walls | $n\pi$ | a box |
| one hard and one soft wall | $\left(n - \frac14\right)\pi$ | a ball on a floor |
| two soft walls | $\left(n - \frac12\right)\pi$ | a mass on a spring |

: The condition for a level. Each soft wall takes $\frac14\pi$ off. {#tbl:vwk-walls}

::: figure fig:vwk-close {fig=q2-12-close width=1 interactive=vwk-phase}
The WKB wave from the left end (black) and from the right end (red) of one valley, at three energies. (a) Below the third level the two waves do not fit together. (b) At the level they are one wave. (c) Above it they miss each other again. On the web page you choose the energy and the shape of the valley.
:::

## An electron in a wedge

The rule is exact for the box and for the oscillator. This is a gift of these two problems. Now try it where it has to work.

::: example ex:vwk-wedge (An electron in a wedge)
The potential is $U = F|x|$ with $F = \qty{1.0}{eV/nm}$. So a constant force pulls the electron back to the middle from both sides. Find the first levels.

*Phase.* The turning points are at $\pm E/F$. Both halves give the same integral:
$$ 2\int_0^{E/F}\sqrt{2m(E - Fx)}\,\mathrm{d}x = \frac{4\sqrt{2m}}{3F}\,E^{3/2} . $$

*Rule.* Set this equal to $(n - \frac12)\pi\hbar$ and solve for the energy:
$$ E_n = \left[\frac{3\pi}{4}\left(n - \frac12\right)\right]^{2/3}\left(\frac{\hbar^2F^2}{2m}\right)^{1/3} . $$

*Numbers.* $\hbar^2/2m = \qty{0.0381}{eV.nm^2}$, so the last factor is $0.0381^{1/3} = \qty{0.3365}{eV}$. For $n = 1, 2, 3, 4$ the rule gives 0.375, 0.781, 1.098 and $\qty{1.373}{eV}$.

*Compare.* A computer finds 0.343, 0.787, 1.093 and $\qty{1.376}{eV}$. The lowest level is 9 percent too high. All others are right to better than 1 percent.
:::

::: figure fig:vwk-levels {fig=q2-12-levels width=1}
The error of the WKB levels in percent, for three valleys. The oscillator has no error. For the other two the error falls quickly as the number of humps grows. It is large only for the lowest level.
:::

@fig:vwk-levels gives the same picture for two valleys. For $U \propto x^4$ the lowest level is off by 18 percent, the second by 1.3 and the fifth by 0.2. A high state has many waves between its walls, so the wavelength changes little from one to the next. For the ground state half a wave has to do everything. This is the opposite of the last sections: the variational method is best for the ground state, and WKB is best for high states. The two methods share the work.

## Each state takes the area h

There is a picture behind the rule. Draw the motion in the plane of place and momentum. A particle that runs to and fro in a valley goes around a closed curve there. The upper half is $p(x)$, the lower half is $-p(x)$. The area inside is twice the integral in @eq:vwk-rule, so
$$ \oint p\,\mathrm{d}x = \left(n - \tfrac12\right)h . $$ {#eq:vwk-area}

::: figure fig:vwk-area {fig=q2-12-area width=1}
The first four levels as closed curves in the plane of place and momentum. (a) A mass on a spring. (b) The wedge of @ex:vwk-wedge. Between two neighbouring curves lies the area $h$, whatever the shape of the valley.
:::

From one level to the next the area grows by $h$, @fig:vwk-area. You saw this for the spring in Chapter 4 (@fig:qho-phase), and now you know that it holds in every smooth valley. So you can count states without solving anything. Take the area in the plane, divide by $h$, and you have their number.

The picture also gives the *distance* of the levels. Let the energy grow by a little, $\Delta E$. At each place the momentum grows by $\Delta E/v$, because $\mathrm{d}E/\mathrm{d}p = v$. So the area grows by $\Delta E\oint\mathrm{d}x/v$. The integral adds up the time for each piece of the way, and this is the period $T$ of the motion. For one step the area must grow by $h$, so
$$ E_{n+1} - E_n \approx \frac{h}{T} = hf . $$ {#eq:vwk-spacing}
A particle that runs to and fro $f$ times a second has levels at the distance $hf$. The atoms of Bohr had this property for large orbits (@sec:bhr-limits). Here it comes out as a general law. For high levels quantum mechanics and the old mechanics give the same frequencies.

::: check chk:vwk-levels
1. Why does a soft wall lower the levels compared with a hard wall at the same turning point?
2. A valley has a hard wall on the left and a soft one on the right. How large is the phase between them for the fifth state, in units of $\pi$?
3. In the wedge the period of the motion grows with the energy. What does @eq:vwk-spacing say about the distance of the levels? Check it with the numbers of @ex:vwk-wedge.
:::
