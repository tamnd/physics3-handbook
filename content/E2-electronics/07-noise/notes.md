---
title: Notes
---

## History

::: note {for=history}
In 1918 Walter Schottky predicted two noises in the circuit of a vacuum tube [@schottky1918]. One came from the single electrons of its current, the shot effect. The other came from the heat motion of the charges in its circuit, and he judged that the shot effect would mask it. Nine years later John B. Johnson measured that second noise at the Bell Telephone Laboratories [@johnson1928]. He found it was often by far the larger part of the noise of a good amplifier. His colleague Harry Nyquist gave the theory in a few pages of the same volume of the Physical Review [@nyquist1928]. Nyquist wrote his argument for a long line with waves in it. He noted that quantum theory changes the result at frequencies near $k_\mathrm{B}T/h$. In 1925 Johnson had also found a noise of tubes that rose towards low frequencies. Schottky explained it the next year by slow changes of the surface of the cathode. He called it the flicker effect, which gave $1/f$ noise its other name.
:::

::: note {for=history}
Harald T. Friis of the Bell Telephone Laboratories gave the noise figure its form in 1944 [@friis1944]. He defined it for a radio receiver as the ratio of the signal-to-noise ratio of the source to that at the output. That made it a property of the receiver and its source, not of the band or the listener. In the same short paper he showed how the figures of stages in a chain combine: each later stage counts divided by the gain before it. The rule still guides the design of every receiver, from a radio telescope to a phone.
:::

## Where it goes

The noise of this chapter sets limits in the rest of the volume. Chapter 9 meets the noise of a converter, the steps of its levels, which behave like one more white noise. Chapter 11 builds a lock-in amplifier, which moves a slow signal above the $1/f$ corner and makes its band a fraction of a hertz. The noise figure and the rule of Friis set the limits of a radio telescope, a camera sensor and the detectors of gravitational waves.

## Other books

Horowitz and Hill give a long chapter on low-noise design [@horowitz2015, Chapter 8]. It covers Johnson and shot noise, $1/f$ noise, the noise of transistors and op-amps, and a large table of measured amplifiers. Their treatment of interference, shields and ground loops is in the same chapter.
