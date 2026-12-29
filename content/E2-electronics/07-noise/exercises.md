---
title: Exercises
---

The exercises follow the sections of the chapter. Take room temperature as $\qty{20}{°C}$, so that $4k_\mathrm{B}T = \qty{1.62e-20}{J}$, and use $e = \qty{1.602e-19}{C}$.

## Describing noise

::: exercise exr:nse-budget {level=1 kind=computation}
The input of an amplifier has three independent sources of white noise. The source resistance of $\qty{10}{kΩ}$ gives its Johnson noise. The op-amp adds a voltage noise of $\qty{8.0}{nV/Hz^{1/2}}$, and a current noise of $\qty{1.0}{pA/Hz^{1/2}}$ that flows through the $\qty{10}{kΩ}$. (a) Find the three densities in $\mathrm{nV/Hz^{1/2}}$ and their sum. (b) Find the rms noise in a band of $\qty{20}{kHz}$. (c) You can halve one of the three. Which one helps most, and what is the sum then?
:::

::: exercise exr:nse-two-rc {level=2 kind=derivation}
Two RC low-passes with the same corner $f_\mathrm{c}$ follow each other, with a buffer between them, so that $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)^2$. (a) Show that the noise bandwidth is $(\pi/4)f_\mathrm{c}$. Use $\int_0^\infty \mathrm{d}x/(1 + x^2)^2 = \pi/4$. (b) Find the frequency $f_3$ where the power gain of the pair is one half. (c) Find $B_\mathrm{n}/f_3$, and compare it with the ratio for one RC stage. What does that say about filters with steeper sides?
:::

::: exercise exr:nse-welch-time {level=2 kind=computation}
The spectrum of a white noise is found by Welch's method. Each bin of one segment scatters by its own size, and a mean of $M$ segments scatters by $1/\sqrt{M}$. (a) How many segments give a scatter of 2 %? How long is the record with segments of $\qty{0.1}{s}$? (b) The same with bins of $\qty{1}{Hz}$. (c) Show that the scatter is $1/\sqrt{T\,\delta f}$, for a record of length $T$ and bins of width $\delta f$. What does a narrow bin cost?
:::

::: exercise exr:nse-snr-band {level=1 kind=computation}
A sine of $\qty{10}{\mu V}$ in amplitude sits in a white noise of $\qty{50}{nV/Hz^{1/2}}$. (a) Find the signal-to-noise ratio in a band of $\qty{20}{kHz}$, as a ratio and in decibels. (b) What band about the frequency of the sine gives a ratio of 100, or 20 dB?
:::

## Johnson noise

::: exercise exr:nse-ice {level=1 kind=computation}
A resistor of $\qty{100}{kΩ}$ sits first at $\qty{20}{°C}$ and then in melting ice. (a) Find its noise density at each temperature, and the rms noise in a band of $\qty{20}{kHz}$. (b) By what fraction does the mean square fall? (c) A spectrum from 20 segments scatters by 22 % in each bin, and 1000 bins are averaged. How large is the scatter of that mean? Can the fall of (b) be seen?
:::

::: exercise exr:nse-divider {level=2 kind=derivation}
A divider of $R_1 = \qty{10}{kΩ}$ on top and $R_2 = \qty{1.0}{kΩ}$ below has no source at its input, which is grounded. (a) Model each resistor by its noise source in series. Find the share of each source at the output, and add them in quadrature. (b) Show in general that the sum is $4k_\mathrm{B}T\,R_1R_2/(R_1 + R_2)$, the Johnson noise of the two in parallel. (c) Find the density at the output in numbers. Which resistor gives most of it, and why?
:::

::: exercise exr:nse-receiver {level=2 kind=context}
The most noise power a resistor can give is $k_\mathrm{B}T\,\Delta f$. Take $T = \qty{290}{K}$. (a) Find it, in watts and in dBm, for a band of $\qty{10}{kHz}$, as for a radio station on medium waves, and for $\qty{20}{MHz}$, as for a channel of WiFi. (b) An antenna of $\qty{50}{Ω}$ is left open. Find its rms noise voltage in $\qty{10}{kHz}$. (c) A load of $\qty{50}{Ω}$ is joined to it. Find the voltage on the load and the power in it, and compare with (a).
:::

::: exercise exr:nse-ktc-adc {level=2 kind=computation}
A converter that takes one sample for each number charges a capacitor of $\qty{4}{pF}$ to its input, and then opens the switch. (a) Find the rms noise $\sqrt{k_\mathrm{B}T/C}$ at room temperature. (b) A converter of 16 bits over a range of $\qty{2}{V}$ has steps of $2/2^{16}$ volts. Compare. (c) Which capacitor keeps the noise at a quarter of that step? (d) Which capacitor keeps it at one step of a converter of 24 bits? Why can a chip not hold it?
:::

## Shot noise

