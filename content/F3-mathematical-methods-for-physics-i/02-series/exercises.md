---
title: Exercises
---

## Rates and series

::: exercise exr:ser-predict-check {level=1 kind=computation}
Go back to the four pendulums of @fig:ser-predict. (a) With @eq:ser-period-series to the second correction, compute $T/T_0$ at $10^\circ$, $30^\circ$, $60^\circ$ and $90^\circ$, and compare with the exact values of @sec:ser-pendulum. (b) Up to which amplitude does $T = T_0$ hold to 1 percent, by the first correction? (c) After how many of its own periods is the pendulum at $90^\circ$ half a period behind the one at $10^\circ$? Compare with your predictions.
:::

::: exercise exr:ser-ball-video {level=1 kind=computation}
A phone films a ball thrown straight up, and a ruler in the picture gives its height every \qty{0.1}{s}, to the nearest centimetre (@fig:ser-exr-ball):

| $t$ (s) | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ (m) | 1.20 | 1.55 | 1.80 | 1.96 | 2.02 | 1.97 | 1.83 | 1.60 | 1.26 |

(a) Find the speed at $t = 0.1$ to \qty{0.7}{s} by central differences. (b) When is the ball at the top? (c) Find the acceleration by second differences, @eq:ser-second-difference. Why do the values scatter by about \qty{1}{m/s^2}? (d) Find the slope of the speeds of (a) against time from the first and the last speed, and compare with $g$.
:::

::: figure fig:ser-exr-ball {fig=f3-02-exr-ball width=0.7}
The heights of a ball thrown up, read every \qty{0.1}{s} from a video, against the time from 0 to \qty{0.8}{s}. The points lie near a parabola with its top near \qty{0.41}{s}.
:::

::: exercise exr:ser-rounding-step {level=2 kind=derivation}
A central difference with the step $h$ has the error $h^2\lvert f''' \rvert/6$ from the curve, by @eq:ser-difference-errors, and the error $\delta/h$ from readings with the error $\delta$. (a) Show that the total is smallest at $h = (3\delta/\lvert f''' \rvert)^{1/3}$. (b) A computer finds the derivative of $\sin t$ at $t = 1$ with $\delta = 10^{-16}$. Find the best step and the smallest error, and compare with @fig:ser-differences. (c) A pendulum bob moves as $x = A\cos(\pi t)$, with $A = \qty{0.20}{m}$ and $t$ in seconds, and a video gives $x$ to \qty{2}{mm}. Which step gives the best speed, and how good is it?
:::

::: exercise exr:ser-cos-series {level=1 kind=computation}
(a) Find the Taylor series of $\cos x$ about 0 from the derivatives of $\cos$, and check that it is the derivative of the series of $\sin x$, term by term. (b) Compute $\cos 0.3$ with three and with four terms, and compare with a calculator.
:::

::: exercise exr:ser-tan-series {level=1 kind=derivation}
(a) Divide the series of $\sin x$ by the series of $\cos x$, to find $\tan x = x + x^3/3 + \dots$ (b) Compare $\tan 0.2$ with the two terms. (c) Up to which angle does $\tan\theta \approx \theta$ hold to 1 percent? Compare with $14^\circ$ for $\sin\theta \approx \theta$ (@ex:ser-one-percent).
:::

::: exercise exr:ser-euler-series {level=2 kind=derivation}
(a) Put $x = i\varphi$ in the series of $e^x$, @eq:ser-exp. Use $i^2 = -1$, and sort the terms into those with $i$ and those without. Show that $e^{i\varphi} = \cos\varphi + i\sin\varphi$, the formula of Euler from Chapter 1. (b) Multiply the first three terms of $e^{i\varphi}$ by the first three terms of $e^{-i\varphi}$. Show that $\lvert e^{i\varphi} \rvert^2 = 1$ up to the term $\varphi^4$, and say what the term $\varphi^4$ means.
:::

::: exercise exr:ser-ln-terms {level=2 kind=computation}
(a) How many terms of the series of $\ln(1 + x)$ do you need for $\ln 1.5$ with an error below $10^{-6}$? Use the bound for alternating series of @sec:ser-error. (b) Write $\ln 2 = -\ln(1 - \tfrac12)$, a series with positive terms $(\tfrac12)^n/n$. Bound the rest after $n$ terms by a geometric series, and find how many terms give an error below $10^{-6}$. (c) The series at $x = 1$ also gives $\ln 2$. About how many terms does it need for the same accuracy?
:::

## The small parameter

::: exercise exr:ser-mountain-g {level=1 kind=context}
The top of Mount Everest is \qty{8849}{m} above sea level. Take $R = \const{R_E_mean}$. (a) By what fraction is $g$ smaller there, to first order? (b) A pendulum clock that keeps time at sea level is carried to the top. How many seconds a day does it lose? (c) Is the first order good enough here? Give the size of the next term.
:::

