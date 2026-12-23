---
title: The plucked string
---

Pluck a guitar string close to the bridge and it sounds bright and thin. Pluck it at the middle and it sounds round and hollow. The string, its tension and its pitch are the same, so only the shape of the start has changed. Separation explains the difference. The modes of a string ring instead of fading, and the place of the pluck sets how much each one rings.

## Modes that ring

The string of Chapter 6 obeys the wave equation @eq:pde-wave, $\partial^2 u/\partial t^2 = c^2\,\partial^2 u/\partial x^2$, with both ends fixed. The product guess $u = X(x)\,G(t)$ splits it as before:
$$ \frac{G''(t)}{c^2\,G(t)} = \frac{X''(x)}{X(x)} = -k^2 . $$
The ends give the same shapes as on the cold rod, $X_n = \sin(n\pi x/L)$. The time equation is now $G'' = -c^2k^2 G$, with a second derivative, so it describes an oscillator and not a decay. Each mode swings at its own angular frequency:
$$ u_n(x, t) = \sin\frac{n\pi x}{L}\,\bigl(A_n\cos\omega_n t + B_n\sin\omega_n t\bigr) , \qquad \omega_n = \frac{n\pi c}{L} , \qquad f_n = \frac{nc}{2L} . $$ {#eq:sep-string-modes}
The frequencies are whole multiples of $f_1 = c/(2L)$, the harmonics of M2, Chapter 8. On the rod the rate grew as $n^2$, but here the frequency grows as $n$. On the rod one time derivative balances two space derivatives, and on the string two balance two. The top string of a guitar, with $c = \qty{427.20}{m/s}$ on \qty{0.648}{m} (@ex:pde-guitar), rings at \qty{329.63}{Hz}, \qty{659.26}{Hz}, \qty{988.89}{Hz} and so on.

## The pluck as a sine series

A pluck pulls the string aside at one point and lets it go from rest. The start is a triangle of height $h$ with its corner at $x = d$, and the velocity is zero, so all the $B_n$ vanish. The $A_n$ are the sine weights of the triangle, from @eq:sep-coefficients. The tent of @ex:sep-tent was the case $d = L/2$, and the same integration by parts, on each side of the corner, gives for any $d$,
$$ A_n = \frac{2hL^2}{n^2\pi^2\,d(L - d)}\,\sin\frac{n\pi d}{L} . $$ {#eq:sep-pluck}
The string then moves as $u(x, t) = \sum A_n \sin(n\pi x/L)\cos\omega_n t$. Every mode with a node at the pluck has $\sin(n\pi d/L) = 0$, so it is missing. A pluck at the middle has no even modes, and a pluck at a fifth of the length has no fifth, tenth or fifteenth mode.

::: example ex:sep-fifth (A pluck at a fifth of the string)
The top string of a guitar, \qty{0.648}{m} long, is plucked \qty{12.96}{cm} from the bridge, at $d = L/5$, to the height $h = \qty{2.0}{mm}$. Find the weights of its first and third modes, and their ratio.

*Estimate.* A pluck near one end puts the corner off the middle, so the first mode carries less of the shape than for the tent. The weights fall roughly as $1/n^2$, so the third mode should be about a tenth or a fifth of the first.

*Solution.* With $d = L/5$, $d(L - d) = 4L^2/25$, and @eq:sep-pluck becomes $A_n = (25h/(2n^2\pi^2))\sin(n\pi/5)$. So
$$ A_1 = \frac{25 \times \qty{2.0}{mm}}{2\pi^2}\,\sin 36^\circ = \qty{1.4889}{mm} , \qquad A_3 = \frac{25 \times \qty{2.0}{mm}}{18\pi^2}\,\sin 108^\circ = \qty{0.26767}{mm} . $$
Their ratio is $A_3/A_1 = 0.17978$.

*Check.* The weights have the unit of $h$. The ratio is $\sin 108^\circ/(9\sin 36^\circ)$, which does not depend on $h$ or $L$. For the pluck at the middle the third weight is $-1/9$ of the first, smaller than here, and the even weights vanish.
:::

@fig:sep-string draws the first modes with these weights and their sum on the triangle. It also follows the string through half a period. The corner splits into two corners that run apart at the speed $c$, as d'Alembert's solution in Chapter 6 says. Between the corners the string stays straight. After half a period it is the triangle turned over, with its corner a fifth of the way from the other end. The series and d'Alembert describe the same motion.

::: figure fig:sep-string {fig=f4-07-string width=1}
The guitar string plucked at a fifth of its length, \qty{2.0}{mm} high. (a) The modes 1 (accent), 2, 3 and 4 with the weights of @eq:sep-pluck, \qty{1.49}{mm}, \qty{0.602}{mm}, \qty{0.268}{mm} and \qty{0.0931}{mm}. The triangle of the pluck is dashed. (b) The shape at $t = 0$ (dashed) and at $1/8$, $1/4$ (accent) and $1/2$ of the period $1/f_1 = \qty{3.0337}{ms}$, from 400 terms of the series. The corners run along the string.
:::

## The energy in each mode

Why does a pluck near the bridge sound brighter? What we hear is the share of each harmonic in the sound. The modes are orthogonal, so the energy of the string is the sum of the energies of its modes, with no cross terms. Mode $n$ swings with the amplitude $A_n$, and at its fastest the whole energy is kinetic, $\tfrac{1}{2}\mu\int (\omega_n A_n \sin(n\pi x/L))^2\,\mathrm{d}x$. With @eq:sep-orthogonality this is
$$ E_n = \tfrac{1}{4}\,\mu L\,\omega_n^2 A_n^2 . $$ {#eq:sep-mode-energy}
The work of the pluck is the tension times the stretch of the string, $F_\mathrm{T} h^2 L/(2d(L - d))$. The energies of all the modes add up to it.

For the guitar string of @ex:sep-fifth the pluck stores \qty{1.4003}{mJ}. By @eq:sep-mode-energy and @eq:sep-pluck, $E_n$ goes as $\sin^2(n\pi d/L)/n^2$, since $\omega_n^2$ grows as $n^2$ and $A_n^2$ falls as $1/n^4$. The first four modes take \qty{43.76}{\%}, \qty{28.64}{\%}, \qty{12.73}{\%} and \qty{2.73}{\%}, and the fifth takes nothing (@fig:sep-energy). The first two thus hold less than three quarters, and the rest is spread over the higher harmonics, which make the sound bright. A pluck at the middle gives $8/\pi^2 = \qty{81.06}{\%}$ to the first mode and nothing to the even ones, so it sounds round. A real string also loses its high modes faster to the air and the body of the guitar. So the sound grows rounder as it fades.

::: figure fig:sep-energy {fig=f4-07-energy width=1 interactive=sep-pluck}
The share of the energy in each mode of a plucked string. (a) The shape of the pluck at $d = L/5$. (b) The shares of the modes 1 to 12. For $d = L/5$ (accent bars) the first has \qty{43.8}{\%}, and the fifth and tenth have none. For $d = L/2$ (dots) the first has \qty{81.1}{\%}, and the even modes have none. In the moving figure, the slider sets the place of the pluck from $0.02L$ to $0.5L$. A mode vanishes when its node is at the pluck.
:::

::: check chk:sep-string
1. A string \qty{0.65}{m} long has $c = \qty{420}{m/s}$. Find $f_1$, and the frequency of the fourth mode.
2. Where must a string be plucked so that its third mode is missing? Give two places.
3. A mode has twice the amplitude of another and half its frequency. Compare their energies.
:::
