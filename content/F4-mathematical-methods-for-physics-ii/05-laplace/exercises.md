---
title: Exercises
---

## The transform

::: exercise exr:lpl-predict-check {level=1 kind=computation}
Go back to @fig:lpl-predict and to your prediction. Each system there has $H(s) = (\sigma^2 + \omega^2)/\bigl((s - \sigma)^2 + \omega^2\bigr)$, with its poles at $\sigma \pm i\omega$ in $\unit{ms^{-1}}$. Its step response is $y = 1 - e^{\sigma t}\bigl(\cos\omega t - (\sigma/\omega)\sin\omega t\bigr)$. (a) Show that the first peak comes at $t = \pi/\omega$ and rises above $1$ by $e^{\sigma\pi/\omega}$. (b) Compute the time and the height of the peak for A, B and C. (c) Which curve belongs to which pair? Was your prediction right? (d) What sets how long each curve rings?
:::

::: exercise exr:lpl-table-practice {level=1 kind=computation}
Use the table and its rules to find the transforms of (a) $4 - 3t + t^2$, (b) $e^{-2t}\sin 3t$, (c) $\cos^2 t$ and (d) $\sinh at$, with $a > 0$. Say where each one exists.
:::

::: exercise exr:lpl-converge {level=1 kind=computation}
For which $s$ do the transforms of (a) $e^{3t}$, (b) $e^{-3t}$, (c) $\cosh 2t$ and (d) $e^{t^2}$ exist? Mark the edge of each half plane, and say which pole sits on it.
:::

::: exercise exr:lpl-powers {level=2 kind=derivation}
(a) Integrate by parts to show that $\mathcal{L}\{t^n\} = (n/s)\,\mathcal{L}\{t^{n - 1}\}$, and derive @eq:lpl-power from it. (b) Put $t = x^2$ and use the Gaussian integral of F3, Chapter 3, to show that $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$. (c) Use @eq:lpl-times-t to find $\mathcal{L}\{t^{1/2}\}$. (d) Check (a) for $n = 3$ at $s = 1$ against $\int_0^\infty t^3 e^{-t}\,\mathrm{d}t$, computed by parts.
:::

## Equations as algebra

::: exercise exr:lpl-rl-switch {level=1 kind=computation}
A coil of \qty{0.10}{H} in series with \qty{50}{\Omega} is switched onto \qty{5.0}{V} at $t = 0$, with no current before. The current obeys $L\,i' + R\,i = V_0$, as in E1, Chapter 11. (a) Transform the equation and solve for $I(s)$. (b) Split $I(s)$ into fractions and find $i(t)$. (c) Find the time constant, the final current and the time at which the current reaches \qty{90}{\%} of it. @fig:lpl-exr-rl draws the current.
:::

::: figure fig:lpl-exr-rl {fig=f4-05-exr-rl width=1}
The current after a switch connects \qty{5.0}{V} to a coil of \qty{0.10}{H} and \qty{50}{\Omega} in series (accent). It rises towards \qty{100}{mA} (dashed) with the time constant \qty{2.0}{ms}, and passes \qty{90}{mA} at \qty{4.6}{ms} (dot).
:::

::: exercise exr:lpl-thermometer {level=1 kind=computation}
A thermometer at \qty{20}{°C} is dipped into water at \qty{80}{°C} at $t = 0$. Its reading obeys $\tau\,T' + T = \qty{80}{°C}$, with $\tau = \qty{20}{s}$. (a) Find $T(s)$ and $T(t)$ by the transform. (b) When is the reading within \qty{1}{\%} of the gap, that is, within \qty{0.6}{°C} of \qty{80}{°C}?
:::

::: exercise exr:lpl-free-oscillator {level=2 kind=computation}
(a) Solve $x'' + 4x = 0$ with $x(0) = 1$ and $x'(0) = 2$ by the transform, and find the amplitude of the motion. (b) Add damping: solve $x'' + 2x' + 4x = 0$ with the same start. (c) Check both answers at $t = 0$, value and slope.
:::

## Back to time

::: exercise exr:lpl-fractions-practice {level=1 kind=computation}
Find the signals whose transforms are (a) $(s + 3)/\bigl((s + 1)(s + 2)\bigr)$, (b) $1/\bigl(s^2(s + 1)\bigr)$ and (c) $(2s + 3)/(s^2 + 2s + 5)$. Check the value of each at $t = 0$ with the initial value rule @eq:lpl-final-value.
:::

