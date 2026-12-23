---
title: Exercises
---

## One input and the law

::: exercise exr:prp-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) The side of a square is known to 1 percent. Find the relative standard uncertainty of its area. (b) Where should you stand to sight a tree, and why? Use @eq:prp-best-angle. (c) For a length known to 0.25 percent and a period known to 0.11 percent, find the contribution of each to $u_\mathrm{r}(g)$, and say which is larger.
:::

::: exercise exr:prp-functions {level=1 kind=computation}
@fig:prp-exr-functions shows four functions, each with the estimate of its input marked. Find $y$ and $u(y)$ by @eq:prp-one-input for (a) $y = \ln x$ at $x = 2.00$ with $u(x) = 0.05$; (b) $y = e^x$ at $x = 1.50$ with $u(x) = 0.05$; (c) $y = x^3$ at $x = 2.00$ with $u(x) = 0.05$; (d) $y = \cos\theta$ at $\theta = 60^\circ$ with $u(\theta) = 1^\circ$. (e) Which of the four has the largest relative standard uncertainty of the output?
:::

::: figure fig:prp-exr-functions {fig=f2-06-exr-functions width=1}
Four functions for @exr:prp-functions, each with a dot at the estimate of its input. (a) $y = \ln x$ from 0.5 to 4, with the dot at $x = 2$. (b) $y = e^x$ from 0 to 2.5, with the dot at $x = 1.5$. (c) $y = x^3$ from 0 to 3, with the dot at $x = 2$. (d) $y = \cos\theta$ from 0 to 90 degrees, with the dot at 60 degrees.
:::

::: exercise exr:prp-resistor {level=1 kind=computation}
A resistor of $R = \qty{100.0}{\Omega}$, with $u(R) = \qty{0.5}{\Omega}$, carries a voltage of $V = \qty{5.00}{V}$, read with $u(V) = \qty{0.02}{V}$ on a separate meter (@fig:prp-exr-circuit). (a) Find the power $P = V^2/R$ and its sensitivity coefficients, with their units. (b) Find $u_\mathrm{c}(P)$ by @eq:prp-law and again by @eq:prp-power, and check that they agree. (c) Which input dominates, and with what share?
:::

::: figure fig:prp-exr-circuit {fig=f2-06-exr-circuit width=0.8}
The circuit of @exr:prp-resistor: a battery, a resistor $R$, and a voltmeter $V$ across the resistor.
:::

::: exercise exr:prp-ramp {level=2 kind=computation}
A cart starts from rest and rolls $s = \qty{1.000}{m}$ down a ramp in $t = \qty{1.52}{s}$, with $u(s) = \qty{0.002}{m}$ and $u(t) = \qty{0.02}{s}$ (@fig:prp-exr-ramp). Its acceleration is $a = 2s/t^2$. (a) Find $a$, $c_s$ and $c_t$. (b) Find the two contributions, $u_\mathrm{c}(a)$ and the share of the time. (c) How small must $u(t)$ be for the time to contribute no more than the distance? (d) A phone that hears the start and the end gives $u(t) = \qty{1}{ms}$. Find $u_\mathrm{r}(a)$ with it.
:::

::: figure fig:prp-exr-ramp {fig=f2-06-exr-ramp width=0.8}
The ramp of @exr:prp-ramp: a cart at the top of a straight inclined track, and the distance $s$ along the track to a mark near the bottom.
:::

::: exercise exr:prp-product-exact {level=2 kind=derivation}
For a product $Y = X_1 X_2$ of independent inputs, the error of the output is exactly $(x_1 + \delta_1)(x_2 + \delta_2) - x_1 x_2 = x_2 \delta_1 + x_1 \delta_2 + \delta_1 \delta_2$. (a) Show that its variance is $x_2^2 u_1^2 + x_1^2 u_2^2 + u_1^2 u_2^2$, with $u_i = u(x_i)$, if the errors have mean zero. (b) Which term does @eq:prp-law drop? (c) Find both values for $x_1 = 3.0$, $u_1 = 0.3$, $x_2 = 4.0$ and $u_2 = 0.4$, and the relative difference. (d) For what relative uncertainties is the dropped term less than 1 percent of the rest?
:::

## Products and design

::: exercise exr:prp-cylinder {level=1 kind=computation}
A metal cylinder has the mass $m = \qty{123.5}{g}$, the diameter $D = \qty{20.00}{mm}$ and the height $h = \qty{50.0}{mm}$, with $u(m) = \qty{0.1}{g}$, $u(D) = \qty{0.02}{mm}$ and $u(h) = \qty{0.1}{mm}$ (@fig:prp-exr-cylinder). (a) Write its density as a product of powers. (b) Find $\rho$, $u_\mathrm{r}(\rho)$ and $u_\mathrm{c}(\rho)$ by @eq:prp-power. (c) Give the share of each input. Which instrument would you improve?
:::

::: figure fig:prp-exr-cylinder {fig=f2-06-exr-cylinder width=0.7}
The cylinder of @exr:prp-cylinder, with its diameter $D$ and its height $h$ marked, beside a micrometer and a scale.
:::

