"""A1, Chapter 4, fig:tel-exr-occultation (exr:tel-occultation). A model light curve of a double star as the edge of
the Moon passes in front of it: the light falls to 0.880 of the total when the fainter star is covered, then to 0
when the brighter star is covered 4.4 s later. A model, not a measurement.

The two stars are given the V magnitudes of Alnitak A and B in the Bright Star Catalogue (2.05 and 4.21, data/A1/
star-magnitudes), which make 1.91 together; the Moon never passes in front of Alnitak itself. The steps are smoothed a
little, as the edge of the Moon takes a short time to cross a star.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

MA, MB = 2.05, 4.21
assert (t.star_named("Alnitak")["vmag"], t.star_named("Alnitak B")["vmag"]) == (MA, MB)
FA, FB = t.flux_ratio(MA), t.flux_ratio(MB)
assert round(FA / (FA + FB), 3) == 0.880 and round(t.mag_sum(MA, MB), 2) == 1.91
T1, T2 = 2.0, 6.4                # s, the times at which B and A are covered
RATE = 13.18 * 3600 / 86400      # arcsec per s, the motion of the Moon against the stars
assert round(RATE, 3) == 0.549 and round(RATE * (T2 - T1), 1) == 2.4


def step(x, x0, w=0.08):
    return 1 / (1 + np.exp((x - x0) / w))


TS = np.linspace(0, 9, 600)
FS = 0.880 * step(TS, T2) + 0.120 * step(TS, T1)

ALT = ("A graph of the light of a double star against time, from 0 to 9 seconds, in units of the total light. The "
       "light is 1 until 2 seconds, falls in a sharp step to 0.880, stays there for 4.4 seconds, and falls in a "
       "second sharp step to 0 at 6.4 seconds. It is a model, not a measurement.")


@figure("a1-04-exr-occultation", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def occultation(c):
    f = ph.Frame(c, (0, 9), (0, 1.15))
    f.axes("t", r"F/F_\mathrm{total}", "s", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 0.88, 1.0],
           yticklabels=["0", "0.5", "0.880", "1"])
    c.curve(f.pts(TS, FS))
    y = 1.07
    ph.dimension(c, f(T1, y), f(T2, y), None)
    c.label((f(T1, y) + f(T2, y)) / 2, r"4.4\ \mathrm{s}", pos="above", gap=2)
    for x in (T1, T2):
        c.segment(f(x, 0), f(x, y), color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(3.6, 0.3), "model, not a measurement", pos="center", color="mutedtext", size="footnotesize")
