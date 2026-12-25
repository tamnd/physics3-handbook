---
title: The milestone check
---

The milestone of this book is four problems, each solved by separation of variables, a series of modes and a special function, and each checked against a number from outside the calculation. They are the heat in a rod (Chapter 7), the modes of a drum (Chapter 10), the potential near a metal sphere and the magnetic field of the Earth (Chapter 9). This page puts the four checks side by side. Do each step on paper before you read the result. If a step is hard, read the section in brackets again.

## The rod

An aluminium rod stands in water at \qty{70}{°C}, with four sensors along it under foam. Its modes are quarter waves $\sin\kappa_n x$, with $\kappa_1 = \pi/(2L)$, since the water holds one end and the temperature curve is level at the insulated top. The foam leaks a little heat, and that loss adds the same rate $\beta$ to every mode (@eq:sep-lab-rate). It also bends the steady line into the cosh of @eq:sep-lab-steady.

The run of @sec:sep-rod-lab gives the common rate $\lambda = \qty{3.5864e-3}{s^{-1}}$, so the gaps fall by a factor $e$ in \qty{278.83}{s}, and not in the \qty{372.58}{s} of perfect foam. The four steady values give $m = \qty{3.0303}{m^{-1}}$. Then $D = \lambda/(\kappa_1^2 + m^2) = \qty{9.799e-5}{m^2/s}$, the handbook value to \qty{0.1}{\%}, and $\beta = m^2D = \qty{9.00e-4}{s^{-1}}$. The rate by itself would give $\lambda/\kappa_1^2 = \qty{1.308e-4}{m^2/s}$, which is \qty{34}{\%} too large. One mode is enough once the others have died away, but the model must hold everything that sets its rate.

## The drum

A round head held at its rim has the modes $J_n(j_{n,k}r/a)\cos n\varphi$, and their frequencies stand in the ratios of the zeros $j_{n,k}$ (@eq:bsl-drum-modes). Over $(0, 1)$ the next three are $1.593$, $2.136$ and $2.295$, far from $2$, $3$ and $4$, so an ideal head has no clear pitch. A strike at the centre feeds only the modes with $n = 0$, and a fingertip at the centre removes them (@eq:bsl-strike). So a phone and a chopstick sort the peaks into two families (@sec:bsl-drum-lab).

The air that moves with the head adds about $2\rho_\mathrm{air}a/j_{n,k}$ to each square metre of it (@eq:bsl-air-load), most for the long waves. For a frame drum \qty{40}{cm} across with a skin of \qty{0.50}{kg/m^2}, this estimate puts $(1, 1)$ to $(5, 1)$ at about $1 : 1.38 : 1.74 : 2.09 : 2.43$, against the ideal $1 : 1.340 : 1.665 : 1.980 : 2.289$. A kettle drum, whose bowl holds more air against the head, measures $1 : 1.50 : 1.98 : 2.44 : 2.91$ [@scott2022]. This book has no measured frame drum. Your own run of the lab is the check: the ratios of the modes with $n \ge 1$ should come a few per cent above the ideal ones, and below those of the kettle drum.

## The sphere

On a sphere, any pattern of potential splits into Legendre bands, and each band carries itself inward as $r^\ell$ and outward as $r^{-(\ell+1)}$ (@eq:lgd-sphere). A metal ball in a uniform field $E_0$ needs only the band $\ell = 1$, so $V = -E_0(r - a^3/r^2)\cos\theta$ (@eq:lgd-ball). The field at its surface is $3E_0\cos\theta$, three times the outside field where the field meets the ball head on (@ex:lgd-ball).

The ball of two metal halves at $\pm V_0$ needs every odd band, with $c_1 = \tfrac{3}{2}V_0$ and $c_3 = -\tfrac{7}{8}V_0$ first (@eq:lgd-step). Here the check is an exact answer. On the axis every $P_\ell(\cos\theta)$ is $1$, and the whole series sums to a closed form. At the height $z$ above the centre, on the side of the half at $+V_0$, it is
$$ V = V_0\,\frac{a}{z}\left(1 - \frac{a^2 - z^2}{a\sqrt{a^2 + z^2}}\right) \quad (0 < z < a) , \qquad V = V_0\left(1 - \frac{z^2 - a^2}{z\sqrt{z^2 + a^2}}\right) \quad (z > a) . $$
At $z = a/2$ this is $0.6584\,V_0$, and the first two bands give $\tfrac{3}{2}\cdot\tfrac{1}{2} - \tfrac{7}{8}\cdot\tfrac{1}{8} = 0.6406$ times $V_0$, \qty{2.7}{\%} low. At $z = 2a$ it is $0.3292\,V_0$, and the two bands give $0.3203\,V_0$, again \qty{2.7}{\%} low. Half the radius in or twice the radius out, two bands are enough for most purposes.

