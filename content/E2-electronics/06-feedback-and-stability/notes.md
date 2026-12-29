---
title: Notes
---

## History

::: note {for=history}
Harold Black's amplifiers with negative feedback held their gain, but some of them sang: they broke into a tone of their own when the loop gain was raised [@black1934]. Nobody could say in advance which ones would. In 1932 Harry Nyquist, a colleague of Black in the Bell System, gave the answer [@nyquist1932]. He followed the loop gain round the complex plane as the frequency runs from zero to infinity, and showed that the loop is steady unless the curve encircles the point $-1$. Hendrik Bode, also at Bell Labs, turned the test into the gain and phase margins of a Bode plot during the 1940s, the form this chapter uses. The condition for an oscillator is older. The German physicist Heinrich Barkhausen, who taught at Dresden, wrote it down for circuits of tubes in his textbook on electron tubes. In 1939 William Hewlett, a student at Stanford, wrote his thesis on an oscillator built round the bridge that Max Wien had used in 1891 to measure capacitance [@hewlett1939]. Hewlett held its size steady with a small lamp. With David Packard he sold it as the HP 200A, the first product of their company, made in a garage in Palo Alto. The Walt Disney studio bought eight of a later model to test the sound of the film Fantasia. The howl of a microphone is often called the Larsen effect, after the Danish physicist Søren Absalon Larsen, who studied it early in the twentieth century.
:::

## Where it goes

The loop gain and the phase margin come back whenever a circuit has feedback. The second half of the chapter turns positive feedback into two thresholds, the Schmitt trigger, and makes square waves with it and with the 555 timer. Chapter 7 builds an amplifier of gain 1000 from two op-amps, and the margin of each stage decides whether it rings. The same ideas run a thermostat, the cruise control of a car and the regulator of a power supply. Control theory, a subject of its own, starts from the loop gain of this chapter.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 2] introduce negative feedback with transistors, and treat the stability of op-amp circuits and their compensation in detail later [@horowitz2015, Chapter 4]. Sedra and Smith [@sedra2015, Chapter 11] give the general theory of feedback, with the four kinds of loop of an amplifier, the margins of gain and phase, and the frequency compensation of an op-amp. Horowitz and Hill build the Wien bridge and the phase-shift oscillator, with the diodes that hold their size [@horowitz2015, Chapter 7], and Sedra and Smith do the same [@sedra2015, Chapter 18].
