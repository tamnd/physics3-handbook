---
title: The sound card as an instrument
---

A computer that can play and record sound holds a signal generator and a two-channel oscilloscope for the band from about $\qty{20}{Hz}$ to $\qty{20}{kHz}$. The output makes any waveform that a program writes, and the input turns two voltages into numbers many thousands of times a second. A small sound card on a USB lead costs less than a multimeter and does both jobs. It was built for music, not for measurement, so before it can measure a Bode plot you must know what it does to a signal on the way in and on the way out. This section opens it up, in a model, and shows how to calibrate it.

## The input

@fig:sig-card-input(a) shows a model of one channel of a line input. Each part of it limits what the card can measure.

::: figure fig:sig-card-input {fig=e2-02-card-input width=1}
A model of one input channel of a sound card, and what it does to a signal. (a) The jack, a coupling capacitor $C_\mathrm{in}$, the input resistance $R_\mathrm{in}$ to ground, an amplifier whose gain the computer sets, a low-pass that removes the frequencies above about $\qty{20}{kHz}$, and the converter, which takes $48000$ samples each second. With $C_\mathrm{in} = \qty{1}{\mu F}$ and $R_\mathrm{in} = \qty{20}{kΩ}$ the input is a high-pass with its corner at $\qty{8.0}{Hz}$. (b) A sine of amplitude $\qty{1.3}{V}$ on an input whose full scale is $\qty{1.0}{V}$: the samples stop at the full scale, and the tops of the wave are cut flat. The numbers are typical, not those of one card.
:::

*The coupling capacitor.* The input is joined through a capacitor, so that a steady voltage on the jack does not reach the amplifier. With the input resistance it makes the high-pass of @sec:sig-frequency-response, with the corner $f_\mathrm{L} = 1/(2\pi R_\mathrm{in}C_\mathrm{in})$, which for the numbers of the figure is $\qty{8.0}{Hz}$. So a sound card cannot measure a steady voltage at all. A sine of $\qty{20}{Hz}$ loses $0.6$ dB and turns by $22^\circ$, and by @eq:sig-tilt a square wave of $\qty{100}{Hz}$ sags by a quarter of its amplitude. A card whose input sags in this way is not broken; its high-pass is doing what it was made to do.

*The input resistance.* The input takes a current, like a meter of Chapter 1, and its resistance $R_\mathrm{in}$ is smaller than that of a meter: from about $\qty{10}{kΩ}$ to $\qty{50}{kΩ}$ for a line input. A circuit whose Thévenin resistance is a few kilohms is loaded by it, as @sec:ckt-multimeter showed for a voltmeter, and the lab of the next section must allow for this.

*The full scale.* The converter gives numbers from $-1$ to $+1$ of its full scale, and the full scale of a line input is near $\qty{1}{V}$ in amplitude, from about $\qty{0.5}{V}$ to $\qty{2}{V}$ for different cards and settings. A voltage beyond it does not give a larger number: the samples stop at the full scale and the wave is cut flat, as in @fig:sig-card-input(b). A clipped sine is no longer a sine. In its spectrum, harmonics at three and five times its frequency appear that were not in the signal. A record with flat tops, or with numbers at $\pm1$, must be taken again at a lower level.

*The microphone input.* Many computers have a microphone input in place of a line input, or a single jack for a headset. A microphone input has a full scale of a few tens of millivolts, and it puts a steady voltage of a few volts on the jack, through a resistor of a few kilohms, to power the microphone. A filter joined to it is loaded and biased in ways the models of this chapter do not include. A microphone input also has one channel, not two. For the lab use a line input with two channels, which a cheap USB sound card has.

*The samples.* A card that takes $f_\mathrm{s} = 48000$ samples each second can record sines up to $f_\mathrm{s}/2 = \qty{24}{kHz}$. A sine above this would give the same samples as a sine of a lower frequency, and the record could not tell them apart. The low-pass in front of the converter removes such sines before they are sampled, and it starts to cut near $\qty{20}{kHz}$. Chapter 9 states the rule for sampling and treats it properly. For this chapter it is enough that the card measures from its high-pass corner, a few hertz, up to about $\qty{20}{kHz}$.

*Protection.* The input survives a few volts beyond its full scale, but not more. It shares its ground with the computer, and through the charger of a laptop the computer is joined to the mains. Never join a sound card to the mains, to a supply that plugs into the mains, or to any circuit on a supply of more than a few volts. The 9 V circuits of Chapter 1 must not go straight to it: a divider of $\qty{10}{kΩ}$ over $\qty{1.0}{kΩ}$ brings $\qty{9}{V}$ down to $\qty{0.82}{V}$. In the lab of this chapter the only source is the output of the card itself, which is below $\qty{1.5}{V}$ in amplitude, so no voltage on the input can be larger than that.

