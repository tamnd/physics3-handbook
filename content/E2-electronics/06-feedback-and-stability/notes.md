---
title: Notes
---

## History

::: note {for=history}
Harold Black's amplifiers with negative feedback held their gain, but some of them sang [@black1934]. They broke into a tone of their own when the loop gain was raised. Nobody could say in advance which ones would. In 1932 Harry Nyquist, a colleague of Black in the Bell System, gave the answer [@nyquist1932]. He followed the loop gain round the complex plane as the frequency runs from zero to infinity. The loop is steady, he showed, unless the curve encircles the point $-1$. During the 1940s Hendrik Bode, also at Bell Labs, turned the test into the margins of gain and phase. This chapter uses his form, read off a Bode plot. The condition for an oscillator is older. The German physicist Heinrich Barkhausen, who taught at Dresden, wrote it down for circuits of tubes in his textbook on electron tubes. In 1939 William Hewlett, a student at Stanford, wrote his thesis on an oscillator [@hewlett1939]. He built it round the bridge that Max Wien had used in 1891 to measure capacitance. Hewlett held its size steady with a small lamp. With David Packard he sold it as the HP 200A, the first product of their company, made in a garage in Palo Alto. The Walt Disney studio bought eight of a later model to test the sound of the film Fantasia. The howl of a microphone is often called the Larsen effect. It is named after the Danish physicist Søren Absalon Larsen, who studied it early in the twentieth century.

Otto Schmitt described the circuit of two thresholds in 1938, from University College London, as a thermionic trigger [@schmitt1938]. His two tubes switched cleanly on and off, with a gap between the two levels that could be set from $\qty{0.1}{V}$ to $\qty{20}{V}$, while the input drew less than a microampere. He used it in oscillographs, in thermostats and to switch lights. The 555 timer came out in the early 1970s, and the data sheet of Texas Instruments for it was first issued in 1973. That data sheet is still in print, revised in 2026, with the same formula for the frequency [@ti2026ne555].
:::

## Where it goes

The loop gain and the phase margin come back whenever a circuit has feedback. The square waves of the second half come back in Chapter 8, where flip-flops count their edges and a ring of inverters makes one more oscillator. Chapter 7 builds an amplifier of gain 1000 from two op-amps, and the margin of each stage decides whether it rings. The same ideas run a thermostat, the cruise control of a car and the regulator of a power supply. Control theory, a subject of its own, starts from the loop gain of this chapter.

On the bench the loop of @ex:fbk-tia meets capacitances that the model leaves out. The MCP6002 has $\qty{6}{pF}$ from each input to the supply and $\qty{3}{pF}$ between its inputs [@microchip2020mcp6002]. With the other input at the reference, they add about $\qty{9}{pF}$ to $C_\mathrm{d}$, and a breadboard adds a few more. The second pole falls from $\qty{2274}{Hz}$ to about $\qty{2.0}{kHz}$, and the best $C_\mathrm{f}$ rises from 3.3 to about $\qty{3.6}{pF}$.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 2] introduce negative feedback with transistors, and treat the stability of op-amp circuits and their compensation in detail later [@horowitz2015, Chapter 4]. Sedra and Smith [@sedra2015, Chapter 11] give the general theory of feedback, with the four kinds of loop of an amplifier. They treat the margins of gain and phase and the frequency compensation of an op-amp. Horowitz and Hill build the Wien bridge and the phase-shift oscillator, with the diodes that hold their size [@horowitz2015, Chapter 7]. Sedra and Smith do the same [@sedra2015, Chapter 18]. The same chapters of both books treat the Schmitt trigger, the relaxation oscillator and the 555 timer, with its use as a single pulse as well as an oscillator.