::: exercise exr:prp-refraction {level=2 kind=computation}
A ray of light enters a glass block at the angle $i = 40^\circ$ from the normal and goes on at $r = 25^\circ$, each read on a protractor with $u = 0.5^\circ$ (@fig:prp-exr-refraction). The refractive index is $n = \sin i/\sin r$. (a) Find $n$ and the coefficients $c_i$ and $c_r$, with the angles in radians. (b) Find $u_\mathrm{c}(n)$ and $u_\mathrm{r}(n)$. (c) Why does $r$ contribute more than $i$, though both are read to the same uncertainty?
:::

::: figure fig:prp-exr-refraction {fig=f2-06-exr-refraction width=0.8}
Refraction in @exr:prp-refraction: a ray from the upper left meets the flat face of a glass block. The angle $i$ is marked between the ray and the normal in the air, and the angle $r$ between the ray and the normal in the glass.
:::

::: exercise exr:prp-phone-pendulum {level=2 kind=computation}
A phone times its own pendulum to $u(T) = \qty{0.1}{ms}$ (Chapter 5), and a tape gives $u(L) = \qty{1}{mm}$. (a) Find the two contributions to $u_\mathrm{r}(g)$ for $L = 0.25$, 0.8 and 2.5 m. (b) Which input dominates at every length? (c) What does that say about the best length, compared with a pendulum timed by hand in @sec:prp-design?
:::

::: exercise exr:prp-two-angles {level=3 kind=derivation}
You cannot reach the foot of a tower, so you sight its top at the angle $\theta_1$, walk a distance $b$ straight back, and sight it again at $\theta_2$ (@fig:prp-exr-two-angles). (a) Show that the height above the eye is $H = b/(\cot\theta_2 - \cot\theta_1)$. (b) Find the sensitivity coefficients of $b$, $\theta_1$ and $\theta_2$. (c) For $b = \qty{20.00}{m}$, $\theta_1 = 50^\circ$ and $\theta_2 = 30^\circ$, each angle with $u = 0.5^\circ$ and $u(b) = \qty{0.03}{m}$, find $H$ and $u_\mathrm{c}(H)$. (d) Compare with sighting from a measured distance at 45 degrees.
:::

::: figure fig:prp-exr-two-angles {fig=f2-06-exr-two-angles width=0.9}
The tower of @exr:prp-two-angles, sighted from two points on level ground a distance $b$ apart, both on the same side of the tower. The nearer point sees the top at $\theta_1$, the farther at $\theta_2$, and the height above the eye is $H$.
:::

## Where the line fails, G and the lab

::: exercise exr:prp-tan-steps {level=1 kind=computation}
For $y = \tan\theta$ with $u(\theta) = 0.5^\circ$ (@fig:prp-exr-tan), find the law's value $u(\theta)/\cos^2\theta$ and the two steps $\tan(\theta + u) - \tan\theta$ and $\tan\theta - \tan(\theta - u)$ at 60, 70, 80 and 88 degrees. (a) Give the difference of the two steps as a percentage of the law's value. (b) Above which of these angles does the test of @sec:prp-nonlinear say that the line fails?
:::

::: figure fig:prp-exr-tan {fig=f2-06-exr-tan width=0.8}
The curve $y = \tan\theta$ from 0 to 88 degrees for @exr:prp-tan-steps, with dots at 60, 70, 80 and 88 degrees. Each dot has a band of $\pm 0.5$ degree drawn on the horizontal axis.
:::

::: exercise exr:prp-second-order-derive {level=3 kind=derivation}
Derive @eq:prp-second-order. (a) Expand $f(x + \delta)$ to the third order in $\delta$. (b) Use $\mathrm{E}[\delta] = 0$, $\mathrm{E}[\delta^2] = u^2$, $\mathrm{E}[\delta^3] = 0$ and $\mathrm{E}[\delta^4] = 3u^4$ for a normal error, and find the mean of $f(x + \delta)$ to the order $u^2$. (c) Find the variance to the order $u^4$. (d) Check the result for $f(x) = x^2$, where it must be exact.
:::

::: exercise exr:prp-gm {level=2 kind=computation}
Satellites give $GM = \qty{3.986004418e14}{m^3/s^2}$ for the Earth, with a relative uncertainty below $10^{-9}$. (a) Show that $G = 3GM/(4\pi R^3 \rho)$. (b) Find $G$ and $u_\mathrm{r}(G)$ from it, with $R$ and $\rho$ of @sec:prp-cavendish-g. (c) Which input contributes more here than in @eq:prp-big-g, and why? (d) Find $GM/R^2$, and compare it with the $g$ used in @sec:prp-cavendish-g.
:::

::: exercise exr:prp-lab-result {level=1 kind=computation}
Use the simulated result of the lab at 15 m: $H_\mathrm{tree} = \qty{16.595}{m}$ with $u_\mathrm{c} = \qty{0.143}{m}$, and $u(\theta) = 0.263^\circ$ (@sec:prp-height-lab). (a) Find the relative standard uncertainty of the height. (b) If 20 sightings had the same $s = 0.444^\circ$, find the new $u(\theta)$ and $u_\mathrm{c}$. (c) Which input then limits the result, and how would you improve it?
:::

::: exercise exr:prp-lab-own {level=2 kind=context}
Do the lab of @sec:prp-height-lab with your own phone and a tree or a building near you. (a) Give your table of angles and your budget at the three distances. (b) Say at which distance $u_\mathrm{c}$ is smallest, and compare with @eq:prp-best-angle. (c) Estimate how far the top lies from the point above the foot to which you measured, and add it as an input.
:::
