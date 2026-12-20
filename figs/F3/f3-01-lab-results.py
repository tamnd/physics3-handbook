"""F3, Chapter 1, fig:vec-lab-results. The simulated readings of @lab:vec-phone-vectors.

The five readings are those of the table of the lab (g = 9.81 m/s^2 with a small offset and a small error of scale on
each axis). Their lengths are 9.93, 9.86, 9.74, 9.88 and 9.81 m/s^2, with the mean 9.84; each is within 1.1 percent of
the mean (asserted). The noise of a mean over 10 s, less than 0.01 m/s^2, is drawn as bars of 0.005, smaller than the
dots. The angles of the five pairs from @eq:vec-angle are 30.1, 59.0, 59.7, 30.9 and 28.8 degrees, against 30.5,
59.5, 59.5, 30.5 and 29.0 from the protractor (asserted to the 0.1 degree of the table).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

READ = {"P1": (0.03, -0.05, 9.93), "P2": (9.86, -0.05, 0.08), "P3": (0.03, 9.74, 0.08), "P4": (0.03, 4.92, 8.57),
        "P5": (0.02, 8.38, 5.10)}
A4, A5 = 30.5, 59.5                                   # the protractor
PAIRS = (("P1", "P4", A4, 30.1), ("P1", "P5", A5, 59.0), ("P3", "P4", 90 - A4, 59.7), ("P3", "P5", 90 - A5, 30.9),
         ("P4", "P5", A5 - A4, 28.8))

LENS = np.array([np.linalg.norm(v) for v in READ.values()])
MEAN = float(LENS.mean())
assert np.allclose(LENS, (9.93, 9.86, 9.74, 9.88, 9.81), atol=0.005)
assert abs(MEAN - 9.84) < 0.005 and np.max(np.abs(LENS / MEAN - 1)) < 0.011


def angle(p: str, q: str) -> float:
    a, b = np.array(READ[p]), np.array(READ[q])
    return math.degrees(math.acos(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))))


PROT = np.array([w[2] for w in PAIRS])
DOT = np.array([angle(p, q) for p, q, _, _ in PAIRS])
assert np.allclose(DOT, [w[3] for w in PAIRS], atol=0.051) and np.max(np.abs(np.round(DOT, 1) - PROT)) < 0.5 + 1e-9

ALT = ("Two graphs. (a) The length of the reading, in metres per second squared from 9.65 to 10.0, for the five "
       "positions P1 to P5: 9.93, 9.86, 9.74, 9.88 and 9.81. A dashed line marks the mean, 9.84, and a shaded band "
       "the range of 1 percent above and below it. P3 lies just below the band; the others are inside it. (b) The "
       "angle between two readings from the dot product against the angle from the protractor, both in degrees from "
       "25 to 65, for five pairs: three points near 30 degrees and two near 60. Each point has a horizontal bar of "
       "1 degree each way. A dashed line of equal angles passes through all the bars.")


@figure("f3-01-lab-results", size=(FULL, 2.4), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0.5, 5.5), (9.65, 10.0), box=(0, 0, 2.8, 2.0))
    f.axes("", "\\lvert \\mathbf{a} \\rvert", "", "m/s^2", xticks=[1, 2, 3, 4, 5],
           xticklabels=[f"\\mathrm{{{k}}}" for k in READ], yticks=[9.7, 9.8, 9.9, 10.0], grid=False)
    lo, hi = 0.99 * MEAN, 1.01 * MEAN
    a.region([f(0.5, lo), f(5.5, lo), f(5.5, hi), f(0.5, hi)], k=0.85)
    a.segment(f(0.5, MEAN), f(5.5, MEAN), color="accent", width=style.CTRL, dash="dashed")
    a.label(f(5.5, MEAN), f"{MEAN:.2f}", pos="right", color="accent")
    a.label(f(5.5, hi), "+1\\%", pos="right", color="mutedtext")
    a.label(f(5.5, lo), "-1\\%", pos="right", color="mutedtext")
    f.errorbars(np.arange(1, 6), LENS, yerr=0.005, cap=0, r=2.2)
    a.caption = "lengths"

    g = ph.Frame(b, (25, 65), (25, 65), box=(0, 0, 2.0, 2.0))
    g.axes("", "", xticks=[30, 40, 50, 60], yticks=[30, 40, 50, 60])
    b.segment(g(25, 25), g(65, 65), color="accent", width=style.CTRL, dash="dashed")
    g.errorbars(PROT, DOT, xerr=1.0, cap=2.0, hollow=True, r=2.0)
    b.text(g(45, 25) + (0, -0.42), "protractor (°)", pos="below", size="footnotesize")
    b.text(g(25, 65) + (0, 0.25), "dot product (°)", pos="above", size="footnotesize")
    b.caption = "angles"
