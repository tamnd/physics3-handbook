---
title: The noise of an amplifier
---

A resistor at the input of an amplifier makes the noise of @sec:nse-johnson. The amplifier adds noise of its own, from the transistors of its input stage. A data sheet describes that noise with two numbers. This section shows how to use them. They tell you which source an amplifier suits, and how much it spoils the signal-to-noise ratio of that source. The last number has a name of its own, the noise figure.

## Two sources at the input

::: figure fig:nse-amp-model {fig=e2-07-amp-model width=1}
(a) The noise model of an amplifier: a noiseless amplifier with a noise voltage $e_\mathrm{n}$ in series with its input and a noise current $i_\mathrm{n}$ from its input to ground. A source of resistance $R_\mathrm{s}$ drives it, with its own Johnson noise. (b) A non-inverting stage with $R_\mathrm{f} = \qty{100}{kΩ}$ and $R_\mathrm{g} = \qty{1}{kΩ}$. For the noise, the two resistors act as one resistor of $\qty{990}{Ω}$ in series with the input.
:::

A real amplifier is drawn as an ideal one with two sources of noise at its input, as in @fig:nse-amp-model (a). The voltage source $e_\mathrm{n}$ sits in series with the input. The current source $i_\mathrm{n}$ flows from the input to ground, through whatever resistance the source has. Both are white over most of the band. The data sheet gives their roots, in $\mathrm{nV/Hz^{1/2}}$ for the voltage and in $\mathrm{pA/Hz^{1/2}}$ or $\mathrm{fA/Hz^{1/2}}$ for the current.

