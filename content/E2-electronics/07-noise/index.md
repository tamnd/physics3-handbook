---
title: Noise
---

::: figure fig:nse-opening {fig=e2-07-opening width=1}
An amplifier with nothing at its input but a resistor. (a) A resistor of $\qty{1}{MΩ}$ at room temperature, at the input of an amplifier with a gain of 1000 and a band from $\qty{20}{Hz}$ to $\qty{20}{kHz}$. (b) Its output over $\qty{5}{ms}$, simulated: a ragged voltage with no pattern, $\qty{18}{mV}$ rms. Divided by the gain, that is $\qty{18}{\mu V}$ at the input, the voltage of the resistor itself.
:::

Turn up the volume of an amplifier with no music playing, and put your ear close to the speaker. You hear a soft hiss, like steam from a kettle far away. Turn the volume down, and it fades. Part of the hiss comes from the transistors of the amplifier. Part of it comes from something that looks far more innocent: the resistors.

@fig:nse-opening shows the effect at its plainest. A resistor of $\qty{1}{MΩ}$ sits at the input of an amplifier with a gain of 1000, and nothing else is joined. No battery and no signal drive it. Yet the output is a ragged voltage of $\qty{18}{mV}$ rms. The input carries $\qty{18}{\mu V}$, and the resistor makes it.

In 1927 John B. Johnson at the Bell Telephone Laboratories found where it comes from [@johnson1928]. Engineers knew that the hiss of an amplifier grew with the resistance at its input. Johnson changed the resistor, its material and its temperature. He found a mean square voltage in proportion to the resistance and to the absolute temperature, the same for a carbon filament, a metal wire or a tube of salt water. Harry Nyquist explained it in the same year from the heat motion of the electrons [@nyquist1928]. The hiss of a resistor is its temperature, made audible.

That sets a floor under every measurement. A sensor gives a signal through some resistance, and that resistance has a temperature. So the question of this chapter is: what is the smallest signal you can measure?

The chapter first describes noise by its rms value and by its spectral density, the noise in each hertz of the band. Then it finds the noise of a resistor, $\sqrt{4k_\mathrm{B}TR\,\Delta f}$, and the noise of a current made of single charges, $\sqrt{2eI\,\Delta f}$. Two further kinds have no simple formula: a noise that grows towards low frequencies, and the hum of the mains. The second half reads the noise of an amplifier from its data sheet. It then measures Boltzmann's constant with resistors and the electron charge with light.

The chapter uses the rms value from E1 and the spectrum and the sound card of Chapter 2. From Chapter 3 it takes the photodiode as a current source, and from Chapter 5 the op-amp.

## Goals

After this chapter you can:

- describe noise by its rms value and its spectral density, and add noises that do not depend on each other;
- find the noise bandwidth of a filter, and the rms noise that passes it;
- use the Johnson noise $\sqrt{4k_\mathrm{B}TR\,\Delta f}$ of a resistor and the shot noise $\sqrt{2eI\,\Delta f}$ of a current;
- recognise $1/f$ noise and hum, and tell them from white noise in a spectrum;
- find the noise of an amplifier from its data sheet, and its noise figure;
- measure the Johnson noise of resistors at room temperature and in ice water, and find $k_\mathrm{B}$ within 10 %;
- measure the shot noise of a photodiode current, and estimate $e$.

## Are you ready?

This chapter uses the rms value, the corner of an RC filter and the sound card as an instrument. Try the questions. If an answer is wrong, read again @sec:sig-signals, @sec:sig-frequency-response and @sec:sig-sound-card.

::: check chk:nse-ready
1. A sine of amplitude $\qty{1.0}{V}$ lies across $\qty{10}{kΩ}$. Find its rms value and the mean power in the resistor.
2. Find the corner frequency of a low-pass of $\qty{10}{kΩ}$ and $\qty{10}{nF}$. By what factor does it reduce the size of a sine at ten times the corner?
3. A sound card takes 48 000 samples each second. Up to which frequency can it record a sine? How many samples does a record of $\qty{2}{s}$ hold?
4. A non-inverting amplifier has $R_2 = \qty{100}{kΩ}$ and $R_1 = \qty{1.0}{kΩ}$. Find its gain. What output does $\qty{18}{\mu V}$ at its input give?
:::

## Predict

::: figure fig:nse-predict {fig=e2-07-predict width=0.8}
A resistor of $\qty{10}{kΩ}$ on a table at $\qty{20}{°C}$, with nothing joined to it. An ideal voltmeter that passes only a band of $\qty{1}{Hz}$ sits across its leads. What rms voltage does it read: about $\qty{13}{pV}$, $\qty{13}{nV}$, $\qty{13}{\mu V}$ or $\qty{13}{mV}$?
:::

Before you read on, look at @fig:nse-predict. A resistor of $\qty{10}{kΩ}$ lies on a table at room temperature. An ideal meter across it passes only a band of $\qty{1}{Hz}$ wide and reads the rms voltage there. The answer is one of four numbers, each a thousand times the one before. Choose one, and write down a reason. Then think about what happens with a band of $\qty{10}{kHz}$, ten thousand times wider. Does the reading grow ten thousand times, a hundred times, or not at all? @ex:nse-ten-kilohm gives the answer.