::: exercise exr:nse-average-band {level=3 kind=derivation}
@der:nse-shot uses the noise bandwidth of an average over a time $\tau$. (a) A sine $\cos 2\pi ft$ is averaged from $t$ to $t + \tau$. Show that the size of the result is $\lvert\sin(\pi f\tau)/(\pi f\tau)\rvert$. (b) Use @eq:nse-bandwidth and $\int_0^\infty (\sin x/x)^2\,\mathrm{d}x = \pi/2$ to show that $B_\mathrm{n} = 1/(2\tau)$. (c) At which frequencies does the average pass nothing at all? Why does that make sense?
:::

::: exercise exr:nse-photons {level=2 kind=computation}
A red LED shines $\qty{1.0}{nW}$ of light at $\qty{650}{nm}$ on a photodiode, which gives $\qty{0.40}{A}$ for each watt. (a) Find the number of photons and of electrons each second. (b) How many electrons cross in $\qty{1}{ms}$, and by how much does that count scatter, absolutely and as a share? (c) An average over $\qty{1}{ms}$ has a noise bandwidth of $\qty{500}{Hz}$. Find the shot noise of the current in that band from @eq:nse-shot, as a share of the current, and compare with (b).
:::

::: exercise exr:nse-shot-tia {level=1 kind=computation}
A transimpedance amplifier with $R = \qty{1.0}{MΩ}$ gives $\qty{2.0}{V}$ for the current of a lit photodiode. (a) Is its noise set by the shot noise or by the resistor? Find the ratio of their mean squares. (b) The same light falls with $R = \qty{10}{MΩ}$. Below which current does the resistor take over?
:::

## $1/f$ noise and interference

::: exercise exr:nse-flicker-band {level=2 kind=computation}
An op-amp has a white noise of $\qty{5.0}{nV/Hz^{1/2}}$ and a $1/f$ corner at $\qty{200}{Hz}$. (a) Find the white part and the $1/f$ part of its noise from $\qty{0.1}{Hz}$ to $\qty{10}{Hz}$, and their sum. (b) About how tall does that noise look on a slow recorder? (c) A record of $\qty{1000}{s}$ reaches down to $\qty{0.001}{Hz}$. Find the noise up to $\qty{10}{Hz}$ again. How much has the longer record cost?
:::

::: exercise exr:nse-hum-loop {level=2 kind=context}
A pair of signal wires runs apart, round a loop of $\qty{20}{cm}$ by $\qty{5}{cm}$, near a mains cable. Its field at $\qty{50}{Hz}$ has a peak of $\qty{0.5}{\mu T}$ across the loop. (a) Find the peak and the rms emf picked up. Compare it with the Johnson noise of $\qty{10}{kΩ}$ in $\qty{20}{kHz}$. (b) Twisted, the pair leaves a loop of $\qty{1}{cm^2}$ in all. Find the emf now. (c) An input of $\qty{1}{MΩ}$ has $\qty{0.1}{pF}$ of capacitance to a wire at $\qty{230}{V}$. Find the hum voltage. Does twisting help against it?
:::

## The noise of an amplifier

::: exercise exr:nse-feedback-noise {level=2 kind=derivation}
A non-inverting stage has the gain $G = 1 + R_\mathrm{f}/R_\mathrm{g}$, as in @fig:nse-amp-model (b). Ground its input, and treat the op-amp as ideal. (a) Put the Johnson noise $e_\mathrm{f}$ of $R_\mathrm{f}$ in series with it. Show that it reaches the output with a gain of 1. (b) Do the same for the noise $e_\mathrm{g}$ of $R_\mathrm{g}$, which reaches the output with the gain $R_\mathrm{f}/R_\mathrm{g}$. (c) Divide both by $G$ and add them in quadrature. Show that the sum is the Johnson noise of $R_\mathrm{f}$ and $R_\mathrm{g}$ in parallel. (d) Show that the current noise of the inverting input also meets that parallel value. Find the three densities at the input for $R_\mathrm{f} = \qty{100}{kΩ}$, $R_\mathrm{g} = \qty{1}{kΩ}$ and the OPA2134.
:::

::: exercise exr:nse-ropt-chip {level=1 kind=computation}
A bipolar op-amp made for quiet sources has $e_\mathrm{n} = \qty{1.0}{nV/Hz^{1/2}}$ and $i_\mathrm{n} = \qty{1.5}{pA/Hz^{1/2}}$. (a) Find its best source resistance and its least noise figure. (b) Find its noise figure with sources of $\qty{200}{Ω}$ and $\qty{5}{kΩ}$. (c) Compare it with the NE5534A at $\qty{200}{Ω}$, whose noise figure is 6.8 dB there.
:::