With a source of resistance $R_\mathrm{s}$ at the input, three independent noises add in quadrature:
$$ S_V = e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 + 4k_\mathrm{B}TR_\mathrm{s} . $$ {#eq:nse-amp-total}
The first term does not depend on the source. The second grows as $R_\mathrm{s}^2$, and the Johnson noise of the source as $R_\mathrm{s}$. This is the sum of @exr:nse-budget, now with the numbers of real chips.

The OPA2134 of @sec:opa-real has $e_\mathrm{n} = \qty{8}{nV/Hz^{1/2}}$ and $i_\mathrm{n} = \qty{3}{fA/Hz^{1/2}}$ at $\qty{1}{kHz}$ [@ti2024opa2134]. Its inputs are field-effect transistors, which take almost no current, so its current noise is tiny. The NE5534A is an older op-amp for audio, with bipolar transistors at its inputs. It has $e_\mathrm{n} = \qty{3.5}{nV/Hz^{1/2}}$ and $i_\mathrm{n} = \qty{0.4}{pA/Hz^{1/2}}$ [@ti2014ne5534]. Where does that current noise come from? Each input takes a base current of about $\qty{500}{nA}$, a stream of charges across a junction. Its shot noise is $\sqrt{2e \times \qty{500}{nA}} = \qty{0.40}{pA/Hz^{1/2}}$, the number of the data sheet.

::: figure fig:nse-amp-density {fig=e2-07-amp-density width=0.8}
The voltage noise $e_\mathrm{n}$ of the OPA2134 against frequency, on logarithmic scales. The dots are read by eye from the curve of the data sheet [@ti2024opa2134]. The line is @eq:nse-flicker with a white floor of $\qty{8}{nV/Hz^{1/2}}$ and a corner of $\qty{90}{Hz}$. The shaded strip, from $\qty{400}{Hz}$ to $\qty{1.6}{kHz}$, is the band of the labs of this chapter.
:::

The transistors of an op-amp have $1/f$ noise too. @fig:nse-amp-density shows the voltage noise of the OPA2134 against frequency. It is flat at about $\qty{8}{nV/Hz^{1/2}}$ above $\qty{1}{kHz}$, and rises below about $\qty{100}{Hz}$. A corner of $\qty{90}{Hz}$ in @eq:nse-flicker fits the curve of the data sheet. The labs of this chapter measure from $\qty{400}{Hz}$ up, well above that corner.

## The best source resistance

::: figure fig:nse-amp-rs {fig=e2-07-amp-rs width=1}
The noise at the input against the source resistance, on logarithmic scales, at $\qty{20}{°C}$ and $\qty{1}{kHz}$. (a) The OPA2134. (b) The NE5534A. Each panel shows the voltage noise $e_\mathrm{n}$ (flat), the current noise $i_\mathrm{n}R_\mathrm{s}$ (slope 1), the Johnson noise of the source (slope one half, dashed) and their sum (thick). Where the sum lies on the dashed line, the amplifier adds little to its source.
:::

@fig:nse-amp-rs plots the three terms of @eq:nse-amp-total against $R_\mathrm{s}$. At small $R_\mathrm{s}$ the voltage noise wins, and at large $R_\mathrm{s}$ the current noise wins. In between, the Johnson noise of the source can be the largest of the three. For the OPA2134 that holds from $\qty{4}{kΩ}$ to $\qty{1.8}{GΩ}$. For the NE5534A it holds only from $\qty{760}{Ω}$ to $\qty{100}{kΩ}$.

Which chip is the quieter one? It depends on the source. Below $\qty{18}{kΩ}$ the NE5534A gives less noise in all, and above it the OPA2134 does. A dynamic microphone of $\qty{200}{Ω}$ wants the bipolar chip. A source of megohms, such as a piezo pick-up, wants the field-effect chip.

The ratio $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$ is the source resistance at which the two noises of the amplifier are equal. It is $\qty{2.7}{MΩ}$ for the OPA2134 and $\qty{8.75}{kΩ}$ for the NE5534A. The noise figure shows that it is the best source for each chip.

## Noise figure

How much worse does the amplifier make the signal-to-noise ratio of its source? The source brings its own Johnson noise, and an ideal amplifier would add nothing to it. The noise figure compares the noise that comes out with the noise that went in.

::: definition def:nse-noise-figure (Noise figure)
The *noise factor* $F$ of an amplifier driven by a source $R_\mathrm{s}$ is the ratio of the total noise at its input to the Johnson noise of the source by itself, both as mean squares, with the source at the standard temperature $T_0 = \qty{290}{K}$:
$$ F = 1 + \frac{e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2}{4k_\mathrm{B}T_0R_\mathrm{s}} . $$ {#eq:nse-noise-figure}
The **noise figure** is the noise factor in decibels, $\mathrm{NF} = 10\log_{10}F$.
:::

The signal and the noise of the source pass the amplifier together. So $F$ is also the ratio of the signal-to-noise ratio of the source to that at the output, in mean squares. An ideal amplifier has $F = 1$, or 0 dB. A noise figure of 3 dB means that the amplifier adds as much noise as the source has. The temperature of $\qty{290}{K}$ is a convention of radio engineers, so that the figures of different makers compare.

For a given chip, $F$ depends on the source through $e_\mathrm{n}^2/R_\mathrm{s} + i_\mathrm{n}^2R_\mathrm{s}$. The first part falls as $R_\mathrm{s}$ grows, and the second rises. Their sum is least where the two are equal, at $R_\mathrm{s} = e_\mathrm{n}/i_\mathrm{n}$. There
$$ F_\mathrm{min} = 1 + \frac{e_\mathrm{n}i_\mathrm{n}}{2k_\mathrm{B}T_0} \quad \text{at} \quad R_\mathrm{opt} = \frac{e_\mathrm{n}}{i_\mathrm{n}} . $$ {#eq:nse-ropt}
For the OPA2134, $F_\mathrm{min} = 1.003$, or 0.013 dB, at $\qty{2.7}{MΩ}$. For the NE5534A, $F_\mathrm{min} = 1.175$, or 0.70 dB, at $\qty{8.75}{kΩ}$. The product $e_\mathrm{n}i_\mathrm{n}$ says how quiet a chip can be at its best. The ratio $e_\mathrm{n}/i_\mathrm{n}$ says which source it suits.

::: figure fig:nse-amp-nf {fig=e2-07-amp-nf width=1}
The noise figure of the OPA2134 and of the NE5534A against the source resistance, at $\qty{1}{kHz}$, from @eq:nse-noise-figure. Each curve has its least value at $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$: 0.70 dB at $\qty{8.75}{kΩ}$ for the NE5534A, and 0.013 dB at $\qty{2.7}{MΩ}$ for the OPA2134. The dot marks the OPA2134 with $\qty{10}{kΩ}$, at 1.46 dB, the case of @ex:nse-noise-figure.
:::

::: example ex:nse-noise-figure (The noise figure of the OPA2134 with a source of 10 kΩ)
*Problem.* An OPA2134 amplifies the signal of a source of $\qty{10}{kΩ}$. Find its noise figure at $\qty{1}{kHz}$, and compare it with that of the NE5534A.

*Solution.* The Johnson noise of the source at $T_0$ is
$$ 4k_\mathrm{B}T_0R_\mathrm{s} = 4 \times \qty{1.381e-23}{J/K} \times \qty{290}{K} \times \qty{10}{kΩ} = \qty{1.602e-16}{V^2/Hz} , $$
whose root is $\qty{12.66}{nV/Hz^{1/2}}$. The current noise gives $i_\mathrm{n}R_\mathrm{s} = \qty{3}{fA/Hz^{1/2}} \times \qty{10}{kΩ} = \qty{0.03}{nV/Hz^{1/2}}$, which is far too small to count. So @eq:nse-noise-figure gives
$$ F = 1 + \frac{8^2}{12.66^2} = 1 + \frac{64}{160.2} = 1.40 , $$
and $\mathrm{NF} = 10\log_{10}1.40 = 1.46$ dB. For the NE5534A, $e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 = 12.25 + 16.0 = 28.3$ in units of $\mathrm{nV^2/Hz}$. So $F = 1.18$ and $\mathrm{NF} = 0.71$ dB. With a source of $\qty{10}{kΩ}$ the bipolar chip is the quieter one, as @fig:nse-amp-nf shows.

*Check.* The data sheet of the NE5534A gives an average noise figure of 0.9 dB with a source of $\qty{5}{kΩ}$, over the band from $\qty{10}{Hz}$ to $\qty{20}{kHz}$ [@ti2014ne5534]. @eq:nse-noise-figure gives 0.80 dB at $\qty{1}{kHz}$ for $\qty{5}{kΩ}$. The average over the band is a little higher, since the noise of the chip rises at low frequencies.
:::

## The resistors around the amplifier

The source is not the only resistance at the input. In the non-inverting stage of @fig:nse-amp-model (b), the divider of $R_\mathrm{f}$ and $R_\mathrm{g}$ makes noise too. Refer the noise of each resistor to the input, dividing by the gain. The two together then give the Johnson noise of $R_\mathrm{g}$ and $R_\mathrm{f}$ in parallel, as if one resistor of $R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ sat in series with the input (@exr:nse-feedback-noise).

With $R_\mathrm{f} = \qty{100}{kΩ}$ and $R_\mathrm{g} = \qty{1}{kΩ}$, the parallel value is $\qty{990}{Ω}$. It adds $\qty{4.0}{nV/Hz^{1/2}}$, and the stage acts as an amplifier with $\qty{8.9}{nV/Hz^{1/2}}$ at its input. With $\qty{1}{MΩ}$ and $\qty{10}{kΩ}$ the gain is the same, 101. But the resistors then add $\qty{12.7}{nV/Hz^{1/2}}$, and the stage gives $\qty{15.0}{nV/Hz^{1/2}}$. The rule is to keep the parallel value well below $e_\mathrm{n}^2/(4k_\mathrm{B}T)$, which is about $\qty{4}{kΩ}$ for the OPA2134.

## Stages in a chain

A gain of 1000 is often built from two stages. Which of them sets the noise? Refer the noise of the second stage to the input, and it is divided by the gain of the first. With a first stage of gain 101, a second OPA2134 adds $\qty{8}{nV/Hz^{1/2}}/101 = \qty{0.08}{nV/Hz^{1/2}}$ at the input. That changes the $\qty{8.9}{nV/Hz^{1/2}}$ of the first stage by less than a part in ten thousand.

Harald Friis put this in terms of the noise factor in 1944 [@friis1944]. For two stages, $F = F_1 + (F_2 - 1)/G_1$, where $G_1$ is the gain in power of the first stage. So the first stage should have the gain, and it should be the quiet one. The amplifier of the next section follows that rule.

::: check chk:nse-amplifiers
1. An OPA2134 has a source of $\qty{100}{kΩ}$ at $\qty{20}{°C}$. Find the total noise density at its input, and the share of the amplifier in the mean square.
2. Which source resistance suits the NE5534A best, and what noise figure does it give there?
3. An amplifier has a noise figure of 3 dB with its source. How does the signal-to-noise ratio at its output compare with that of the source, in mean squares?
:::
