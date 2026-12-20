---
title: Problems
---

Take $g = \const{g}$. Give each answer with the number of significant figures of the data.

## The decay and the equation

::: exercise exr:dmp-swing-count {level=1 kind=computation}
A swing loses 5.0 % of its amplitude in each swing, the same fraction each time. (a) Find its logarithmic decrement $\Lambda$ and its quality factor $Q$. (b) After how many swings has its amplitude halved? (c) What fraction of its energy does it lose in each swing?
:::

::: exercise exr:dmp-units {level=1 kind=derivation}
(a) Show from @eq:dmp-equation that the drag constant $b$ has the unit kg/s, and that $\gamma = b/m$ has the unit $\unit{1/s}$. (b) Show that $Q = \omega_0/\gamma$ has no unit. (c) Show that $b_\mathrm{c} = 2\sqrt{km}$ has the unit of $b$.
:::

::: exercise exr:dmp-trace {level=1 kind=computation}
@fig:dmp-exr-trace is the record of a mass on a spring released from rest. (a) Read the start $x_0$, the fourth maximum after the start and its time, and find the period $T_\mathrm{d}$. (b) Find the logarithmic decrement $\Lambda$ and $Q$. (c) Find the damping rate $\gamma$.
:::

::: figure fig:dmp-exr-trace {fig=m2-02-exr-trace width=1}
A recorded decay of a mass on a spring, released from rest. The dots mark the maxima (@exr:dmp-trace).
:::

::: exercise exr:dmp-roots {level=2 kind=computation}
@fig:dmp-exr-roots shows the roots of the characteristic equations of three oscillators, A, B and C, in units of $\unit{1/s}$. For each one, find $\gamma$ and $\omega_0$ from the roots, name its regime, and find $Q$. Hint: the roots of $s^2 + \gamma s + \omega_0^2 = 0$ have the sum $-\gamma$ and the product $\omega_0^2$.
:::

::: figure fig:dmp-exr-roots {fig=m2-02-exr-roots width=0.85}
The roots of three damped oscillators in the complex plane, in units of $\unit{1/s}$: a pair A, a double root B and two real roots C (@exr:dmp-roots).
:::

::: exercise exr:dmp-shift {level=1 kind=computation}
For what quality factor is the period of a damped oscillator 1.0 % longer than with no damping? Use @eq:dmp-omega-d, and compare with the approximation @eq:dmp-shift.
:::

## The regimes

::: exercise exr:dmp-critical-check {level=2 kind=derivation}
At critical damping the motion is $x = (C + Dt)e^{-\omega_0t}$, @eq:dmp-critical. (a) Find $C$ and $D$ for a start at $x_0$ with the velocity $v_0$. (b) Show that the motion crosses zero at a time $t > 0$ only if $v_0 < -\omega_0x_0$, for $x_0 > 0$. (c) A door at $x_0 = 90^\circ$ is pushed toward the frame with $v_0 = -2\omega_0x_0$. When does it reach the frame?
:::

::: exercise exr:dmp-bounce {level=2 kind=context}
A mechanic pushes down one corner of a car and lets go. @fig:dmp-exr-bounce is the record. The corner carries $m = \qty{350}{kg}$. (a) Read the first overshoot and the period $T_\mathrm{d}$. (b) Find $\gamma$, $\omega_0$ and the damping ratio $b/b_\mathrm{c}$. (c) Find the spring constant $k$ and the drag constant $b$ of that corner. (d) Is the damper worn?
:::

::: figure fig:dmp-exr-bounce {fig=m2-02-exr-bounce width=1}
The bounce test of one corner of a car: the displacement of the body after it is pushed down by $x_0$ and let go (@exr:dmp-bounce).
:::

::: exercise exr:dmp-meter {level=3 kind=context}
The needle of an analogue meter has $f_0 = \qty{2.0}{Hz}$ with no damping. Its reading counts as settled when the needle stays within 2 % of the change from its new value. (a) How long does the needle take to settle at critical damping? (b) The designer accepts an overshoot of 2 %. What damping rate $\gamma$ should she choose, and how much time does it save? (c) Why might a meter maker still choose a damping a little above this value?
:::

::: exercise exr:dmp-cross {level=3 kind=derivation}
A strongly damped oscillator, $\gamma > 2\omega_0$, starts at $x_0 > 0$ with the velocity $v_0$. (a) Show that it crosses zero at most once. (b) Show that it crosses zero exactly when $v_0 < s_-x_0$, with $s_-$ the more negative root. (c) @fig:dmp-exr-cross shows four starts with $\gamma = 3\omega_0$. Which of them cross, and when?
:::

::: figure fig:dmp-exr-cross {fig=m2-02-exr-cross width=1}
Strong damping, $\gamma = 3\omega_0$, from the same place $x_0$ with four starting velocities $v_0/\omega_0x_0 = +1$, 0, $-1$ and $-3$ (@exr:dmp-cross).
:::

## Energy and Q

::: exercise exr:dmp-energy-rate {level=2 kind=derivation}
(a) Show that the power of the drag force on a damped oscillator is $-b\dot{x}^2$. (b) For weak damping, write $x \approx A\cos(\omega_0t - \varphi)$ over one cycle, and show that the mean of $b\dot{x}^2$ over the cycle is $\gamma E$, with $E = \tfrac12 kA^2$. (c) Show that the energy lost in one cycle is about $2\pi E/Q$.
:::

::: exercise exr:dmp-tuning-fork {level=1 kind=computation}
A tuning fork at $\qty{440}{Hz}$ is struck. Its sound energy falls by 60 dB, a factor of $10^6$, in $\qty{20}{s}$. (a) Find $\gamma$, $\tau$ and $Q$. (b) By what factor has its amplitude fallen in that time?
:::

::: exercise exr:dmp-ligo {level=2 kind=context}
The silica fibres that hang the LIGO mirrors vibrate like violin strings. Take a mode at $\qty{500}{Hz}$ with $Q = 2 \times 10^9$, the highest value measured for these modes [@cumming2020]. (a) Find its energy decay time $\tau$ in days. (b) How long does it take to lose half its energy, and how many cycles does it make in that time? (c) The fibre is set ringing by a small earthquake. Why does it go on ringing long after the shaking has stopped?
:::
