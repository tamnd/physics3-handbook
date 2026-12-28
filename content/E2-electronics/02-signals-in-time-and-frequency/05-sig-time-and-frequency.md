---
title: One circuit, two pictures
---

A filter can be described in two ways. Its frequency response says what it does to each sine, and a Bode plot draws it. Its step response says what it does when the input jumps, and an oscilloscope shows it. The two are not separate facts about the circuit. A step is a sum of sines, as a square wave is, so the response to a step is fixed once the response to every sine is known. @sec:sig-second-order saw this for the RLC circuit: a tall peak goes with long ringing. This section makes the link exact for the RC low-pass, and then uses it in both directions, on the edges of a square wave and on its flat tops.

## Rise time

Let the input of the RC low-pass of @fig:sig-rc-filters(a) jump from $0$ to $V_0$ at $t = 0$, with the capacitor empty. The output is the voltage of the capacitor as it charges through $R$, which E1 found in @eq:cur-rc-charge:
$$ V_\mathrm{out}(t) = V_0\left(1 - \mathrm{e}^{-t/RC}\right) . $$
It starts at once, with the slope $V_0/RC$, and it never reaches $V_0$ in a finite time. The time constant $RC$ is the time to reach $1 - \mathrm{e}^{-1} = 63$ percent of the step. An oscilloscope gives a number that does not need the end of the curve, and that works for any shape of edge.

::: definition def:sig-rise-time (Rise time)
The **rise time** $t_\mathrm{r}$ of a step response is the time that the output takes to go from 10 percent to 90 percent of its final change.
:::

The 10 percent and the 90 percent keep the slow start and the slow end of a real edge out of the number. For the RC low-pass the rise time follows from the exponential, and it is tied to the corner frequency.

