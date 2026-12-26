"""A1, Chapter 13, fig:exo-exr-saturn (exr:exo-saturn). The radial velocity of the Sun seen edge on over 60 years,
from Jupiter and Saturn together (thick), and from Jupiter only (thin).

K by eq:exo-k (semi_amplitude of _a1_13.py): Jupiter 1.898e27 kg and 11.86 years, Saturn 5.683e26 kg and 29.46
years (the exercise). Both swings start at 0 on the way out at t = 0, when the two planets line up; the sum is
not exactly periodic, but its pattern comes back after the synodic period 19.85 years, as the exercise asks.

Numbers checked below: K of Saturn from 2.73 to 2.77 m/s (the answer: 2.75); the largest value of the sum over 60
years is at most 12.47 + 2.75 m/s, and above 15.0 m/s; the synodic period 19.85 years.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

PJ, PS = 11.86, 29.46
K_J = s.semi_amplitude(s.M_JUP, PJ * s.YEAR)
K_S = s.semi_amplitude(5.683e26, PS * s.YEAR)
assert 2.73 < K_S < 2.77, K_S
TS = np.linspace(0, 60, 6001)
SUM = K_J * np.sin(2 * math.pi * TS / PJ) + K_S * np.sin(2 * math.pi * TS / PS)
assert 15.0 < SUM.max() <= K_J + K_S + 1e-9, SUM.max()
assert abs(1 / (1 / PJ - 1 / PS) - 19.85) < 0.01

ALT = ("A graph of the radial velocity of the Sun, from minus 16 to 16 metres per second, against time, from 0 to "
       "60 years. A thin sine with a period of 11.9 years swings between plus and minus 12.5 metres per second: "
       "the swing from Jupiter only. A thick curve, Jupiter and Saturn together, follows it but its peaks rise and fall slowly, "
       "reaching up to about 15 metres per second, in a pattern that comes back every 20 years.")


@figure("a1-13-exr-saturn", size=(FULL, 2.3), aspect="auto", alt=ALT)
def exr_saturn(c):
    f = ph.Frame(c, (0.0, 60.0), (-16.0, 16.0), box=(0, 0, 10.0, 3.4))
    f.axes("t", r"v_\mathrm{r}", "yr", r"m/s", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-15, -10, -5, 0, 5, 10, 15],
           grid=True)
    f.curve((TS, K_J * np.sin(2 * math.pi * TS / PJ)), color="ink", width=style.CTRL)
    f.curve((TS, SUM), color="accent")
