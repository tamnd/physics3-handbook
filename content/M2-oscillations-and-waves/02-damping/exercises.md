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

## Other laws of friction

::: exercise exr:dmp-coulomb-record {level=1 kind=computation}
A block of $\qty{0.20}{kg}$ on a spring of $k = \qty{8.0}{N/m}$ slides on a table and is released from rest at $x = \qty{8.0}{cm}$. @fig:dmp-exr-coulomb is the record of its motion. (a) Read the turning points, and show that they fall by the same amount in each half swing. (b) Find $x_\mathrm{f}$ and the coefficient of kinetic friction $\mu_k$. (c) Where and when does the block stop? (d) What is the period of its swings?
:::

::: figure fig:dmp-exr-coulomb {fig=m2-02-exr-coulomb width=1}
The record of a block on a spring that slides on a table with dry friction, released from rest at \qty{8.0}{cm}. The dots mark the turning points (@exr:dmp-coulomb-record).
:::

::: exercise exr:dmp-which-law {level=2 kind=computation}
Three oscillators, each released at $\qty{100}{mm}$, give these amplitudes every \qty{10}{s}. @fig:dmp-exr-which-law plots them.

| $t$ (s) | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| record 1, $A$ (mm) | 100 | 80 | 60 | 40 | 20 |
| record 2, $A$ (mm) | 100 | 66.7 | 50.0 | 40.0 | 33.3 |
| record 3, $A$ (mm) | 100 | 70.0 | 49.0 | 34.3 | 24.0 |

(a) Which law of friction does each record follow? (b) For each one, find the constant of its envelope: the fall of $A$ per second, the damping rate $\gamma$, or $\kappa$. (c) Which of the three comes to rest within a minute?
:::

::: figure fig:dmp-exr-which-law {fig=m2-02-exr-which-law width=0.85}
The amplitudes of three decays every \qty{10}{s} (@exr:dmp-which-law).
:::

::: exercise exr:dmp-quadratic-halving {level=2 kind=derivation}
(a) Show from @eq:dmp-quadratic-envelope that under quadratic drag the amplitude takes the time $1/(\kappa A)$ to fall from $A$ to $A/2$. Show that the halvings from $A_0$ take $t_1$, $2t_1$, $4t_1$ and so on, with $t_1 = 1/(\kappa A_0)$. (b) The pendulum of @sec:dmp-decay-lab in air has $\kappa = \qty{0.013}{1/(m s)}$. With only this loss, how long would its amplitude take to fall from 15 to \qty{7.5}{cm}, and then to \qty{3.75}{cm}? (c) With only its linear loss, $\gamma/2 = \qty{0.0011}{1/s}$, how long would each halving take? Which loss wins at large amplitude, and which at small?
:::

::: exercise exr:dmp-coulomb-period {level=2 kind=derivation}
A mass on a spring slides with dry friction $F_\mathrm{f}$. (a) Use @eq:dmp-coulomb-force to show that each half swing lasts exactly $\pi/\omega_0$, whatever its amplitude. (b) Show that the turning points lie on two straight lines with the slopes $\pm 2F_\mathrm{f}\omega_0/\pi k$. (c) Show that the energy lost in a cycle is about $4F_\mathrm{f}A$ when $A \gg x_\mathrm{f}$, and that the $Q$ of that cycle, $2\pi E/\Delta E$, is $\pi A/4x_\mathrm{f}$.
:::

::: exercise exr:dmp-heavy-light {level=1 kind=estimation}
Two plastic bottles of the same shape hang on threads \qty{1}{m} long. One is full of sand, \qty{0.95}{kg}; the other is empty, \qty{25}{g}. The air drags on both in the same way. The full one has $Q \approx 620$ in air. Estimate the $Q$ of the empty one, and about how long it swings before its amplitude has fallen to 4 percent.
:::

## The lab

::: exercise exr:dmp-lab-q {level=1 kind=data}
Use the simulated readings of the run in air, the file `extract/air.csv` of the data set `dmp-pendulum-decay`. (a) From swings 0 and 100 only, find the logarithmic decrement and $Q$. The error of each amplitude is \qty{0.8}{mm}; what is the error of your $Q$? (b) Repeat with swings 0 and 50, and with swings 50 and 100. (c) Compare with the fit of all 101 swings in @sec:dmp-decay-lab, $Q \approx 620$, and with its two halves. What do the two-point values show, and what do they hide?
:::

::: exercise exr:dmp-lab-water-period {level=3 kind=context}
A reader makes a real run of @lab:dmp-pendulum-decay with a bottle of $m = \qty{0.950}{kg}$ and $V = \qty{0.50}{L}$. She measures $T = \qty{2.01}{s}$ in air and $T_\mathrm{w} = \qty{3.40}{s}$ in water. (a) Find the added mass $m_\mathrm{a}$ and the ratio $m_\mathrm{a}/\rho V$. Compare it with the values for a sphere and for a long cylinder. (b) She fills the same bottle with lead shot to $\qty{3.0}{kg}$. What period in water does she expect? (c) Why does the water matter less for a heavy bob? What does that mean for a pendulum clock, whose bob swings in air?
:::

::: exercise exr:dmp-lab-mixed {level=3 kind=data}
@fig:dmp-exr-lab-mixed shows the logarithmic decrement of each block of 20 swings of the simulated run in air, against the mean amplitude $\bar{A}$ of the block, with its standard error. (a) Show from the sum in @sec:dmp-friction-laws, with no dry friction, that $\Lambda = (\gamma/2 + \kappa\bar{A})\,T$ should be a straight line. (b) Draw the line that fits best, and find $\gamma/2$ and $\kappa$ from its intercept and slope, with $T = \qty{2.006}{s}$. (c) Find $C_\mathrm{D}$ as in @sec:dmp-decay-lab, and compare with the result of the two halves. Why are the errors so large?
:::

::: figure fig:dmp-exr-lab-mixed {fig=m2-02-exr-lab-mixed width=0.85}
Simulated readings, not a measurement. The logarithmic decrement $\Lambda$ of each block of 20 swings of the run in air against the mean amplitude of the block, with the standard error of each (@exr:dmp-lab-mixed).
:::