*One ground.* The two inputs and the output of the card share one ground. Each channel reads the voltage of a point above that ground, so a part whose two ends are both away from ground cannot be read by one channel. The filters of the lab are built with their output across a part that has one end at ground.

## The output

The output of a card is made to drive headphones. At full volume it gives a sine of about $\qty{1}{V}$ in amplitude, and its Thévenin resistance is from about $\qty{1}{Ω}$ to $\qty{100}{Ω}$. It has its own coupling capacitor, whose corner, with a load of some kilohms, is well below $\qty{20}{Hz}$. The volume control of the computer scales the numbers before they reach the converter, so the output can be set to any level below full scale. With the output joined to an input, the card measures its own response: flat from some tens of hertz to some kilohertz, with a fall at each end (@fig:sig-card-response).

::: figure fig:sig-card-response {fig=e2-02-card-response width=1}
The gain of a sound card with its output joined to its input, simulated from the model of @fig:sig-card-input. The high-pass of the input, at $\qty{8.0}{Hz}$, and that of the output, at $\qty{3.0}{Hz}$, give $-2.5$ dB at $\qty{10}{Hz}$, and the low-pass in front of the converter cuts sharply above $\qty{20}{kHz}$. Between $\qty{50}{Hz}$ and $\qty{20}{kHz}$ the gain is flat within $0.15$ dB.
:::

## Calibration

The numbers of the card are fractions of its full scale, not volts. To turn them into volts, compare the card with the multimeter, which reads volts but only rms values and only over a narrow band. The AC range of a cheap multimeter is specified from about $\qty{40}{Hz}$ to a few hundred hertz; its manual gives the band.

1. Play a sine of $\qty{200}{Hz}$, in the band of both instruments, at a set volume, with the output joined to the input.
2. Read the output with the multimeter on AC volts. Its rms value times $\sqrt{2}$ is the amplitude in volts.
3. Record the input, and find the amplitude of the sine in fractions of the full scale. The ratio of the two amplitudes is the full scale in volts.
4. Put a resistor $R_\mathrm{s}$ of $\qty{10}{kΩ}$ between the output and the input, and record again. The input and $R_\mathrm{s}$ make a divider, so the amplitude falls by the factor $R_\mathrm{in}/(R_\mathrm{in} + R_\mathrm{s})$, which gives $R_\mathrm{in}$.
5. Join one signal to both channels, and compare them over the whole band. Their ratio should be 1 and their phase difference $0^\circ$; what you find is the correction for the two channels.

::: example ex:sig-calibration (Calibrating an input)
*Problem.* The output of a card plays a sine of $\qty{200}{Hz}$, and the multimeter reads $\qty{0.355}{V}$ rms across it. The input records the sine with the amplitude $0.480$ of its full scale. With $\qty{10}{kΩ}$ in series, the input records $0.320$. Find the full scale and the input resistance.

*Solution.* The amplitude is $\sqrt{2} \times \qty{0.355}{V} = \qty{0.502}{V}$, which the card records as $0.480$ of its full scale, so the full scale is $\qty{0.502}{V}/0.480 = \qty{1.05}{V}$. With the resistor the record falls by $0.320/0.480 = 0.667$, so $R_\mathrm{in}/(R_\mathrm{in} + \qty{10}{kΩ}) = 2/3$, and $R_\mathrm{in} = \qty{20}{kΩ}$.

*Check.* The output of the card has a Thévenin resistance too, perhaps $\qty{50}{Ω}$, but the meter read the output while the input was joined, so both readings are of the same voltage. The high-pass at $\qty{8}{Hz}$ takes $0.08$ percent at $\qty{200}{Hz}$, far below the error of the meter. The full scale holds only for this setting of the input level: change the setting, and calibrate again.
:::

::: check chk:sig-sound-card
1. A card has $R_\mathrm{in} = \qty{47}{kΩ}$ and $C_\mathrm{in} = \qty{2.2}{\mu F}$. Find the corner of its input high-pass, and the sag of a square wave of $\qty{50}{Hz}$ through it.
2. A card takes $44100$ samples each second. Up to what frequency can it record a sine?
3. The full scale of an input is $\qty{0.90}{V}$. What is the largest rms value of a sine that it can record without clipping?
4. Why can one channel of a sound card not read the voltage across the coil in the band-pass of @fig:sig-rlc-circuits(a)?
:::
