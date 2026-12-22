---
title: Exercises
---

## Free motion

::: exercise exr:sod-predict-check {level=1 kind=computation}
The body of @fig:sod-predict has $\omega_0 = \qty{20}{s^{-1}}$ and $\gamma = \qty{2}{s^{-1}}$, and is driven from rest by $F_0/m = \qty{2}{m/s^2}$ at $\omega = \qty{16}{s^{-1}}$, the oscillator of @ex:sod-steady. (a) Take from the example the amplitude $X$ of the steady state and the constants $A$ and $B$ of the transient, and find the amplitude $\sqrt{A^2 + B^2}$ of the transient at the start. (b) When has the transient fallen to one percent of $X$, and how many periods of the drive is that? (c) At which angular frequency does the body swing after five seconds, and how large is its swing next to the static stretch $F_0/k$? Compare with your prediction.
:::

::: exercise exr:sod-roots-read {level=1 kind=derivation}
@fig:sod-exr-roots marks the roots of the characteristic equations of three oscillators, a, b and c, in the complex plane. (a) For each, write the equation $\ddot x + b_1\dot x + b_0 x = 0$ that has these roots, and its general real solution. (b) Which of the three swings, and with which angular frequency? (c) Which of them dies fastest in the long run, and which slowest?
:::

::: figure fig:sod-exr-roots {fig=f3-13-exr-roots width=0.5}
The roots of the characteristic equations of the three oscillators of @exr:sod-roots-read, on a grid of 1 in the real and the imaginary part; the double root of b is drawn as a ring round its dot.
:::

::: exercise exr:sod-classify {level=1 kind=derivation}
Find the roots of the characteristic equation and the general real solution of each equation, and say whether its solutions swing, decay, grow or do both. (a) $\ddot x - 9x = 0$. (b) $\ddot x + 9x = 0$. (c) $\ddot x + 4\dot x + 4x = 0$. (d) $\ddot x + 2\dot x + 10x = 0$. (e) $2\ddot x + 5\dot x + 2x = 0$. (f) $\ddot x - 2\dot x + 5x = 0$.
:::

::: exercise exr:sod-door {level=2 kind=computation}
A door closer makes a door obey $\ddot\theta + 2\gamma\dot\theta + \omega_0^2\theta = 0$, with $\theta$ the angle from the closed position and $\omega_0 = \qty{2.0}{s^{-1}}$. The door is let go at rest from $\theta = \qty{1.2}{rad}$. (a) For a closer set to critical damping, find $\theta(t)$ and the time at which the door is within \qty{0.01}{rad} of closed. (b) A closer set too stiff has $\gamma = 2\omega_0$. Find $\theta(t)$ and the same time. (c) Why is the more strongly damped door the slower one to close?
:::

::: exercise exr:sod-decay-record {level=1 kind=data}
A body of \qty{0.50}{kg} on a spring with a damper is lifted and let go, and @fig:sod-exr-decay shows its position. (a) Read the time from the first peak to the sixth, and so the period $T_\mathrm{d}$. (b) Read the heights of the first and the sixth peak, and find the logarithmic decrement and the damping rate $\gamma$. (c) Find $\omega_0$, the spring constant $k$, the damping constant $b$ and $Q$.
:::

::: figure fig:sod-exr-decay {fig=f3-13-exr-decay width=0.8}
The position of the body of @exr:sod-decay-record against the time, on a grid of \qty{0.4}{s} and \qty{10}{mm}.
:::

::: exercise exr:sod-worn {level=2 kind=computation}
The shock absorber of the car of @ex:sod-car wears, and its damping constant falls to half, with the same mass and spring. (a) Find the new $\gamma$, $\omega_\mathrm{d}$, $Q$ and the ratio of two neighbouring peaks. (b) After how many periods does a bump fall to a tenth of its height, before and after the wear? (c) Why does the period hardly change?
:::

::: exercise exr:sod-ring-trace {level=2 kind=data}
A capacitor is charged and then joined to a coil of \qty{22}{mH}, and @fig:sod-exr-ring shows the voltage across it. (a) Read the period of the ring and the time in which its amplitude halves. (b) Find $\omega_\mathrm{d}$, $\gamma$ and $\omega_0$. (c) Find the capacitance, the resistance of the loop and $Q$. How much does it change $C$ if you take $\omega_0 = \omega_\mathrm{d}$?
:::

::: figure fig:sod-exr-ring {fig=f3-13-exr-ring width=0.8}
The voltage across the capacitor of @exr:sod-ring-trace against the time, on a grid of \qty{0.1}{ms} and \qty{0.5}{V}.
:::

::: exercise exr:sod-energy-q {level=3 kind=derivation}
(a) Show that the energy of a lightly damped oscillator falls as $e^{-2\gamma t}$, if it is averaged over a period. (b) Show that the fraction of its energy that it loses in one period is close to $2\pi/Q$ when $Q$ is large. (c) Find this fraction exactly and from $2\pi/Q$ for the tuning fork of @sec:sod-damped, with $Q = \pi \times 4400$, and for the circuit of @lab:sod-rc-rlc, with $\gamma = \qty{725.7}{s^{-1}}$ and $\omega_\mathrm{d} = \qty{9877}{s^{-1}}$. Where does the rule fail?
:::

## Driven motion and resonance

::: exercise exr:sod-slow-fast {level=1 kind=computation}
An oscillator with $Q = 5$ is driven at $\omega = 0.1\,\omega_0$, at $\omega_0$ and at $10\,\omega_0$. For each, find the amplitude in units of the static stretch $F_0/k$ and the lag $\varphi$, from @eq:sod-steady-state written with $\omega/\omega_0$ and $Q$. Which term of the denominator wins in each case?
:::