::: exercise exr:nse-microphone {level=2 kind=context}
A dynamic microphone has a resistance of $\qty{200}{Ω}$. (a) Find the total noise density at the input of an OPA2134 and of an NE5534A at $\qty{20}{°C}$, and the rms noise of each in $\qty{20}{kHz}$. (b) Find the two noise figures. (c) A transformer with $n$ turns on its output for each turn on its input raises the voltage of the source by $n$, and its resistance by $n^2$. Which $n$ brings the microphone to the best source of the NE5534A? What noise figure does an ideal transformer give then?
:::

::: exercise exr:nse-friis {level=2 kind=computation}
A small amplifier at an antenna has a noise figure of 1.0 dB and a power gain of 20 dB. It drives a receiver with a noise figure of 8.0 dB. (a) Find the noise figure of the pair, using the rule of Friis. (b) Swap the two, and give the receiver a gain of 20 dB as well. Find the noise figure now. (c) Go back to the first order, with only 10 dB of gain in the first stage. What is the noise figure? What do the three numbers say about the first stage?
:::

## The two labs

::: exercise exr:nse-record-length {level=1 kind=computation}
In @lab:nse-johnson-kb each record has 60 segments of $\qty{1}{s}$, cut without a window, and the band holds 1032 bins of $\qty{1}{Hz}$. (a) How long must a record be for a band mean that scatters by 0.20 %? (b) Narrow the band to $\qty{400}{Hz}$ to $\qty{800}{Hz}$. Leaving out the bins near the hum, 344 remain. Find the scatter of a record of $\qty{60}{s}$, and the length that brings it back to 0.40 %. (c) Why does the lab not use the whole band from $\qty{20}{Hz}$ to $\qty{20}{kHz}$?
:::

::: exercise exr:nse-capacitance {level=2 kind=computation}
A resistor $R$ at the input with a capacitance $C$ to ground makes a low-pass with $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)$. (a) Show that the mean of $|H|^2$ from $f_1$ to $f_2$ is $f_\mathrm{c}[\arctan(f_2/f_\mathrm{c}) - \arctan(f_1/f_\mathrm{c})]/(f_2 - f_1)$. Find it for $\qty{1}{MΩ}$ and $\qty{15}{pF}$ over the band of the lab, $\qty{400}{Hz}$ to $\qty{1.6}{kHz}$. (b) Find it for $\qty{10}{MΩ}$. (c) The capacitance is known only to $\pm\qty{3}{pF}$. By how much does that move the value of $k_\mathrm{B}$ from each resistor?
:::

::: exercise exr:nse-hidden-errors {level=2 kind=context}
The simulation behind the sample record of @lab:nse-johnson-kb holds three errors that the reader would not know. The meter reads the calibration sine 0.6 % high. The water is $\qty{0.3}{K}$ warmer than the thermometer reads. The capacitance is $\qty{17}{pF}$, which raises the slope by 0.3 % when it is put in place of 15. (a) Correct the result of $\qty{1.391e-23}{J/K}$ for each of the three in turn. (b) Compare the corrected value with the exact one. Is what remains consistent with the scatter of the slope, 0.3 %?
:::

::: exercise exr:nse-shot-load {level=2 kind=derivation}
In @lab:nse-shot-e the photocurrent $I$ flows through the load $R_\mathrm{L}$, at a DC voltage $V = IR_\mathrm{L}$ of up to $\qty{0.50}{V}$. Take $T = \qty{294}{K}$, a floor of $\qty{88}{nV^2/Hz}$ and $\qty{40}{pF}$ at the input. (a) Show that the ratio of the shot noise to the Johnson noise of $R_\mathrm{L}$, in mean squares, is $eV/(2k_\mathrm{B}T)$, whatever $R_\mathrm{L}$ is. (b) For $R_\mathrm{L} = \qty{1}{kΩ}$, $\qty{10}{kΩ}$ and $\qty{1}{MΩ}$ at $\qty{0.50}{V}$, find the current, the shot noise as a multiple of the floor, and the corner of the low-pass. (c) Why is $\qty{10}{kΩ}$ a good choice?
:::

::: exercise exr:nse-ek-ratio {level=2 kind=computation}
The ratio $e/k_\mathrm{B}$ of @lab:nse-shot-e needs no calibration. (a) Show that the slope of $\bar{S}$ against $V$, divided by the Johnson noise $S_\mathrm{J}$ of $R_\mathrm{L}$, is $e/(2k_\mathrm{B}T)$. Why do the factor $K$ of the card and the value of $R_\mathrm{L}$ drop out? (b) The sample record gives a slope of $\qty{3.247e-15}{V/Hz}$ and $S_\mathrm{J} = \qty{163.6}{nV^2/Hz}$ at $\qty{294.15}{K}$. Find $e/k_\mathrm{B}$. (c) The meter on DC volts reads 0.5 % high, and the thermometer $\qty{1}{K}$ low. Which way does each move the result, and by how much?
:::