::: exercise exr:lpl-residue {level=2 kind=derivation}
(a) Show that the cover-up rule @eq:lpl-cover-up gives $A_k = P(p_k)/Q'(p_k)$ when $p_k$ is a simple root of $Q$. (b) Invert $F(s) = 1/\bigl((s + 1)(s + 2)(s + 3)\bigr)$ by the cover-up rule. (c) Find the same signal as the sum of the residues of $F(s)\,e^{st}$. (d) Show that $f(0) = 0$ and $f'(0) = 0$, and find $f''(0)$. Why do the first two vanish?
:::

::: exercise exr:lpl-critical {level=2 kind=computation}
Keep $L = \qty{100}{mH}$, $C = \qty{1.0}{\mu F}$ and the step of \qty{5.0}{V} of @ex:lpl-rlc-step, and change $R$. (a) For which $R$ do the two poles meet on the real axis? (b) At that $R$, find $v_C(t)$ from the fractions of $1/\bigl(s(s + 1)^2\bigr)$ in @sec:lpl-partial-fractions, scaled. (c) After what time does $v_C$ stay within \qty{2}{\%} of \qty{5}{V}? (d) For $R = \qty{2000}{\Omega}$, find the poles and the same time, keeping the slow pole only. Which of the three resistances settles first? @fig:lpl-exr-critical draws the three steps.
:::

::: figure fig:lpl-exr-critical {fig=f4-05-exr-critical width=1}
The step of the circuit of the opening for three resistances. At \qty{200}{\Omega} (solid) it rings and stays within \qty{2}{\%} of \qty{5}{V} only after \qty{3.54}{ms}. At \qty{632}{\Omega} (accent) the poles meet, and it settles first, after \qty{1.84}{ms}. At \qty{2000}{\Omega} (dashed) it creeps up and settles after \qty{7.68}{ms}.
:::

## Transfer functions

::: exercise exr:lpl-inverted-control {level=3 kind=computation}
A motor holds up the stick of @ex:lpl-unstable. It measures the tilt and adds the angular acceleration $-K\theta - D\theta'$, so that $\theta'' = 4\theta - K\theta - D\theta' + u$ with $t$ in seconds. (a) Find the transfer function from the push $u$ to the tilt. (b) For which $K$ and $D$ is the stick stable? (c) Find the poles for $K = \qty{12}{s^{-2}}$ and $D = \qty{4}{s^{-1}}$. (d) The stick starts at rest at $\theta_0 = \qty{1}{mrad}$ with no push. Find $\theta(t)$, its lowest value and when it comes. @fig:lpl-exr-control draws the poles and the tilt.
:::

::: figure fig:lpl-exr-control {fig=f4-05-exr-control width=1}
Feedback moves the poles of the stick. (a) The poles $\pm 2$ of the free stick (ink) and the poles $-2 \pm 2i$ with the feedback of @exr:lpl-inverted-control (accent). (b) The tilt from \qty{1}{mrad}: free, it grows as $\cosh 2t$ (dashed); with the feedback (accent) it falls back, dips a little below zero and settles.
:::

::: exercise exr:lpl-resonance {level=3 kind=derivation}
An oscillator without friction, $x'' + x = \cos\omega t$, starts at rest. (a) Find $X(s)$, and show that $x(t) = (\cos t - \cos\omega t)/(\omega^2 - 1)$ for $\omega \ne 1$. (b) At $\omega = 1$, $X(s)$ has double poles at $\pm i$. Use @eq:lpl-times-t on $1/(s^2 + 1)$ to show that $x = \tfrac{1}{2}t\sin t$. (c) For $\omega = 1.2$, find a bound on $|x|$ for all time. Compare it with the size of the response at $\omega = 1$ at $t = 40$. (d) Explain with the poles why one response stays bounded and the other does not. @fig:lpl-exr-resonance draws both.
:::

::: figure fig:lpl-exr-resonance {fig=f4-05-exr-resonance width=1}
An oscillator without friction, driven from rest. At $\omega = 1$ (accent) the response $\tfrac{1}{2}t\sin t$ grows inside the envelope $\pm t/2$ (dashed). At $\omega = 1.2$ (solid) it beats and never passes $2/0.44 = 4.55$.
:::
