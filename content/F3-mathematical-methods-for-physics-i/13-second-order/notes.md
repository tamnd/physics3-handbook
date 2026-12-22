---
title: Notes
---

## History

::: note {for=history}
Leonhard Euler treated homogeneous linear differential equations with constant coefficients, of any order, in a paper of the Berlin academy printed in 1743 [@euler1743]. Five years later his introduction to analysis gave the formula that joins the exponential to the cosine and the sine [@euler1748], the step that turns the complex roots of the characteristic equation into a swing inside an envelope. In 1853 William Thomson worked out the discharge of a Leyden jar, a capacitor of the time, through a coil [@thomson1853]. He found that the discharge oscillates when the resistance is small enough, and dies away with no swing when it is large: the underdamped and overdamped cases of @sec:sod-damped, in a circuit, decades before Hertz used such sparks to make radio waves [@hertz1888].
:::

## Where it goes

The equation of this chapter comes back wherever a system has a stable rest state. Chapter 11 turns the coupled equations of several masses into independent normal modes, each of them an oscillator of this chapter. Chapter 14 writes a periodic drive as a Fourier series, so that superposition gives the response to any periodic force. Outside this volume, the driven oscillator is the start of the forced vibrations and the waves of M2 Oscillations and Waves, and of the alternating-current circuits and the filters of E1 Electricity and Magnetism.

## Data

The chapter uses no data set. The readings of @lab:sod-rc-rlc are simulated: a program computes the exact voltages of the two circuits with values of the parts inside their tolerances, stated in the lab, adds a noise of half a count and rounds to a whole count, as the converter of the Arduino does. The fits treat them as a reader would treat a real run, and a reader who builds the circuit can put real readings in their place. A record of a tall building that sways after an earthquake was planned for this chapter, but no public strong-motion record that downloads without registration gave a clean free decay.

## Other books

Boas [@boas2006, Chapter 8] solves linear equations with constant coefficients, with the driven oscillator and the RLC circuit among the problems. Riley, Hobson and Bence [@riley2006, Chapter 15] treat linear equations of higher order, with the methods for the particular solution. French [@french1971waves, Chapters 3 and 4] treats free vibrations and forced vibrations and resonance with measured examples, and Taylor [@taylor1997, Chapter 8] gives the least-squares fit of a straight line that the lab uses.