::: derivation der:sig-rise-time (Rise time and corner frequency)
The output reaches the fraction $p$ of the step when $1 - \mathrm{e}^{-t/RC} = p$, at $t = -RC\ln(1 - p)$. So it reaches 10 percent at $t_{10} = RC\ln(10/9)$ and 90 percent at $t_{90} = RC\ln 10$, and the rise time is
$$ t_\mathrm{r} = t_{90} - t_{10} = RC\ln 9 = 2.20\,RC . $$
The corner is $f_\mathrm{c} = 1/(2\pi RC)$ by @eq:sig-corner, so $RC = 1/(2\pi f_\mathrm{c})$, and
$$ t_\mathrm{r}\,f_\mathrm{c} = \frac{\ln 9}{2\pi} = 0.350 . $$ {#eq:sig-rise-time}
:::

A narrow band means a slow edge, and a wide band a fast one (@fig:sig-two-pictures). The product of the two is a pure number that does not depend on $R$ or $C$. For other filters with no peak the number is close to $0.35$ as well, from about $0.33$ to $0.35$, so @eq:sig-rise-time serves as a rule of thumb for any amplifier, cable or instrument: give the bandwidth and you know the fastest edge that comes through, and the other way round. A filter with a peak rises faster than the rule says, but it overshoots and rings, as @fig:sig-rlc-step showed.

::: figure fig:sig-two-pictures {fig=e2-02-two-pictures width=1}
The RC low-pass of @ex:sig-corner, $\qty{10}{kΩ}$ and $\qty{10}{nF}$, in two pictures. (a) The step response: the output rises from 10 percent to 90 percent of the step in $t_\mathrm{r} = \qty{220}{\mu s}$, which is $2.20$ time constants. (b) The frequency response: the gain is $-3$ dB at $f_\mathrm{c} = \qty{1.59}{kHz}$. The product $t_\mathrm{r}f_\mathrm{c}$ is $0.350$.
:::

::: example ex:sig-rise-time (Rise times from bandwidths)
*Problem.* (a) Find the rise time of the RC low-pass of @ex:sig-corner. (b) An oscilloscope is sold as "$\qty{100}{MHz}$", which is the $-3$ dB frequency of its input. What is the shortest rise time it can show? (c) An edge whose true rise time is $\qty{10}{ns}$ is viewed on this oscilloscope. About what rise time does the screen show?

*Solution.* (a) $RC = \qty{100}{\mu s}$, so $t_\mathrm{r} = 2.20 \times \qty{100}{\mu s} = \qty{220}{\mu s}$, which is also $0.350/\qty{1592}{Hz}$. (b) A perfect step on the input comes out with the rise time of the instrument, $0.35/\qty{100}{MHz} = \qty{3.5}{ns}$. Nothing faster can be seen. (c) An edge that passes through two stages that are each slow is slowed by both. A rule of thumb for stages with no peaks adds the squares: $\sqrt{(10)^2 + (3.5)^2}\ \mathrm{ns} = \qty{10.6}{ns}$.

*Check.* The rule of (c) reads 6 percent too high. To read a rise time within 2 percent or so, the instrument must be about five times faster than the edge, and its bandwidth five times larger than $0.35/t_\mathrm{r}$. This is why a fast oscilloscope costs much more than a slow one.
:::

## A square wave through a low-pass

A square wave is a step up and then a step down, again and again. Through an RC low-pass each half period is a piece of an exponential with the time constant $RC$, rising toward the top or falling toward the bottom. When a half period $T/2$ is long compared with $RC$, each piece nearly arrives before the next step, and the output is a square wave with rounded corners. When it is short, the output turns back long before it arrives.

The swing in the steady state follows from the pieces. Let the input go from $0$ to $V_0$, and let the output go from $V_\text{min}$ to $V_\text{max}$. In a half period a gap to the target shrinks by the factor $a = \mathrm{e}^{-T/(2RC)}$, so $V_0 - V_\text{max} = a(V_0 - V_\text{min})$ on the way up and $V_\text{min} = aV_\text{max}$ on the way down. These give
$$ V_\text{max} = \frac{V_0}{1 + a} , \qquad V_\text{min} = \frac{aV_0}{1 + a} , \qquad a = \mathrm{e}^{-T/(2RC)} = \mathrm{e}^{-\pi f_\mathrm{c}/f} . $$ {#eq:sig-square-levels}
At $f_\mathrm{c} = f$, $a = \mathrm{e}^{-\pi} = 0.043$, and the output swings from $\qty{0.041}{V}$ to $\qty{0.959}{V}$ for a step of $\qty{1}{V}$: the answer of @ex:sig-predict-square, found there from the sines.

@fig:sig-square-filters(a) shows three corners. With the corner at $\qty{10}{kHz}$, ten times the frequency of the wave, the rise time is $0.35/\qty{10}{kHz} = \qty{35}{\mu s}$, a fourteenth of the half period, and the wave still looks square. With the corner at the frequency of the wave, the corners are round, but the swing is nearly full. With the corner at $\qty{0.3}{kHz}$, below the fundamental, the output never comes close to either level: it is a small wave of rising and falling curves about the mean $\qty{0.5}{V}$, nearly a triangle. The mean always comes through, because the gain at $0$ Hz is 1.

::: figure fig:sig-square-filters {fig=e2-02-square-filters width=1}
Square waves through RC filters. (a) A square wave of $\qty{1}{kHz}$ from $\qty{0}{V}$ to $\qty{1}{V}$ (thin grey line) through a low-pass with its corner at $\qty{0.3}{kHz}$ (dashed), $\qty{1}{kHz}$ (colour) and $\qty{10}{kHz}$ (solid). The swing is $\qty{0.28}{V}$ to $\qty{0.72}{V}$, $\qty{0.04}{V}$ to $\qty{0.96}{V}$, and the full $\qty{0}{V}$ to $\qty{1}{V}$ with edges that rise in $\qty{35}{\mu s}$. (b) A square wave of $\qty{100}{Hz}$ between $\qty{-1}{V}$ and $\qty{1}{V}$ through a high-pass with its corner at $\qty{8}{Hz}$: the edges keep their full height of $\qty{2}{V}$, but each flat top sags by a quarter of the amplitude.
:::

So the sines and the edges say the same thing in two languages. To keep a square wave square, a filter must pass its harmonics up to about the tenth; in time, its rise time must be a small part of a half period. Both lead to a corner about ten times the frequency of the wave.

## A square wave through a high-pass: the sag

The high-pass of @fig:sig-rc-filters(b) has the opposite step response. When the input jumps by $V_0$, the capacitor cannot change its voltage at once, so the whole jump appears across the resistor. Then the capacitor charges, and the output decays as $V_0\,\mathrm{e}^{-t/RC}$. The edges pass in full; what the filter loses is the flat part after them.

A square wave between $-A$ and $+A$ through a high-pass whose corner $f_\mathrm{L} = 1/(2\pi RC)$ is far below the frequency $f$ of the wave keeps its edges but sags along each flat top. In a half period the output decays by the factor $\mathrm{e}^{-T/(2RC)}$, close to 1. Each top starts close to $+A$, above it by half the drop, so it falls by about $A\,T/(2RC)$, and as a fraction of the amplitude the sag is
$$ \frac{\Delta V}{A} \approx \frac{T}{2RC} = \frac{\pi f_\mathrm{L}}{f} \qquad (f_\mathrm{L} \ll f) . $$ {#eq:sig-tilt}
A high-pass with its corner at $\qty{8}{Hz}$ makes a square wave of $\qty{100}{Hz}$ sag by $\pi \times 8/100 = 0.25$ of its amplitude, as in @fig:sig-square-filters(b), and a square wave of $\qty{1}{kHz}$ by $0.025$. The sines say the same. The sag is the loss of the lowest harmonics, which sit closest to the corner: at $\qty{100}{Hz}$ the high-pass of $\qty{8}{Hz}$ takes only $0.3$ percent from the size of the fundamental, but it turns its phase by $\arctan(8/100) = 4.6^\circ$, and a fundamental that is out of step with the higher harmonics no longer adds up to a flat top.

The two results make a pair that holds for any filter. The high corner of a circuit shows in the edges of a square wave, and the low corner shows in its flat tops. An oscilloscope set to AC coupling puts a high-pass in front of its input, with a corner of a few hertz, and a slow square wave seen on it sags in just this way. The sound card of @sec:sig-sound-card has the same kind of high-pass at its input, and its sag is how you find its corner.

::: check chk:sig-time-frequency
1. An amplifier passes from $\qty{20}{Hz}$ to $\qty{20}{kHz}$ with no peaks. Estimate the rise time of its output when the input jumps.
2. A step response is measured to rise from 10 percent to 90 percent in $\qty{2.0}{\mu s}$. Estimate the upper corner of the circuit.
3. A square wave of $\qty{2}{kHz}$ from $\qty{0}{V}$ to $\qty{1}{V}$ goes into an RC low-pass with $RC = \qty{0.25}{ms}$. Find the highest and the lowest voltage of the output in the steady state.
4. A square wave of $\qty{50}{Hz}$ should sag by less than 2 percent through a coupling capacitor. Where must the corner of the high-pass be?
:::
