---
title: Signals in time and frequency
---

::: figure fig:sig-opening {fig=e2-02-opening width=1}
Two cables of the same length, $\qty{5}{m}$, drawn against the wavelengths of their signals in free space. (a) A speaker cable carries sound up to $\qty{20}{kHz}$, with a wavelength of $\qty{15}{km}$: the whole cable is a three-thousandth of one wavelength, and at any moment it has nearly the same voltage from end to end. (b) An antenna cable carries a radio signal of $\qty{100}{MHz}$, with a wavelength of $\qty{3.0}{m}$: the cable holds more than one and a half wavelengths, and its voltage changes sign along it.
:::

Join a speaker to an amplifier, and almost any pair of wires will do: bell wire, a lamp cord, two jumper wires twisted together. The music sounds the same. Join a radio to its antenna on the roof, and the shop sells you a coaxial cable of a set kind, with a set impedance, and tells you not to use anything else. Both cables carry a signal from one place to another, a few metres away. Why does the first not matter, and the second does?

The answer lies in how fast each signal changes. The music has its highest notes near $\qty{20}{kHz}$. A change in a cable moves along it at about two thirds of the speed of light, so in one period of the highest note it covers about $\qty{10}{km}$, and in free space the wavelength is $\qty{15}{km}$. The speaker cable is $\qty{5}{m}$ long. At any moment its voltage is nearly the same from end to end, and the cable is just two wires with a small resistance (@fig:sig-opening (a)). A radio station near $\qty{100}{MHz}$ has a wavelength of $\qty{3.0}{m}$, shorter than the cable. Now the two ends of the cable see different parts of the wave at the same moment, and the cable is no longer a pair of wires but a path for a wave. A wave can reflect at the end, and how much reflects depends on the cable (@fig:sig-opening (b)).

So the question "does the wire matter?" has no answer until you say what signal goes through it. This chapter gives the language to say it. A signal can be read in two ways: as a voltage that changes in time, the trace of an oscilloscope, or as a sum of sines of different frequencies, each with its own size. The second way is powerful because a circuit of resistors, capacitors and coils treats each sine on its own: a sine goes in and a sine of the same frequency comes out, only larger or smaller and shifted. So one curve, the response at each frequency, tells what the circuit does to any signal.

The chapter first takes signals apart into sines. It then finds the response of a circuit at each frequency with the phasors and impedances of E1, draws it as a Bode plot, and uses it to design filters of the first and second order. The second half of the chapter joins the two pictures, time and frequency, says when the size of a circuit makes the lumped model fail, and turns the sound card of a computer into an instrument for a home lab.

The chapter uses the capacitor and the RC circuit of E1, Chapters 5 and 6, and the phasors, impedances and resonance of E1, Chapter 11. From Chapter 1 it takes the divider, the node method and the Thévenin equivalent, which work with impedances as they work with resistances. It uses complex numbers and logarithms.

## Goals

After this chapter you can:

- describe a signal by its waveform in time and by the sines that make it up, in words and with a spectrum read on a computer;
- use the phasors and the impedances of E1 to find the ratio of output to input of a network at each frequency;
- draw and read a Bode plot of gain and phase, with its slopes in decibels per decade and its corner frequencies;
- design low-pass, high-pass and band-pass filters of first and second order, and find the response of each to a step and to a square wave;
- say when the size of a circuit, compared with a wavelength, makes the lumped model fail;
- measure the frequency response of an RC and an RLC filter with a sound card.

## Are you ready?

This chapter uses the reactance, the impedance, the time constant, the rms value and the logarithm. Try the questions. If an answer is wrong, read E1 again: @eq:lac-reactance, @eq:lac-impedances, @eq:lac-z-size, @eq:cur-rc-charge and @eq:lac-rms.

::: check chk:sig-ready
1. Find the reactance of a capacitor of $\qty{10}{nF}$ at $\qty{1.59}{kHz}$, and of a coil of $\qty{10}{mH}$ at $\qty{5.03}{kHz}$.
2. A resistor of $\qty{100}{Ω}$ is in series with a coil of $\qty{10}{mH}$. Find the size and the angle of their impedance at $\qty{1.59}{kHz}$.
3. A capacitor of $\qty{10}{nF}$ charges through $\qty{10}{kΩ}$ from a source of $\qty{5.0}{V}$. Find the time constant, and the voltage of the capacitor one time constant after the start.
4. A sine wave has the amplitude $\qty{1.0}{V}$. What is its rms value?
5. Find $\log_{10} 1000$, $\log_{10} 2$, $\log_{10} 0.5$ and $10^{-1.5}$.
:::

## Predict

::: figure fig:sig-predict {fig=e2-02-predict width=0.9}
A square wave of $\qty{1}{kHz}$, from $\qty{0}{V}$ to $\qty{1}{V}$, goes into an RC low-pass filter whose corner frequency is also $\qty{1}{kHz}$. What comes out?
:::

Before you read on, look at @fig:sig-predict. A square wave of $\qty{1}{kHz}$ goes into a low-pass filter of one resistor and one capacitor, chosen so that its corner, the frequency where it starts to cut, is $\qty{1}{kHz}$ too. Sketch the wave that comes out. Is it still square? Is it smaller? Does it still go from nearly $\qty{0}{V}$ to nearly $\qty{1}{V}$? Write down your sketch and a reason. @ex:sig-predict-square answers the question in two ways, by the sines and by the time constant, and they agree.
