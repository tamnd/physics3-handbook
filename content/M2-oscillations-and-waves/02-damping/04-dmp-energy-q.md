---
title: Energy and the quality factor
---

Take a pendulum and a guitar string with the same damping rate $\gamma$. Both lose their energy in the same time, but in that time the pendulum makes a few swings and the string makes hundreds. The rate does not show this difference, because it counts in seconds. A more useful number counts in swings: how many does the oscillator make before its energy is gone? This number is the answer to the question of the chapter.

## The energy falls exponentially

The energy of the block is $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$, as in Chapter 1. With no damping it stays constant. With damping it falls, and the drag force sets the rate.

::: derivation der:dmp-energy-loss (The energy loss of a damped oscillator)
Differentiate $E$ with respect to time:
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}\,(m\ddot{x} + kx) . $$
By @eq:dmp-equation, $m\ddot{x} + kx = -b\dot{x}$, so
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = -b\dot{x}^2 \le 0 . $$ {#eq:dmp-energy-rate}
The energy never grows. It falls at the rate at which the drag force takes it away, for the power of that force is $Fv = -bv^2$. For weak damping, average over one cycle. The kinetic energy is on average half of $E$, as in Chapter 1, so the mean of $\tfrac12 m\dot{x}^2$ is $E/2$ and the mean of $b\dot{x}^2$ is $(b/m)E = \gamma E$. Then $\mathrm{d}E/\mathrm{d}t \approx -\gamma E$, and
$$ E \approx E_0\,e^{-\gamma t} . $$ {#eq:dmp-energy-decay}
:::

::: lean der:dmp-energy-loss
Lean checks the exact part of this derivation for any motion on a line that obeys the second law with the force $-kx - b\dot{x}$. It shows that $E$ has the derivative $-b\dot{x}^2$ at each time, and that for $b \ge 0$ the energy never grows: $E(t_2) \le E(t_1)$ when $t_1 \le t_2$. The mean over a cycle and @eq:dmp-energy-decay are approximations for weak damping, and Lean does not check them.
:::

The energy falls at the rate $\gamma$, twice the rate $\gamma/2$ of the amplitude, because $E$ is proportional to the square of the amplitude. The time
$$ \tau = \frac{1}{\gamma} $$ {#eq:dmp-tau}
is the [decay time]{.idx key="decay time!of the energy"} of the energy: in the time $\tau$ the energy falls by the factor $e$. @fig:dmp-energy-log shows the exact energy on a logarithmic scale. It falls in steps, fast where the block moves fast and not at all at the turning points, where $\dot{x} = 0$. Averaged over the steps it follows the straight line of @eq:dmp-energy-decay.

::: figure fig:dmp-energy-log {fig=m2-02-energy-log width=1}
The energy of a damped oscillator with $\gamma = \omega_0/10$, released from rest, on a logarithmic scale against $t/T_0$, with $T_0 = 2\pi/\omega_0$. The solid curve is the exact $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$. The dashed line is $E_0e^{-\gamma t}$. At $t = \tau = 1/\gamma = 1.59\,T_0$ the energy has fallen to $E_0/e$.
:::

## The quality factor

::: definition def:dmp-quality-factor (Quality factor)
The **quality factor** of a damped oscillator is
$$ Q = \frac{\omega_0}{\gamma} = \omega_0\tau . $$ {#eq:dmp-q}
It has no unit.
:::

$Q$ is the decay time of the energy measured in radians of the oscillation. There are three useful ways to read it.

First, count cycles. In $Q$ periods the time is $t = Q \times 2\pi/\omega_0 = 2\pi/\gamma$, and the amplitude $e^{-\gamma t/2}$ has fallen to $e^{-\pi} = 0.043$. So $Q$ is the number of cycles in which the amplitude falls to about 4 % of its start, @fig:dmp-q-family. At $Q = 2$ that takes two cycles, and at $Q = 100$ the amplitude still has 69 % of its start after 12 cycles.

::: figure fig:dmp-q-family {fig=m2-02-q-family width=1}
The motion released from rest at $x_0$, over 12 periods, for $Q = 2$, 5, 20 and 100, with its envelope dashed. In about $Q$ cycles the amplitude falls to $e^{-\pi} = 4.3\,\%$ of its start.
:::

Second, measure the energy lost in one cycle. At the turning points $\dot{x} = 0$, and the energy is $\tfrac12 kx^2$ there. From one maximum to the next, one period $T_\mathrm{d}$ later, the energy is multiplied by $e^{-\gamma T_\mathrm{d}}$ exactly, so the fraction lost in one cycle is
$$ \frac{\Delta E}{E} = 1 - e^{-\gamma T_\mathrm{d}} \approx \gamma T_\mathrm{d} \approx \frac{2\pi\gamma}{\omega_0} = \frac{2\pi}{Q} . $$
So for weak damping
$$ Q \approx 2\pi\,\frac{E}{\Delta E} , $$ {#eq:dmp-q-energy}
$2\pi$ times the energy stored over the energy lost in one cycle, @fig:dmp-q-slice. This form needs no drag constant. It gives $Q$ for any oscillator whose loss per cycle is small, whatever the loss is. The loss can be the [internal friction]{.idx} of a string, the sound that a bell sends into the air, or the resistance of a circuit. The approximation keeps the first term of $e^{-u} \approx 1 - u$. The next term makes $2\pi E/\Delta E$ larger than $Q$ by about $\pi$, so the rule is good to about $\pi/Q$.

::: figure fig:dmp-q-slice {fig=m2-02-q-slice width=1 interactive=dmp-energy-loss}
The energy at the start of each of eight cycles of an oscillator with $Q = 50$. The dark top of each bar is the energy lost in that cycle. The fraction is the same in every cycle, $\Delta E/E = 0.118$, close to $2\pi/Q = 0.126$.
:::

Third, take the logarithm of the maxima, as in the next part.

## The logarithmic decrement

A trace of a decay gives the maxima $x_1, x_2, x_3, \dots$, one period apart. Each is the fraction $e^{-\gamma T_\mathrm{d}/2}$ of the one before.

::: definition def:dmp-log-decrement (Logarithmic decrement)
The **logarithmic decrement** of a damped oscillation is the logarithm of the ratio of two successive maxima,
$$ \Lambda = \ln\frac{x_n}{x_{n+1}} = \frac{\gamma T_\mathrm{d}}{2} \approx \frac{\pi}{Q} . $$ {#eq:dmp-log-decrement}
:::

The approximation uses $T_\mathrm{d} \approx T_0 = 2\pi/\omega_0$. On a plot of $\ln x_n$ against $n$ the maxima lie on a straight line of slope $-\Lambda$, @fig:dmp-log-decrement. A fit to all the maxima uses the whole trace, and it is more precise than the ratio of two of them.

::: figure fig:dmp-log-decrement {fig=m2-02-log-decrement width=1}
(a) A decay with $Q = 8$, with a dot on each maximum $x_n$. (b) $\ln x_n$ against $n$ lies on a straight line of slope $-\Lambda$, with $\Lambda = 0.3935$, close to $\pi/Q = 0.3927$.
:::

::: example ex:dmp-swing (The quality factor of a swing)
A swing halves its amplitude in 10 swings. Find $\Lambda$, $Q$ and the fraction of its energy that it loses in each swing, if it loses the same fraction of its amplitude each time.

In 10 swings the amplitude is multiplied by $e^{-10\Lambda} = 1/2$, so
$$ \Lambda = \frac{\ln 2}{10} = 0.0693 , \qquad Q \approx \frac{\pi}{\Lambda} = 45.3 . $$
Each swing keeps $e^{-\Lambda} = 0.933$ of the amplitude before it, and $0.933^2 = 0.871$ of the energy. So it loses 12.9 % of its energy in each swing, while @eq:dmp-q-energy gives $2\pi/Q = 13.9\,\%$. The difference is the $\pi/Q$ of the approximation. A swing of length $L = \qty{2.5}{m}$ has the period $T = 2\pi\sqrt{L/\const{g}} = \qty{3.17}{s}$, so its energy decay time is $\tau = Q/\omega_0 = QT/2\pi = \qty{22.9}{s}$.
:::

::: example ex:dmp-guitar (How long a guitar note lasts)
The open G string of a guitar sounds at $\qty{196}{Hz}$. Take $Q = 1000$. How long does its energy take to fall by a factor of $10^6$?

The damping rate is $\gamma = \omega_0/Q = 2\pi \times \qty{196}{Hz}/1000 = \qty{1.23}{1/s}$, so $\tau = \qty{0.812}{s}$, and the amplitude falls by the factor $e$ in $2\tau = \qty{1.62}{s}$. The energy falls by $10^6$ when $e^{-\gamma t} = 10^{-6}$:
$$ t = \frac{\ln 10^6}{\gamma} = \frac{13.8}{\qty{1.23}{1/s}} = \qty{11.2}{s} , $$
about 2200 cycles. A factor of $10^6$ in energy is a fall of 60 decibels, @fig:dmp-guitar-decay. The [decibel]{.idx}, ten times the logarithm to base 10 of a ratio of powers, has its home in Volume M6. On a decibel scale an exponential decay is a straight line, falling here at 5.35 decibels per second.
:::

::: figure fig:dmp-guitar-decay {fig=m2-02-guitar-decay width=1}
A note at $\qty{196}{Hz}$ with $Q = 1000$. (a) The band between the envelopes of the string over 4 s; the 196 cycles in each second are too close to draw. (b) The energy in decibels, $10\log_{10}(E/E_0)$, a straight line that reaches $-60$ dB at $\qty{11.2}{s}$.
:::

::: example ex:dmp-quartz (A quartz tuning fork)
The crystal of a [quartz watch]{.idx key="quartz tuning fork"} is a small tuning fork that vibrates at $\qty{32768}{Hz}$, which is $2^{15}$ cycles per second. In its sealed can, with no air, [Friedt]{.idx key="Friedt, J.-M."} and [Carry]{.idx key="Carry, É."} measured $Q \approx 10^4$; with the can opened, about $10^3$ [@friedt2007]. Find the decay time of the energy in vacuum, and the shift of the frequency by the damping in air.

In vacuum, $\gamma = \omega_0/Q = 2\pi \times \qty{32768}{Hz}/10^4 = \qty{20.6}{1/s}$, so $\tau = \qty{48.6}{ms}$. The amplitude falls to $e^{-\pi}$ in $Q$ cycles, $10^4/\qty{32768}{Hz} = \qty{0.305}{s}$. In air, with $f_0 = \qty{32768}{Hz}$ and $Q = 10^3$, @eq:dmp-shift gives the shift $f_0/8Q^2 = \qty{0.0041}{Hz}$. The measured frequency falls by $\qty{13}{Hz}$, to $\qty{32755}{Hz}$, when the can is opened [@friedt2007]. That is three thousand times more than the damping can explain. Friedt and Carry trace both changes to the viscous interaction of the prongs with the air [@friedt2007]. The air that moves with the prongs adds to their mass, and a heavier oscillator has a lower frequency.
:::

## The quality factors of real oscillators

@fig:dmp-q-scale and the table place some oscillators on a scale of $Q$.

| Oscillator | $Q$ | Source |
| --- | --- | --- |
| door closer, set to critical damping | 0.5 | @sec:dmp-regimes |
| passenger car on its dampers, $b/b_\mathrm{c} \approx 0.3$ | 1.7 | [@slaski2011] |
| swing that halves its amplitude in 10 swings | 45 | @ex:dmp-swing |
| quartz tuning fork at $\qty{32768}{Hz}$, in air | $10^3$ | [@friedt2007] |
| the same fork in vacuum | $10^4$ | [@friedt2007] |
| silica fibre of a LIGO mirror, violin modes from $\qty{500}{Hz}$ | up to $2 \times 10^9$ | [@cumming2020] |
| superconducting niobium cavity at $\qty{1.3}{GHz}$ | at least $5 \times 10^9$ | [@aune2000] |

::: figure fig:dmp-q-scale {fig=m2-02-q-scale width=1}
Quality factors of real oscillators on a logarithmic scale, from a door closer at critical damping to a superconducting cavity.
:::

From the first row to the last, $Q$ grows by ten powers of ten. A car is tuned near $Q = 1$ so that it bounces only once. The mirrors of the [Advanced LIGO]{.idx key="LIGO"} gravitational wave detectors hang on fibres of [fused silica]{.idx}, and each fibre vibrates like a violin string. [Cumming]{.idx key="Cumming, A. V."} and his colleagues measured $Q$ up to $2 \times 10^9$ for these modes [@cumming2020]. At $\qty{500}{Hz}$ such a $Q$ means an energy decay time $\tau = Q/\omega_0 = \qty{6.4e5}{s}$, more than a week. A high $Q$ crowds the thermal motion of each fibre into a narrow band of frequency round its modes, and leaves the other frequencies quieter. Chapter 3 shows why. The [superconducting cavities]{.idx key="superconducting cavity"} built for the [TESLA accelerator]{.idx} hold a microwave field at $\qty{1.3}{GHz}$ with $Q$ of at least $5 \times 10^9$ [@aune2000]. With no power fed in, a field in such a cavity would ring for $\tau = \qty{0.61}{s}$, almost a billion cycles.

$Q$ belongs to the whole oscillator, not only to its material. The fork has one $Q$ in its can and another in air, and a string has one $Q$ on a guitar and another on a steel bar.

::: estimate est:dmp-clock (The energy that keeps a clock going)
A [tall case clock]{.idx key="pendulum clock"} runs for 8 days while a weight of $\qty{4}{kg}$ sinks $\qty{1.2}{m}$, say. Its pendulum beats seconds, so its period is $T = \qty{2}{s}$ and its length $L = \const{g}T^2/4\pi^2 = \qty{0.994}{m}$. Take a bob of $\qty{1}{kg}$ swinging $3^\circ$ to each side. What $Q$ must the pendulum have at least?

The weight gives the power $P = mgh/t = (\qty{4}{kg})\const{g}(\qty{1.2}{m})/(8 \times \qty{86400}{s}) = \qty{6.8e-5}{W}$, or $\qty{1.36e-4}{J}$ in each period of 2 s. With $m = \qty{1}{kg}$ and $L = \qty{0.994}{m}$, the pendulum holds $E = m\const{g}L(1 - \cos 3^\circ) = \qty{0.0134}{J}$. Some of the power goes to the friction of the gears, so the pendulum itself loses at most $\Delta E = \qty{1.36e-4}{J}$ per cycle, and by @eq:dmp-q-energy
$$ Q \ge 2\pi\,\frac{\qty{0.0134}{J}}{\qty{1.36e-4}{J}} = 620 . $$
A pendulum that rubs at its pivot or drags a large bob through the air cannot keep a clock going on so little power.
:::

::: check chk:dmp-energy-q
1. An oscillator has $\omega_0 = \qty{100}{rad/s}$ and $\gamma = \qty{0.50}{1/s}$. Find $Q$ and $\tau$.
2. An oscillator loses 1 % of its energy in each cycle. Find its $Q$.
3. Two successive maxima of a trace are $\qty{5.0}{mm}$ and $\qty{4.0}{mm}$. Find $\Lambda$ and $Q$.
:::
