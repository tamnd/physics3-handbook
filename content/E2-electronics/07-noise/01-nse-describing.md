---
title: Describing noise
---

A sine can be written down once and for all: its amplitude, its frequency and its phase tell you every later value. Noise cannot. The next value of the voltage in @fig:nse-opening is not fixed by the ones before it. What stays the same from one second to the next are its averages: how large it is, and how its power is spread over the frequencies. This section gives the words and the numbers for both.

## A noise trace

::: figure fig:nse-trace {fig=e2-07-trace width=1}
(a) $\qty{5}{ms}$ of the output of @fig:nse-opening, sampled 48 000 times each second: a noise of $\qty{18}{mV}$ rms about a mean of zero. The dashed lines mark $\pm\sigma$ and $\pm 3\sigma$. (b) The histogram of a record of $\qty{2}{s}$, 96 000 samples, with the bell curve of the same rms. Of the samples, 68 % lie within $\pm\sigma$ and 99.7 % within $\pm 3\sigma$.
:::

@fig:nse-trace (a) shows a few milliseconds of the noise. The voltage swings up and down with no pattern, and its mean is zero. The coupling capacitor of the sound card removes any steady part (@sec:sig-sound-card). So the useful measure of its size is the rms value, the square root of the mean of $v^2$:
$$ v_\mathrm{rms} = \sqrt{\overline{v^2}} = \sigma . $$ {#eq:nse-rms}
For a voltage whose mean is zero, the rms value is the standard deviation $\sigma$ of the samples. The mean square $\overline{v^2}$ is the power that the voltage would give to a resistor of $\qty{1}{Ω}$.

The histogram in @fig:nse-trace (b) has the shape of a bell. The noise of a resistor is the sum of a vast number of small pushes by single electrons, each one independent of the others. A sum of many small independent parts always gives that shape, the normal distribution, the bell curve of repeated measurements in F2. So 68 % of the samples lie within $\pm\sigma$, 95 % within $\pm 2\sigma$, and 99.7 % within $\pm 3\sigma$.

How tall does such a noise look on the screen of an oscilloscope? The trace looks about $6\sigma$ tall from top to bottom, since larger swings are rare. A noise of $\qty{18}{mV}$ rms looks like a band about $\qty{110}{mV}$ high. The rule works in reverse too: a noisy trace about $\qty{60}{mV}$ high has an rms value near $\qty{10}{mV}$. It is a rough rule, since a longer look finds rarer and larger peaks.

## Adding noises

A circuit holds many sources of noise: each resistor, each transistor, the hum from the wiring. What is their sum? Take two noise voltages $v_1$ and $v_2$ in series. Their sum has the mean square
$$ \overline{(v_1 + v_2)^2} = \overline{v_1^2} + \overline{v_2^2} + 2\,\overline{v_1 v_2} . $$
Everything turns on the last term.

::: derivation der:nse-quadrature (Independent noises add in quadrature) {lean="none: physics3-lean does not state the variance of a sum of independent noises yet; it is asked for"}
Let $v_1$ and $v_2$ come from separate sources, so that neither depends on the other, and let each have a mean of zero. At any moment the product $v_1 v_2$ is positive as often as it is negative, with the same sizes. So its mean $\overline{v_1 v_2}$ is zero, and the mean squares add:
$$ \overline{v^2} = \overline{v_1^2} + \overline{v_2^2} , \qquad v_\mathrm{rms} = \sqrt{v_{1,\mathrm{rms}}^2 + v_{2,\mathrm{rms}}^2} . $$ {#eq:nse-quadrature}
For more sources, the mean squares of all of them add. The rms values add like the sides of a right triangle, *in quadrature*.
:::

Noises of $\qty{3}{\mu V}$ and $\qty{4}{\mu V}$ rms give $\qty{5}{\mu V}$, not $\qty{7}{\mu V}$. Noises of $\qty{10}{\mu V}$ and $\qty{3}{\mu V}$ give $\qty{10.4}{\mu V}$: the smaller one adds only 4 %. So the largest source sets the noise of a circuit, and the smaller ones hardly matter. Halving a source that is a third of the largest gains almost nothing. Work on the largest one first. The moving figure on @fig:nse-quadrature lets you try it.

::: figure fig:nse-quadrature {fig=e2-07-quadrature width=1 interactive=nse-quadrature}
(a) Two independent noises, of $\qty{3}{\mu V}$ and $\qty{4}{\mu V}$ rms, and their sum, of $\qty{5}{\mu V}$ rms. (b) The rms values as the sides of a right triangle: the sum is the long side. In the moving figure you set the two rms values and the share of the second noise that is a copy of the first.
:::

The rule fails for sources that are not independent. Hum picked up by two wires from the same mains cable moves both wires together. Then $\overline{v_1 v_2}$ is not zero, and two equal hums add to twice the rms value, not $\sqrt{2}$ times. A noise and an exact copy of it add like ordinary voltages. Two noises from separate resistors add in quadrature.

## Spectral density

A noise holds sines of all frequencies at once, with phases that wander at random. A filter that passes a band of frequencies passes part of the noise. A wider band passes more. So the size of a noise depends on the band in which you measure it, and an rms value means little without its band.

The way out is to give the mean square for each hertz of the band. Take a narrow band $\Delta f$ about the frequency $f$. If the noise in it has the mean square $\overline{v^2}$, then
$$ S_V = \frac{\overline{v^2}}{\Delta f} . $$ {#eq:nse-density}

::: definition def:nse-density (Noise spectral density)
The **noise spectral density** $S_V(f)$ of a voltage is its mean square for each hertz of a narrow band about the frequency $f$, in $\mathrm{V^2/Hz}$. Its square root $\sqrt{S_V}$, in $\mathrm{V}/\sqrt{\mathrm{Hz}}$, is the rms value in a band of $\qty{1}{Hz}$. For a current it is $S_I$, in $\mathrm{A^2/Hz}$.
:::

Data sheets and this book quote the root $\sqrt{S_V}$, and its odd unit comes from the square root. The mean squares of separate bands add, by @eq:nse-quadrature, since the sines in them are independent. So the mean square grows in proportion to the band, and the rms value grows as its square root. A data sheet that gives $\qty{8}{nV/\sqrt{Hz}}$ means $\qty{8}{nV}$ rms in a band of $\qty{1}{Hz}$, and $\qty{800}{nV}$ in $\qty{10}{kHz}$.

::: definition def:nse-white (White noise)
A **white noise** has the same spectral density at all frequencies of interest. In a band $\Delta f$ its rms value is $\sqrt{S_V\,\Delta f}$.
:::

The name comes from light, where all colours together make white. The noise of a resistor is white from the lowest frequencies up to far beyond any circuit of this book. Take a density of $\qty{12.7}{nV/\sqrt{Hz}}$. In a band of $\qty{1}{Hz}$ the rms value is $\qty{12.7}{nV}$. In the band of hearing, $\qty{20}{kHz}$ wide, it is $\qty{1.80}{\mu V}$. A band ten thousand times wider raises the noise a hundred times.

## Noise bandwidth

A real filter has no sharp edges. The RC low-pass of @sec:sig-frequency-response passes half the power at its corner and still a little far above it. Which band goes into $\sqrt{S_V\,\Delta f}$, then? The answer is the width of an ideal band with the same top that passes the same mean square.

::: figure fig:nse-bandwidth {fig=e2-07-bandwidth width=1}
The power gain $|H|^2$ of an RC low-pass with $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$, on a linear scale of frequency. Its corner is at $f_\mathrm{c} = \qty{1.59}{kHz}$. An ideal band of the same height that ends at $(\pi/2)f_\mathrm{c} = \qty{2.50}{kHz}$ (dashed) holds the same area under it, and so passes the same white noise.
:::

::: definition def:nse-bandwidth (Noise bandwidth)
The **noise bandwidth** $B_\mathrm{n}$ of a filter is the width of an ideal band, with the same gain as the top of the filter, that passes the same mean square of white noise:
$$ B_\mathrm{n} = \frac{1}{|H_\mathrm{max}|^2}\int_0^\infty |H(f)|^2\,\mathrm{d}f . $$ {#eq:nse-bandwidth}
:::

For the RC low-pass, $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)$ and the top is 1. The integral is $f_\mathrm{c}\arctan(f/f_\mathrm{c})$ taken to infinity, which is $f_\mathrm{c}\,\pi/2$. So
$$ B_\mathrm{n} = \frac{\pi}{2}\,f_\mathrm{c} = \frac{1}{4RC} . $$ {#eq:nse-rc-bandwidth}
@fig:nse-bandwidth shows it for $\qty{10}{kΩ}$ and $\qty{10}{nF}$: the corner is $\qty{1.59}{kHz}$, and the noise bandwidth is $\qty{2.50}{kHz}$. The tail above the corner passes as much noise as the missing part of the band below it. A filter with steeper sides has a noise bandwidth closer to its corner.

## Signal and noise

A measurement is good when its signal stands well above its noise. The ratio of their powers says by how much.

::: definition def:nse-snr (Signal-to-noise ratio)
The **signal-to-noise ratio** is the mean square of a signal divided by the mean square of the noise in the same band, $\mathrm{SNR} = v_\mathrm{s,rms}^2/v_\mathrm{n,rms}^2$. In decibels it is $10\log_{10}\mathrm{SNR}$.
:::

A ratio of 1, or $\qty{0}{dB}$, is roughly where a signal can still be found. So the smallest signal you can measure is about the noise in your band. The band is the lever, since the noise falls as $\sqrt{\Delta f}$ and a sine keeps its full size in any band that holds its frequency.

::: example ex:nse-snr (A small sine in the noise of a resistor)
*Problem.* A sensor with a resistance of $\qty{10}{kΩ}$ gives a sine of $\qty{1.0}{\mu V}$ in amplitude at $\qty{1}{kHz}$. Its resistance has a white noise of $\qty{12.7}{nV/\sqrt{Hz}}$. Find the signal-to-noise ratio in a band of $\qty{20}{kHz}$ and in a band of $\qty{10}{Hz}$ about $\qty{1}{kHz}$.

*Solution.* The sine has the rms value $\qty{1.0}{\mu V}/\sqrt{2} = \qty{0.707}{\mu V}$. In $\qty{20}{kHz}$ the noise is $\qty{12.7}{nV/\sqrt{Hz}} \times \sqrt{\qty{20000}{Hz}} = \qty{1.80}{\mu V}$, so
$$ \mathrm{SNR} = \left(\frac{0.707}{1.80}\right)^2 = 0.154 , $$
or $-8.1$ dB. The sine is lost in the noise. In $\qty{10}{Hz}$ the noise is $\qty{40.2}{nV}$, and the ratio is $(0.707/0.0402)^2 = 309$, or $+24.9$ dB.

*Check.* The band shrank 2000 times, so the ratio of the powers grew 2000 times: $0.154 \times 2000 = 309$. A narrow band costs time, though. A filter of $\qty{10}{Hz}$ needs about a tenth of a second to settle, and its output must be averaged for some seconds.
:::

## The spectrum on a computer

A sound card can record noise for a few seconds, and a program turns the record into a spectral density. It cuts the record into segments, finds the spectrum of each with the fast Fourier transform of math3:C6, and squares the sizes. A segment of $\qty{0.1}{s}$ holds 4800 samples and gives bins $\qty{10}{Hz}$ wide.

::: figure fig:nse-welch {fig=e2-07-welch width=1 interactive=nse-averaging}
The spectral density of a white noise of $\qty{12.7}{nV/\sqrt{Hz}}$, found from a simulated record in segments of $\qty{0.1}{s}$, with bins of $\qty{10}{Hz}$. (a) One segment: the values scatter by about their own size. (b) The mean of 20 segments, a record of $\qty{2}{s}$: the scatter falls to about 22 %. (c) The mean of 400 segments: about 5 %. The dashed line is the true density. In the moving figure you set the number of segments and their length.
:::

How good is the spectrum of one segment? @fig:nse-welch (a) shows that it is poor: each bin of a noise scatters by about its own size, however long the segment. A longer segment gives narrower bins, not steadier ones. What helps is to average the spectra of many segments. The scatter of the mean of $M$ segments falls as $1/\sqrt{M}$: 22 % for 20 segments and 5 % for 400. This is Welch's method, and every program that shows a noise spectrum uses it. The lab of this chapter finds Boltzmann's constant from such a mean.

::: check chk:nse-describing
1. A noise looks about $\qty{30}{mV}$ high on an oscilloscope. Estimate its rms value.
2. Three independent noises of $\qty{2}{\mu V}$, $\qty{3}{\mu V}$ and $\qty{6}{\mu V}$ rms add. Find the sum. What is it if the $\qty{6}{\mu V}$ source is removed?
3. A white noise of $\qty{20}{nV/\sqrt{Hz}}$ passes an RC low-pass with its corner at $\qty{1}{kHz}$. Find the rms noise at the output.
:::
