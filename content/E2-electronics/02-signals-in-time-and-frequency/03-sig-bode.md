---
title: Bode plots
---

The curves of @fig:sig-rc-gain-phase squeeze all the interest into a corner: the gain falls fast at first and then crawls towards zero, and a gain of $0.01$ cannot be told from $0.001$. Filters, amplifiers and loudspeakers are described over frequencies from a few hertz to many kilohertz, and gains from a thousand to a thousandth. Both call for logarithms. This section takes the logarithm of the gain, in decibels, and of the frequency, and finds that the curves of the last section become nearly straight lines.

## Decibels

::: definition def:sig-decibel (Gain in decibels)
The **gain in decibels** of a network with the voltage gain $\lvert H\rvert$ is
$$ G_\mathrm{dB} = 20\log_{10}\lvert H\rvert . $$ {#eq:sig-db}
For a ratio of two powers, $P_2/P_1$, it is $10\log_{10}(P_2/P_1)$.
:::

The two forms agree. A power in a resistor goes as the square of the voltage, so a ratio of powers in the same resistance is the square of the ratio of voltages, and $10\log_{10}\lvert H\rvert^2 = 20\log_{10}\lvert H\rvert$. The name comes from the telephone engineers of the 1920s, who measured the loss of a line in units of a tenth of a *bel*, a factor of ten in power, named for Alexander Graham Bell [@martin1929].

| Voltage ratio | 1000 | 100 | 10 | 2 | $\sqrt{2}$ | 1 | $1/\sqrt{2}$ | 0.5 | 0.1 | 0.01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Decibels | 60 | 40 | 20 | 6.02 | 3.01 | 0 | $-3.01$ | $-6.02$ | $-20$ | $-40$ |

A few numbers are worth knowing by heart. A factor of 10 in voltage is 20 decibels; a factor of 2 is 6 decibels; a factor of $\sqrt{2}$, a factor of 2 in power, is 3 decibels. A gain below 1 has negative decibels. So the corner of a filter, where the gain is $1/\sqrt{2}$ and the power is half, is the $-3$ dB point, and engineers name a corner that way. The best use of decibels is in a chain. When stages follow one another, each taking the output of the last with no loading, their gains multiply, and the logarithm turns the product into a sum: an amplifier of $+40$ dB followed by a filter of $-3$ dB and an amplifier of $+20$ dB gives $+57$ dB.

A bare decibel is a ratio and not an amount. A level in decibels needs a reference, and the reference is written after the letters: dBV is decibels relative to $\qty{1}{V}$ rms, and the level of a sound in decibels is relative to a small fixed pressure near the faintest sound that we hear. So "60 decibels" says nothing until one knows of what.

## A logarithmic axis of frequency

On a logarithmic axis the same distance means the same factor. A factor of 10 in frequency is a *decade*, and a factor of 2 is an *octave*, the name it has in music. The range of hearing, from $\qty{20}{Hz}$ to $\qty{20}{kHz}$, is three decades, or ten octaves, because $2^{10} = 1024$. On a log axis the bass and the treble get the same room, and a gain that goes as a power of $\omega$ becomes a straight line, as the next lines show.

## The Bode plot of an RC filter

::: figure fig:sig-bode-rc {fig=e2-02-bode-rc width=1}
The Bode plot of the RC low-pass of @ex:sig-corner, with $f_\mathrm{c} = \qty{1.59}{kHz}$. (a) The gain in decibels against the frequency on a log axis: the true curve (solid) and the straight-line sketch (dashed), flat at $0$ dB up to the corner and falling at $20$ dB per decade above it. The two differ most at the corner, by $3.01$ dB. (b) The phase: the true curve and its sketch, $0^\circ$ below $f_\mathrm{c}/10$, $-90^\circ$ above $10f_\mathrm{c}$, and a straight line through $-45^\circ$ at the corner between them.
:::

A **Bode plot** is a pair of plots of a frequency response against the frequency on a log axis: the gain in decibels, and the phase in degrees. Hendrik Bode of Bell Labs used them in the 1930s to design the amplifiers of the long-distance telephone, and he showed how far a designer can get with the straight lines and nothing else [@bode1945]. @fig:sig-bode-rc is the Bode plot of the low-pass of @ex:sig-corner.

::: derivation der:sig-straight-lines (The straight lines of the RC low-pass)
By @eq:sig-lowpass-gain the gain in decibels is
$$ G_\mathrm{dB} = -10\log_{10}\left(1 + (\omega/\omega_\mathrm{c})^2\right) . $$
For $\omega \ll \omega_\mathrm{c}$ the bracket is close to 1, and $G_\mathrm{dB} \approx 0$. For $\omega \gg \omega_\mathrm{c}$ the bracket is close to $(\omega/\omega_\mathrm{c})^2$, and
$$ G_\mathrm{dB} \approx -20\log_{10}\frac{\omega}{\omega_\mathrm{c}} . $$ {#eq:sig-slope}
Against $\log_{10}\omega$ this is a straight line. It falls by 20 decibels when $\omega$ grows by a factor of 10, and it crosses $0$ dB at $\omega = \omega_\mathrm{c}$, where it meets the line of low frequency.
:::

The two lines make the *straight-line sketch* of the gain: flat at 0 dB up to the corner, then down at $20$ dB per decade, which is $6$ dB per octave. The true curve keeps below the sketch and is closest to it far from the corner. At the corner it is $3.01$ dB down, where the sketch says $0$. An octave away, at $f_\mathrm{c}/2$ and at $2f_\mathrm{c}$, the true values are $-0.97$ dB and $-6.99$ dB, where the sketch gives $0$ and $-6.02$: the sketch is wrong by 1 decibel there, and by less farther out. A sketch that is never off by more than 3 decibels can be drawn in a few seconds with a ruler, and it is how designers think about filters.

The phase has a sketch too: $0^\circ$ up to a tenth of the corner, $-90^\circ$ from ten times the corner, and a straight line through $-45^\circ$ at the corner between the two. It is never off by more than $5.7^\circ$, the phase of @ex:sig-corner at a tenth of the corner. The high-pass of @eq:sig-highpass is the mirror image: its gain rises at $20$ dB per decade up to the corner and is flat above it, and its phase goes from $+90^\circ$ down to $0^\circ$.

Why does the slope have the value $20$ dB per decade? Far above the corner the capacitor is nearly a wire, the current is set by $R$ only, and the voltage of the capacitor is that current times $1/(\omega C)$: one factor of $\omega$ in the denominator. Each such factor gives $20$ dB per decade. A circuit with two capacitors, or a capacitor and a coil, can have $\omega^2$ there, and @sec:sig-second-order meets the slope of $40$ dB per decade that follows.

## Stages in a chain

::: figure fig:sig-cascade {fig=e2-02-cascade width=1}
The straight-line sketches of a band of frequencies built from two filters in a chain, with no loading between them. (a) A high-pass with the corner $\qty{100}{Hz}$ and a low-pass with the corner $\qty{10}{kHz}$, each on its own. (b) The chain: the decibels add, so the sketch rises at $20$ dB per decade up to $\qty{100}{Hz}$, is flat to $\qty{10}{kHz}$, and falls at $20$ dB per decade above. The true curve (solid) is $3$ dB down at each corner.
:::

The Bode plot earns its keep with filters in a chain. If the second stage takes almost no current from the first, the output of the first is the input of the second, and the frequency response of the chain is the product $H = H_1H_2$. On a Bode plot the decibels add and the phases add, so the plot of the chain is the sum of the plots of its stages, and so is its sketch.

@fig:sig-cascade joins a high-pass at $\qty{100}{Hz}$ and a low-pass at $\qty{10}{kHz}$. The sum keeps the band between the two corners and cuts on both sides: it is a band-pass of the first order, and the input stages of many audio amplifiers have this shape, to keep out a steady voltage below and radio signals above. At $\qty{1}{kHz}$, a decade from each corner, each stage has the gain $0.995$, so the chain has $0.990$, or $-0.09$ dB. Two low-pass stages of the same corner give a slope of $40$ dB per decade above it, and $-6.02$ dB at the corner, twice $-3.01$.

The condition "no loading" matters. Two RC stages joined directly, each of the same $R$ and $C$, do not give the product of two responses, because the second stage takes current from the capacitor of the first. A designer either makes the second stage of much higher impedance, ten times or more, or puts a buffer between them, an amplifier that takes no current at its input and gives any current at its output, which Chapter 5 builds from an op-amp.

## The square wave of the prediction

::: figure fig:sig-predict-answer {fig=e2-02-predict-answer width=1}
The square wave of @fig:sig-predict through the low-pass with its corner at $\qty{1}{kHz}$. (a) The spectrum of the changing part, in (open bars) and out (filled bars): each harmonic is cut more than the last, by $3.0$, $10.0$, $14.1$ and $17.0$ dB. (b) The wave in time: the input (thin grey line) and the output (solid), which rises and falls with the time constant $\qty{0.16}{ms}$ and swings from $\qty{0.041}{V}$ to $\qty{0.959}{V}$.
:::

::: example ex:sig-predict-square (A square wave through a low-pass at its own frequency)
*Problem.* A square wave of $\qty{1}{kHz}$ between $\qty{0}{V}$ and $\qty{1}{V}$ goes into an RC low-pass with the corner $f_\mathrm{c} = \qty{1}{kHz}$, with nothing joined to its output. Describe the output by its sines, and by its levels in time.

*Solution.* By its sines. The wave is its mean, $\qty{0.5}{V}$, plus a square wave between $\qty{-0.5}{V}$ and $\qty{0.5}{V}$. The mean is at zero frequency, where the gain is 1, so it passes. By @eq:sig-square-series with $A = \qty{0.5}{V}$, the changing part has sines at $\qty{1}{kHz}$, $\qty{3}{kHz}$, $\qty{5}{kHz}$ and $\qty{7}{kHz}$ of amplitudes $\qty{0.637}{V}$, $\qty{0.212}{V}$, $\qty{0.127}{V}$ and $\qty{0.091}{V}$. At $n$ times the corner @eq:sig-lowpass-gain gives the gain $1/\sqrt{1 + n^2}$: $0.707$, $0.316$, $0.196$ and $0.141$, that is $-3.0$, $-10.0$, $-14.1$ and $-17.0$ dB. The sines that come out have the amplitudes $\qty{0.450}{V}$, $\qty{0.067}{V}$, $\qty{0.025}{V}$ and $\qty{0.013}{V}$, with the phases $-45^\circ$, $-71.6^\circ$, $-78.7^\circ$ and $-81.9^\circ$. The third harmonic was a third of the fundamental, and it comes out as $0.067/0.450 = 0.149$ of it: the output is mostly a sine of $\qty{1}{kHz}$, with smaller harmonics to sharpen it.

By its levels in time. The time constant is $RC = 1/(2\pi f_\mathrm{c}) = \qty{0.159}{ms}$, and each half period of $\qty{0.5}{ms}$ is $\pi$ time constants. By @eq:cur-rc-square of E1, with $\beta = \mathrm{e}^{-\pi} = 0.0432$, the output rises to $\qty{1}{V}/(1 + \beta) = \qty{0.959}{V}$ and falls to $\qty{1}{V} \times \beta/(1 + \beta) = \qty{0.041}{V}$. In each half period it moves along an exponential: it is a square wave with rounded corners.

*Check.* The fundamental by itself would swing $\qty{0.450}{V}$ either side of $\qty{0.5}{V}$, from $\qty{0.050}{V}$ to $\qty{0.950}{V}$. The harmonics, cut but not gone, take the swing a little farther, to $\qty{0.041}{V}$ and $\qty{0.959}{V}$. The two pictures describe one wave. The corner of a filter is not a wall: a square wave at the corner keeps nearly its full swing, and it is the sharp jumps, which live in the high harmonics, that are lost.
:::

::: check chk:sig-bode
1. Express in decibels a voltage gain of $5$, of $0.2$ and of $3000$. What voltage ratio is $-12$ dB?
2. A microphone gives $\qty{5.0}{mV}$ rms. It feeds an amplifier of $+40$ dB, a filter of $-3.0$ dB and an amplifier of $+20$ dB. Find the output in volts rms.
3. On the straight-line sketch, what is the gain in decibels of an RC low-pass with $f_\mathrm{c} = \qty{1.0}{kHz}$ at $\qty{30}{kHz}$? What is the true gain there?
4. How many decades and how many octaves lie between $\qty{50}{Hz}$ and $\qty{12.8}{kHz}$?
:::
