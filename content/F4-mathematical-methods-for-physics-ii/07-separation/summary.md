---
title: Summary
---

- Separation of variables guesses $T(x, t) = X(x)\,G(t)$. The heat equation then splits into $G'/(DG) = X''/X$, and both sides equal one separation constant.
- On a rod with both ends at \qty{0}{°C} the constant must be negative, $-k^2$. The ends allow only $k = n\pi/L$, so the modes are $\sin(n\pi x/L)$, with $n$ half-waves on the rod.
- Each mode keeps its shape and fades as $e^{-\lambda_n t}$, with the decay rate $\lambda_n = D(n\pi/L)^2$. The rates grow as $n^2$, because the curvature of a sine is $-k^2$ times its height.
- An aluminium rod \qty{30}{cm} long, with $D = \qty{9.79e-5}{m^2/s}$, has $\tau_1 = L^2/(\pi^2 D) = \qty{93.145}{s}$, $\tau_2 = \qty{23.286}{s}$ and $\tau_3 = \qty{10.349}{s}$.
- The general solution is a sum of modes, each with a weight $b_n$ set by the start. The short modes fade first, so every start ends as its first mode, unless that mode is missing.
- The modes are orthogonal on the rod: $\int_0^L \sin(m\pi x/L)\sin(n\pi x/L)\,\mathrm{d}x = (L/2)\,\delta_{mn}$. So each weight is an overlap with one mode, $b_n = (2/L)\int_0^L f(x)\sin(n\pi x/L)\,\mathrm{d}x$, and adding modes does not change the others.
- A tent \qty{60}{K} high has $b_n = 8u_0\sin(n\pi/2)/(n^2\pi^2)$, with $b_1 = \qty{48.634}{K}$. On the aluminium rod its middle is at \qty{25.554}{°C} after a minute, and the first mode by itself is then within \qty{0.02}{K}.
- A series needs many terms only at the start. A jump has weights that fall as $1/n$, and its partial sums overshoot. But after \qty{10}{s} the modes up to $n = 5$ are within \qty{0.1}{K} on the aluminium rod.
- Ends held at fixed temperatures give a steady state plus transient. The steady line meets the ends, and the transient is a sum of sine modes that vanish there. A rod between \qty{0}{°C} and \qty{100}{°C}, from \qty{20}{°C}, reads \qty{48.5}{°C} in the middle after five minutes.
- An insulated end needs a zero slope, $\partial T/\partial x = 0$. With both ends insulated the modes are cosines, and the mode $n = 0$ is the mean, which never decays. A rod with halves at \qty{60}{°C} and \qty{20}{°C} has both ends within \qty{1}{K} of \qty{40}{°C} after \qty{301.5}{s}.
- A rod with one end held and the other insulated has the modes $\sin\kappa_n x$, with $\kappa_n = (2n - 1)\pi/(2L)$. Its first mode is a quarter wave, four times as slow as on a rod with both ends held. The rod of the opening has $\tau_1 = \qty{372.58}{s}$.
- After a few minutes the four gaps to the water shrink by the same factor, and they fall by $e$ in each \qty{6.2}{min}. The top of the rod comes within \qty{1}{K} of \qty{70}{°C} after \qty{1547.5}{s}, or \qty{25.8}{min}.
- On a string the same shapes ring instead of fading, at the frequencies $f_n = nc/(2L)$, which grow as $n$. The top string of a guitar rings at \qty{329.63}{Hz}, \qty{659.26}{Hz} and \qty{988.89}{Hz}.
- A pluck at $d$ to the height $h$ has the weights $A_n = 2hL^2\sin(n\pi d/L)/(n^2\pi^2 d(L - d))$. Modes with a node at the pluck are missing. At $d = L/5$ on the guitar string $A_1 = \qty{1.4889}{mm}$ and $A_3/A_1 = 0.17978$.
- The energy of mode $n$ is $E_n = \tfrac{1}{4}\mu L\,\omega_n^2 A_n^2$, and the modes share the work of the pluck with no cross terms. A pluck at $L/5$ gives \qty{43.76}{\%} to the first mode and none to the fifth. A pluck at the middle gives $8/\pi^2 = \qty{81.06}{\%}$ to the first and none to the even ones.
- A steady plate obeys the Laplace equation, and separation gives sines along the hot edge and sinh into the plate. A square plate \qty{20}{cm} on a side, with one edge at \qty{70}{°C} and three at \qty{20}{°C}, has its centre at \qty{32.500}{°C}.
- Mode $n$ of the plate fades over the depth $a/(n\pi)$, which shrinks only as $1/n$. A hot edge \qty{20}{cm} wide warms a band reaching about half its width in: the \qty{30}{°C} point of a long strip lies \qty{11.73}{cm} in.
- A loss through the foam adds the rate $\beta$ to every mode and bends the steady line into $U\cosh\bigl(m(L - x)\bigr)/\cosh mL$, with $m^2 = \beta/D$. The common rate gives $\lambda = D(\kappa_1^2 + m^2)$, and the steady values give $m$.
- The lab run gives $\lambda = \qty{3.5864e-3}{s^{-1}}$ and $m = \qty{3.0303}{m^{-1}}$, so $D = \qty{9.799e-5}{m^2/s}$ and $\beta = \qty{9.00e-4}{s^{-1}}$. Ignoring the loss gives a diffusivity \qty{34}{\%} too large.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the length of the rod or the string | @sec:sep-modes |
| $T$ | the temperature | @sec:sep-modes |
| $D$ | the thermal diffusivity | @sec:sep-modes |
| $X(x)$ | the shape of a mode, the factor in space | @sec:sep-modes |
| $G(t)$ | the factor in time of a product solution | @sec:sep-modes |
| $k$ | the wave number $n\pi/L$ of a mode, also a thermal conductivity | @sec:sep-modes |
| $\lambda$ | the decay rate $Dk^2$ of a mode, plus $\beta$ in the lab | @sec:sep-modes |
| $\lambda_n$ | the decay rate $D(n\pi/L)^2$ of mode $n$ | @sec:sep-modes |
| $\tau_n$ | the time in which mode $n$ falls by the factor $e$ | @sec:sep-modes |
| $b_n$ | the weight of the sine mode $n$ | @sec:sep-modes |
| $f(x)$ | the starting profile of the rod | @sec:sep-series |
| $\delta_{mn}$ | the Kronecker delta, $1$ for $m = n$ and $0$ otherwise | @sec:sep-series |
| $u_0$ | the peak of the tent, or the excess of the hot edge | @sec:sep-series |
| $T_\mathrm{s}$ | the steady profile of a rod | @sec:sep-ends |
| $w$ | the transient $T - T_\mathrm{s}$ | @sec:sep-ends |
| $a_n$ | the weight of the cosine mode $n$ | @sec:sep-ends |
| $\kappa_n$ | the wave number $(2n - 1)\pi/2L$ of a mode with one end insulated | @sec:sep-ends |
| $u$ | the displacement of a string, or a temperature above a reference | @sec:sep-string |
| $c$ | the speed of a wave on the string | @sec:sep-string |
| $A_n$ | the amplitude of mode $n$ of a string | @sec:sep-string |
| $\omega_n$ | the angular frequency $n\pi c/L$ of mode $n$ | @sec:sep-string |
| $f_n$ | the frequency $nc/2L$ of mode $n$ | @sec:sep-string |
| $h$ | the height of a pluck | @sec:sep-string |
| $d$ | the place of the pluck, its distance from an end | @sec:sep-string |
| $E_n$ | the energy of mode $n$ of a string | @sec:sep-string |
| $a$ | the width of the plate, along the hot edge | @sec:sep-plate |
| $b$ | the length of the plate, away from the hot edge | @sec:sep-plate |
| $c_n$ | the weight of mode $n$ of the plate | @sec:sep-plate |
| $\beta$ | the rate of heat loss through the foam | @sec:sep-rod-lab |
| $m$ | the inverse length $\sqrt{\beta/D}$ of the steady profile | @sec:sep-rod-lab |
