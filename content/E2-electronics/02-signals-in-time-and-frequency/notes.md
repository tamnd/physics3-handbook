---
title: Notes
---

## History

::: note {for=history}
Joseph Fourier sent his theory of heat to the Academy of Sciences in Paris in 1807 and published it as a book in 1822. To solve the equation of heat in a bar, he wrote any starting temperature as a sum of sines, and he claimed, against the doubts of Lagrange, that even a curve with a jump could be written so [@fourier1822]. The proof of when his series converge took most of the century, and the overshoot near a jump, described by Henry Wilbraham in 1848 and then forgotten, was explained again by J. Willard Gibbs in 1899. Engineers took up the sines a century after Fourier, with the telephone. The losses of a long line had to be added up from many sections and repeaters, and in 1924 the engineers of the Bell System chose a unit that made the sum easy, a tenth of a power factor of ten. In 1929 W. H. Martin announced its new name, the *decibel*, after Alexander Graham Bell [@martin1929]. Hendrik Bode worked at Bell Labs on the amplifiers with feedback that the long lines needed. His book of 1945 gave the plots of gain and phase on log axes, the straight-line sketches, and the rule that ties the slope of the gain to the phase in a simple network [@bode1945]. Engineers still draw his plots by hand, as he did.
:::

::: note {for=history}
The first circuit that could not be treated as lumped was the telegraph cable under the sea. In 1855 William Thomson, later Lord Kelvin, modelled the cable as a resistance and a capacitance spread along its length, and found that a pulse spreads out in a time that grows as the square of the length, which set the speed of signalling on the first Atlantic cables. Oliver Heaviside added the inductance of the wires in the 1880s, wrote the equations of the ladder of @fig:sig-cable-ladder in the limit of small pieces, and showed that a line with enough inductance carries a signal with no change of shape. Coils added along telephone lines from about 1900 put his result to use, and the first long telephone lines were built that way. Chapter 12 takes up his equations.
:::

## Where it goes

The chapter gave two pictures of a signal, in time and in frequency, the rule that ties them, and an instrument that measures both. Chapter 3 meets the first circuits that are not linear, the diode rectifiers, and uses the RC low-pass again to smooth their output. Chapter 5 builds filters with op-amps, which need no coils and have no loading between stages. Chapter 6 uses Bode plots to decide whether an amplifier with feedback is stable, where the phase that this chapter treats as a detail becomes the whole question. Chapter 7 describes noise by its spectrum. Chapter 9 explains why the sound card records only below half its rate of samples, and what the low-pass before its converter is for. Chapter 11 picks a weak signal out of noise with a band-pass so narrow that no RLC circuit could give it. Chapter 12 returns to the antenna cable of the opening and to the ladder of $L'$ and $C'$, and finds what happens to a wave at the end of a cable.

## Other books

Horowitz and Hill [@horowitz2015, Chapter 1] give RC filters, decibels and Bode sketches in a few pages, with the rules of thumb of people who build circuits. Oppenheim and Willsky [@oppenheim1997] develop the frequency response and the Fourier series in the full language of signals and systems, with many worked problems, for a reader who wants the mathematics behind the sketches.