::: exercise exr:ser-horizon {level=1 kind=derivation}
Your eye is at the height $h$ above a calm sea, and the line of sight touches the sea at the horizon (@fig:ser-exr-horizon). (a) Show that the distance to the horizon is $d = \sqrt{2Rh + h^2}$, and that to leading order $d = \sqrt{2Rh}$. What is the small parameter? (b) Find $d$ for $h = \qty{1.7}{m}$, for a tower of \qty{100}{m}, and for the ISS at \qty{400}{km}. For which is the leading order not good to 1 percent?
:::

::: figure fig:ser-exr-horizon {fig=f3-02-exr-horizon width=0.7}
An eye at the height $h$ above the sea. The line of sight to the horizon touches the Earth, of radius $R$, at a right angle to the radius. The distance $d$ is the side of a right triangle with the sides $R$ and $d$ and the long side $R + h$.
:::

::: exercise exr:ser-dipole-side {level=2 kind=derivation}
A dipole has the charges $+q$ and $-q$ at the distance $d$ apart (@fig:ser-exr-dipole-side). (a) Show that at the distance $r$ on the line at a right angle through its middle, the field is $E = \dfrac{qd}{4\pi\varepsilon_0}\,(r^2 + d^2/4)^{-3/2}$, parallel to the dipole. (b) Expand in $d/r$, and find the far field and its first correction. (c) At $r = 5d$, compare the first-order field with the exact field. Is the correction larger or smaller than on the axis (@ex:ser-dipole-five)?
:::

::: figure fig:ser-exr-dipole-side {fig=f3-02-exr-dipole-side width=0.7}
A dipole with $+q$ and $-q$ at the distance $d$ apart, and a point on the line through its middle at a right angle to it, at the distance $r$. The two fields of the charges add to a field parallel to the dipole.
:::

::: exercise exr:ser-thermal {level=1 kind=computation}
An aluminium cube is heated by \qty{50}{K}. Each edge grows by the fraction $\alpha\,\Delta T$, with $\alpha = \qty{2.3e-5}{K^{-1}}$. (a) Show with the binomial rule that the volume grows by the fraction $3\alpha\,\Delta T$, and compute it. (b) Compute the exact fraction, and the error of the first order. (c) By what fraction does the density fall?
:::

::: exercise exr:ser-gps {level=2 kind=context}
The clocks of the GPS satellites move on orbits of radius $r = \qty{26560}{km}$. Two effects of relativity change their rate against a clock on the ground [@ashby2003]. To first order, a moving clock runs slow by the fraction $v^2/(2c^2)$, and a clock higher in the field of the Earth runs fast by the fraction $(GM/c^2)(1/R - 1/r)$. (a) Find the speed $v = \sqrt{GM/r}$ of a satellite. (b) Find the two effects in microseconds a day, with $R = \const{R_E_mean}$, and their sum. (c) What are the two small parameters, and why is the first order enough? (d) Light travels about \qty{30}{cm} in a nanosecond. How far off would a position be after one day without the correction?
:::

## Errors and the pendulum

::: exercise exr:ser-cos-bound {level=1 kind=computation}
(a) Use @eq:ser-remainder-bound to show that $\lvert \cos\theta - (1 - \theta^2/2) \rvert \le \theta^4/24$. Why is the power 4 and not 3? (b) Compute the error and the bound at $\theta = 0.1$, $0.5$ and $1$.
:::

::: exercise exr:ser-clock-amplitude {level=2 kind=context}
A pendulum clock is set to keep time when its pendulum swings to $4^\circ$. In winter the oil thickens, and the amplitude falls to $3.5^\circ$. (a) Does the clock gain or lose, and how many seconds a day? (b) How steady must the amplitude be, near $4^\circ$, for the clock to keep time to \qty{1}{s} a day? (c) Why did clockmakers prefer a small amplitude?
:::

::: exercise exr:ser-go-period {level=2 kind=computation}
Write a short program, in Go or in any language, that computes the ratio $T/T_0$ of a pendulum. (a) Program @eq:ser-period-agm with the AGM of @eq:ser-agm, and the series @eq:ser-period-series to the first and the second correction. Print the three at $10^\circ$, $30^\circ$, $60^\circ$, $90^\circ$, $120^\circ$, $150^\circ$ and $170^\circ$. (b) Test the AGM against the integral @eq:ser-period-integral with the midpoint rule. How many points give ten digits at $90^\circ$? (c) Find the amplitudes at which the two series are 1 percent off.
:::

::: exercise exr:ser-charges {level=2 kind=computation}
Two small spheres, each with the charge $Q = \qty{1.0e-8}{C}$, are fixed at the distance $d = \qty{5.0}{cm}$ on either side of the middle of a straight wire. A bead of mass $m = \qty{1.0}{g}$ with the charge $q = \qty{1.0e-8}{C}$ slides without friction on the wire between them (@fig:ser-exr-charges). (a) Write the potential energy of the bead at the distance $x$ from the middle, and expand it to the term $x^2$. (b) Find the spring constant, the angular frequency and the period of small oscillations. (c) Without the wire, is the middle a stable point for the bead? Expand the energy in a small step at a right angle to the wire.
:::