## The field of the Earth

Above the ground there are no currents, so the field of the Earth is the slope of a potential that obeys the Laplace equation. IGRF writes that potential as a sum of spherical harmonics with Schmidt weights (@eq:lgd-igrf). The terms of degree 1 are a dipole. The coefficients of 2025 give it the field $B_0 = \qty{29733}{nT}$ on its equator, the moment \qty{7.69e22}{A.m^2}, and an axis tilted \qty{9.21}{°} from the axis of spin (@sec:lgd-earth).

In Hanoi, late in 2026, the whole model gives $F = \qty{45.70}{\mu T}$ and $I = \qty{31.93}{°}$. The dipole by itself gives only \qty{31.4}{\mu T} and \qty{22.5}{°}. The sample readings of the phone lab give $F = \qty{45.61}{\mu T}$ and $I = \qty{33.09}{°}$ (@sec:lgd-compass-lab). They are made from the model with the errors of a phone, not measured, so your own phone is the real check. A phone can tell the whole model from the dipole at once, since the two differ by a third.

## What the four share

| Problem | Equation | Modes | Check |
| --- | --- | --- | --- |
| rod under foam | heat equation with a loss | $\sin\kappa_n x$, rate $D\kappa_n^2 + \beta$ | $D$ to \qty{0.1}{\%}; \qty{34}{\%} off without the loss |
| drum head | wave equation on a disc | $J_n(j_{n,k}r/a)\cos n\varphi$ | ratios a few per cent above the ideal, from the air |
| sphere in a field | Laplace equation | $r^\ell P_\ell$ and $r^{-(\ell+1)}P_\ell$ | two bands within \qty{2.7}{\%} on the axis |
| field of the Earth | Laplace equation outside | spherical harmonics | whole model within \qty{0.1}{\mu T} of the sample $F$; dipole a third low |

In each case the method gave the shape for free, and the physics outside the ideal problem, the foam, the air or the higher degrees, set the size of the miss.

## Check yourself

1. Take the rod with the handbook value $D = \qty{9.79e-5}{m^2/s}$ and a better foam, $\beta = \qty{3.0e-4}{s^{-1}}$. Find $m$, the excess of the top over the room with the water \qty{50}{K} above it, and the time in which the gaps fall by a factor $e$.
2. The frame drum of this page rings $(1, 1)$ at \qty{210}{Hz}. Where should $(2, 1)$, $(3, 1)$ and $(0, 1)$ be, with the air and for an ideal head?
3. Hanoi lies about \qty{11.7}{°} from the equator of the dipole. Find the field of the dipole there from $B = B_0\sqrt{1 + 3\cos^2\theta}$ of @exr:lgd-earth-ratio, and compare it with the \qty{31.4}{\mu T} of the lab.

Answers. 1. $m = \sqrt{\beta/D} = \qty{1.7505}{m^{-1}}$. The top is at $\qty{50}{K}/\cosh(mL) = \qty{50}{K}/\cosh 0.5252 = \qty{43.82}{K}$ above the room. The rate is $D\kappa_1^2 + \beta = \qty{2.984e-3}{s^{-1}}$, so the time is \qty{335.12}{s}. 2. With the air, \qty{288.9}{Hz}, \qty{364.6}{Hz} and \qty{124.6}{Hz}. For an ideal head, $210\times 1.340 = \qty{281.5}{Hz}$, $210\times 1.665 = \qty{349.7}{Hz}$ and $210\times 2.4048/3.8317 = \qty{131.8}{Hz}$. The air moves $(0, 1)$ the most, by \qty{5.5}{\%}. 3. $\theta = \qty{78.3}{°}$ from the axis, so $B = \qty{29733}{nT}\times\sqrt{1 + 3\times 0.0411} = \qty{31.5}{\mu T}$. That is the \qty{31.5}{\mu T} of @sec:lgd-earth on a round Earth. The lab works on the flattened Earth, at the height of Hanoi, and its \qty{31.4}{\mu T} differs by \qty{0.3}{\%}.
