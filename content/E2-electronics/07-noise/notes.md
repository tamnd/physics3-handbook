---
title: Notes
---

## History

::: note {for=history}
In 1918 Walter Schottky predicted two noises in the circuit of a vacuum tube [@schottky1918]. One came from the single electrons of its current, the shot effect. The other came from the heat motion of the charges in its circuit, and he judged that the shot effect would mask it. Nine years later John B. Johnson measured that second noise at the Bell Telephone Laboratories [@johnson1928]. He found it was often by far the larger part of the noise of a good amplifier. His colleague Harry Nyquist gave the theory in a few pages of the same volume of the Physical Review [@nyquist1928]. Nyquist wrote his argument for a long line with waves in it. He noted that quantum theory changes the result at frequencies near $k_\mathrm{B}T/h$. In 1925 Johnson had also found a noise of tubes that rose towards low frequencies. Schottky explained it the next year by slow changes of the surface of the cathode. He called it the flicker effect, which gave $1/f$ noise its other name.
:::

## Where it goes

The second half of the chapter reads the noise of an amplifier from its data sheet, as a voltage source and a current source at its input. It finds the source resistance that suits each amplifier best, and the noise figure. The two labs then measure the Johnson noise of resistors to find $k_\mathrm{B}$, and the shot noise of a photodiode to estimate $e$. Chapter 9 meets the noise of a converter, the steps of its levels, which behave like one more white noise. Chapter 11 builds a lock-in amplifier, which moves a slow signal above the $1/f$ corner and makes its band a fraction of a hertz. The same ideas set the limits of a radio telescope, a camera sensor and the detectors of gravitational waves.

## Other books

Horowitz and Hill give a long chapter on low-noise design [@horowitz2015, Chapter 8]. It covers Johnson and shot noise, $1/f$ noise, the noise of transistors and op-amps, and a large table of measured amplifiers. Their treatment of interference, shields and ground loops is in the same chapter.