::: figure fig:ser-exr-charges {fig=f3-02-exr-charges width=0.7}
Two fixed charges $Q$ at $x = -d$ and $x = +d$, and a bead with the charge $q$ on a wire between them, at the distance $x$ from the middle. The two repulsions push the bead back to the middle.
:::

::: exercise exr:ser-swing-estimate {level=1 kind=estimation}
Estimate the period of a playground swing for a small push and for a swing to $45^\circ$. How many swings does a child make in ten minutes in each case? Can a parent who pushes at a steady beat feel the difference?
:::

## Problems with data and more steps

::: exercise exr:ser-lab-g {level=2 kind=data}
Use the simulated readings of @lab:ser-big-swing, with $L = \qty{0.900(2)}{m}$. (a) Find $g$ from the period at $10^\circ$ as if it were $T_0$. (b) Correct the period at $10^\circ$ with the first term of @eq:ser-period-series, and find $g$ again, with its uncertainty. (c) Fit $T = T_0 + B\theta_0^2$ to the three smallest amplitudes, and find $g$. (d) Find $g$ from the period at $80^\circ$ with the exact ratio $T/T_0 = 1.1375$. Which uncertainty limits this value?
:::

::: exercise exr:ser-wgs84 {level=2 kind=data}
The World Geodetic System 1984 gives the normal gravity on its ellipsoid at the latitude $\varphi$ by the closed formula of Somigliana [@nima2000, Chapter 4],
$$ \gamma = \gamma_e\,\frac{1 + k\sin^2\varphi}{\sqrt{1 - e^2\sin^2\varphi}} , $$
with $\gamma_e = \qty{9.7803253359}{m/s^2}$ at the equator, $k = 0.00193185265241$ and $e^2 = 0.00669437999014$. (a) Compute $\gamma$ at $0^\circ$, at Hanoi ($21.03^\circ$), at $45^\circ$ and at $90^\circ$. Check that the value at the pole is $\gamma_p = \qty{9.8321849378}{m/s^2}$. (b) Expand in the small parameter $s = \sin^2\varphi$ to first order, and show that $\gamma \approx \gamma_e\left(1 + (k + e^2/2)\,s\right)$. (c) Find the error of (b) at each latitude, in micrometres per second squared (geodesists use the milligal, which is \qty{10}{µm/s^2}). (d) Find the term in $s^2$. A good gravimeter reads to about \qty{0.1}{µm/s^2}. Which order does it need (@fig:ser-exr-wgs84)?
:::

::: figure fig:ser-exr-wgs84 {fig=f3-02-exr-wgs84 width=0.85}
(a) The normal gravity of WGS 84 against the latitude from $0^\circ$ to $90^\circ$, from \qty{9.7803}{m/s^2} at the equator to \qty{9.8322}{m/s^2} at the pole. (b) The error of the series in $\sin^2\varphi$ to first and to second order, in micrometres per second squared, on a log scale: at the pole, \qty{229}{µm/s^2} and \qty{1.2}{µm/s^2}.
:::

::: exercise exr:ser-large-amplitude {level=3 kind=derivation}
(a) Do the steps from @eq:ser-period-angle to @eq:ser-period-integral: the identity for $\cos\theta$, the substitution $\sin(\theta/2) = \kappa\sin\varphi$, and the differentials. (b) Near $180^\circ$ the series fails. Write $\kappa' = \cos(\theta_0/2)$, which is small there, and show that
$$ \frac{T}{T_0} \approx \frac{2}{\pi}\ln\frac{4}{\kappa'} \approx \frac{2}{\pi}\ln\frac{8}{\pi - \theta_0} . $$
(c) Compare with the exact ratio at $150^\circ$, $170^\circ$ and $179^\circ$ (@fig:ser-exr-large-amplitude). (d) A pendulum on a rigid rod of length \qty{1.00}{m} is released at $179^\circ$. How long is its period?
:::

::: figure fig:ser-exr-large-amplitude {fig=f3-02-exr-large-amplitude width=0.85}
The ratio $T/T_0$ against the amplitude from $90^\circ$ to $179.9^\circ$: the exact ratio (solid), the series to $\theta_0^4$ (dashed), and the logarithm of @exr:ser-large-amplitude (dashed, second pattern). The series fails near $180^\circ$, and the logarithm fails near $90^\circ$.
:::

::: exercise exr:ser-quartic-well {level=3 kind=derivation}
A mass $m$ moves in the potential $U = cx^4$, with $c > 0$. A mass at the middle of a slack elastic string, pulled at a right angle to the string, feels a force of this kind. (a) Why does the harmonic approximation fail here? (b) Use the conservation of energy to show that the period at the amplitude $A$ is
$$ T = \frac{4}{A}\sqrt{\frac{m}{2c}} \int_0^1 \frac{\mathrm{d}u}{\sqrt{1 - u^4}} , $$
and find the integral to three digits with the midpoint rule. (c) Find how $T$ depends on $A$ from the units of $c$ only. Does a larger swing take more time or less, and why?
:::