::: exercise exr:sod-from-rest {level=2 kind=computation}
Solve $\ddot x + 2\dot x + 17x = 4\cos 3t$ with $x(0) = 0$ and $\dot x(0) = 0$. (a) Find the steady state with the complex amplitude, and its amplitude and lag. (b) Fix the two constants of the transient. (c) Find $x(1)$, and the parts of it that come from the steady state and from the transient. (d) When has the transient fallen to one percent of the amplitude of the steady state?
:::

::: exercise exr:sod-lag-read {level=2 kind=data}
A shaker drives a mass on a spring at \qty{50}{Hz}, and @fig:sod-exr-lag shows the force and the position. The oscillator has $Q = 5$. (a) Read the time by which the position lags behind the force, and so $\varphi$. (b) Is the drive below or above $\omega_0$? (c) Find $\omega/\omega_0$, the natural frequency $f_0$ and the amplitude in units of $F_0/k$.
:::

::: figure fig:sod-exr-lag {fig=f3-13-exr-lag width=0.8}
The force of the shaker in newtons (top, muted) and the position of the mass in millimetres (bottom, solid) of @exr:sod-lag-read against the same time, on a grid of \qty{2.5}{ms}.
:::

::: exercise exr:sod-curve-read {level=2 kind=data}
A motor drives a body of \qty{0.40}{kg} on a spring at a set frequency, with a force of fixed amplitude, and the mean power that it gives is measured. @fig:sod-exr-curve shows the power against the frequency. (a) Read the frequency of the peak, the peak power and the two frequencies at half power. (b) Find $Q$ and $\gamma$. (c) Find the amplitude $F_0$ of the force from @eq:sod-power.
:::

::: figure fig:sod-exr-curve {fig=f3-13-exr-curve width=0.8}
The mean power given by the motor of @exr:sod-curve-read against the drive frequency, on a grid of \qty{0.05}{Hz} and \qty{1}{mW}.
:::

::: exercise exr:sod-washer {level=2 kind=computation}
A washing machine of \qty{80}{kg} stands on feet with the stiffness \qty{8.0e4}{N/m} and has $Q = 4$ for its up and down motion. Its drum has an unbalance whose force has the amplitude $m_\mathrm{u} e\,\omega^2$, with $m_\mathrm{u} e = \qty{0.010}{kg.m}$. (a) Find the natural frequency $f_0$. (b) Find the amplitude of the motion when the drum spins at its own natural frequency, and at 1200 turns a minute, \qty{20}{Hz}. (c) A phone lies on top. Find the amplitude of the acceleration of the top in each case. At which of the two speeds is the motion larger, and at which is the shaking felt more?
:::

::: exercise exr:sod-beats {level=3 kind=derivation}
An oscillator with no damping and $\omega_0 = \qty{20}{s^{-1}}$ is driven from rest by $F_0/m = \qty{1}{m/s^2}$ at $\omega = \qty{18}{s^{-1}}$, and @fig:sod-exr-beats shows its motion. (a) Find the solution, and write it as a product of two sines. (b) Find the largest swing and the times at which the motion stops, and check them on the figure. (c) What happens as $\omega$ nears $\omega_0$? (d) With a small damping, what does the motion become after a long time?
:::

::: figure fig:sod-exr-beats {fig=f3-13-exr-beats width=0.8}
The position of the oscillator of @exr:sod-beats against the time, from rest, on a grid of \qty{1}{s} and \qty{0.01}{m}.
:::

::: exercise exr:sod-nine {level=2 kind=computation}
In Europe, stations on medium wave are \qty{9}{kHz} apart. (a) For the circuit of @ex:sod-width, with $Q = 50$ at \qty{1000}{kHz}, find the fraction of the peak power that it takes from the two stations next to the one it is tuned to. (b) Which $Q$ is needed for both neighbours to give at most a tenth of the peak power? (c) Find the width of that circuit. A station sends its sound on a band about \qty{4.5}{kHz} each side of its carrier: what does the narrow circuit do to the high notes?
:::

## Superposition and the lab

::: exercise exr:sod-square {level=2 kind=computation}
A body of \qty{1}{kg} on a spring of \qty{9}{N/m}, so with $\omega_0 = \qty{3}{s^{-1}}$, and with $Q = 20$, is driven by the first three terms of a square wave, $\sin t + \tfrac13\sin 3t + \tfrac15\sin 5t$ in newtons. (a) Find the amplitude and the lag of the response to each term. (b) Which term gives the largest motion, and by how much? (c) What does the motion look like?
:::

::: exercise exr:sod-lab-resistor {level=3 kind=computation}
In the RLC circuit of @lab:sod-rc-rlc, with the nominal $L = \qty{100}{mH}$, $C = \qty{0.100}{\micro F}$, a coil of \qty{38}{Ω} and the divider of $R_\mathrm{d} = \qty{94}{kΩ}$ across the capacitor, the voltage obeys a second-order equation with the characteristic equation
$$ s^2 + \left(\frac{R}{L} + \frac{1}{R_\mathrm{d} C}\right)s + \frac{1 + R/R_\mathrm{d}}{LC} = 0 , $$
with $R$ the resistance of the loop. (a) The \qty{100}{Ω} resistor is replaced by one of \qty{470}{Ω}. Find $\gamma$, $\omega_0$, $\omega_\mathrm{d}$ and $Q$. (b) By what factor does each extreme of the ring shrink next to the one before? If the first lies \qty{2.1}{V} from the final value, how many lie more than \qty{0.20}{V} from it, as the fit of the lab needs? (c) Which resistor in place of the \qty{100}{Ω} makes the circuit critically damped?
:::
