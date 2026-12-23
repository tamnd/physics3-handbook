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

## Delays and convolution

::: exercise exr:lpl-delay-practice {level=1 kind=computation}
With $t$ in seconds, find the transforms of (a) $3\,\Theta(t - 2)$ and (b) $(t - 1)\,\Theta(t - 1)$. (c) Find the signal whose transform is $e^{-3s}/(s + 1)$. (d) Write the transform of a pulse of \qty{2}{V} from $t = \qty{1}{s}$ to $t = \qty{4}{s}$.
:::

::: exercise exr:lpl-convolution-check {level=2 kind=derivation}
(a) Compute $e^{-t} * e^{-2t}$ from the integral of @sec:lpl-shifts, and check the result with @eq:lpl-convolution. (b) In the same two ways, show that $\Theta * e^{-at} = (1 - e^{-at})/a$ for $t > 0$.
:::

::: exercise exr:lpl-ramp {level=2 kind=computation}
The RC circuit of @ex:lpl-rc-pulse, with $\tau = \qty{1.0}{ms}$ and empty at the start, is driven by the ramp $x = kt$ with $k = \qty{1}{V/ms}$. (a) Find $v_C(t)$. (b) Find $v_C$ at \qty{5}{ms}, and how far it lags behind the input. @fig:lpl-exr-ramp draws the two.
:::

::: figure fig:lpl-exr-ramp {fig=f4-05-exr-ramp width=1}
A ramp of \qty{1}{V/ms} (ink) on the RC circuit with $\tau = \qty{1.0}{ms}$. The capacitor (accent) starts flat and then follows the ramp, \qty{1}{V} below it, which is the delay $\tau$ in time (dashed).
:::

::: exercise exr:lpl-two-pulses {level=2 kind=computation}
The RC circuit of @ex:lpl-rc-pulse receives two pulses of \qty{5.0}{V}, each \qty{1.0}{ms} long. They start at \qty{1.0}{ms} and \qty{3.0}{ms}. (a) Write $V_C(s)$. (b) Find $v_C$ at the end of the second pulse, and compare it with the peak of a single pulse. @fig:lpl-exr-two-pulses draws the response.
:::

::: figure fig:lpl-exr-two-pulses {fig=f4-05-exr-two-pulses width=1}
Two pulses of \qty{5.0}{V} on the RC circuit with $\tau = \qty{1.0}{ms}$. The input (ink) and the capacitor (accent). The second peak, \qty{3.59}{V}, stands above the first, \qty{3.16}{V} (dashed), since the capacitor still holds \qty{0.43}{V} from the first pulse.
:::

## Circuits in the s plane

::: exercise exr:lpl-rl-divider {level=1 kind=computation}
A resistor of \qty{100}{\Omega} and a coil of \qty{10}{mH} in series are driven by the voltage $x$. (a) Find the transfer function to the voltage on the resistor, and its pole. (b) Find that voltage after a step of \qty{2.0}{V}. (c) Find the transfer function to the voltage on the coil. Where does that voltage end, and why?
:::

::: exercise exr:lpl-charged-start {level=2 kind=computation}
The circuit of the opening has no source: a wire takes its place. The capacitor starts at $v_0 = \qty{5.0}{V}$ with no current, and the switch closes at $t = 0$. (a) Use the source $v_0/s$ of @sec:lpl-circuits to find $V_C(s)$. (b) Find $v_C(t)$. (c) When does $v_C$ first reach zero, and what is its lowest value? (d) Show that $v_C$ is \qty{5}{V} minus the step response of @ex:lpl-rlc-step. @fig:lpl-exr-charged draws $v_C$.
:::

::: figure fig:lpl-exr-charged {fig=f4-05-exr-charged width=1}
A charged capacitor rings down through the circuit of the opening. Its voltage (accent) starts at \qty{5.0}{V}, crosses zero at \qty{0.631}{ms} and reaches \qty{-1.75}{V} at \qty{1.047}{ms}. The charge on the plates has reversed. The envelope $\pm 5\sqrt{10/9}\,e^{-\alpha t}$ (dashed) bounds the ring.
:::

::: exercise exr:lpl-overshoot-design {level=3 kind=derivation}
A designer wants the step of the series RLC circuit to overshoot by only \qty{10}{\%}. (a) Show that the first peak overshoots by the fraction $e^{-\pi\alpha/\omega_\mathrm{d}}$ of the step. (b) Write this fraction in terms of $Q = \omega_0/2\alpha$. (c) With $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$, find the $R$ that gives \qty{10}{\%}, and the time of the peak. @fig:lpl-exr-overshoot draws the overshoot against $R$.
:::

::: figure fig:lpl-exr-overshoot {fig=f4-05-exr-overshoot width=1}
The overshoot of the step against $R$, for $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$. It falls from \qty{100}{\%} at $R = 0$ to zero at $R_\mathrm{c} = \qty{632}{\Omega}$. The dots mark \qty{35.1}{\%} at \qty{200}{\Omega} and \qty{10}{\%} at \qty{374}{\Omega}.
:::

## The lab

::: exercise exr:lpl-lab-poles {level=2 kind=computation}
Use the result of @sec:lpl-rlc-lab. (a) From $T_\mathrm{d} = \qty{2.0941}{ms}$ and $\Lambda = 2.0943$, find $\alpha$, $\omega_\mathrm{d}$, the poles and $Q$. (b) Another reader with the same \qty{100}{mH} coil finds $T_\mathrm{d} = \qty{2.12}{ms}$ and $\Lambda = 2.6$. Find the total resistance and the capacitance of that circuit.
:::

::: exercise exr:lpl-lab-sampling {level=3 kind=computation}
The lab samples every $\Delta = \qty{110}{\mu s}$, so the highest sample can miss the first peak by up to $\Delta/2$. (a) Show that near the peak at $t_\mathrm{p} = \pi/\omega_\mathrm{d}$, the overshoot is $A_1\bigl[1 - \tfrac{1}{2}\omega_0^2(t - t_\mathrm{p})^2\bigr]$ to second order. (b) How low can the highest sample read, as a fraction of $A_1$? (c) What interval $\Delta$ keeps this error below \qty{0.1}{\%} with no parabola? @fig:lpl-exr-sampling shows the samples near the peak.
:::

::: figure fig:lpl-exr-sampling {fig=f4-05-exr-sampling width=1}
The first peak of the lab ring, from the model, with the samples every \qty{110}{\mu s} (dots). The highest sample, at \qty{1.10}{ms}, reads \qty{6.731}{V}. The parabola through it and its two neighbours (dashed) has its top at \qty{6.7515}{V}, close to the true peak of \qty{6.7546}{V} at \qty{1.047}{ms}.
:::
