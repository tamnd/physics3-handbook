"""F7, Chapter 2, fig:nas-third-law, Section 4 (Marius). The four moons of Jupiter on logarithmic axes: the period T in
days against the largest distance a from Jupiter in diameters of Jupiter. Hollow: Marius's final periods (Mundus
Iovialis, 1614, E1v) against his largest distances in minutes, which count diameters since he takes the diameter of
Jupiter as 1 minute. Filled: the sidereal periods and mean distances from JPL Horizons, 1609 to 1618. Accent: the
line of slope 3/2 through the modern points. Dashed: the weighted fit to Marius's points, k = 1.615
(data/F7/marius-1614)."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import M14_FIT, M14_MODERN, M14_PTS  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

L = math.log10
X0, X1, Y0, Y1 = L(2), L(20), L(1), L(30)
C15 = sum(L(t) - 1.5 * L(a) for a, t in M14_MODERN) / 4      # log10 C of T = C a^(3/2)
assert all(abs(L(t) - C15 - 1.5 * L(a)) < 0.002 for a, t in M14_MODERN)
assert all(X0 < L(a) < X1 and Y0 < L(t) < Y1 for a, t in M14_PTS + M14_MODERN)


def marius(la: float) -> float:
    """log10 T on the fitted line ln a = c + m ln T."""
    return (la * math.log(10) - M14_FIT["marius_c"]) / M14_FIT["marius_m"] / math.log(10)


NAMES = ["Io", "Europa", "Ganymede", "Callisto"]

ALT = ("A graph with logarithmic axes: the period in days, from 1 to 30, against the largest distance from Jupiter "
       "in diameters of Jupiter, from 2 to 20. Four small filled marks, labelled Io, Europa, Ganymede and Callisto, "
       "rise from the lower left to the upper right. Around each of them, almost on top of it, is a larger hollow "
       "ring. A key at the top left says that the rings are Marius 1614 and the filled marks Horizons. A solid "
       "accent line through the filled marks is labelled T proportional to a to the three halves. A dashed line, "
       "labelled Marius fit, k equals 1.62, starts a little below it at the lower left, runs a little steeper and "
       "meets it near Callisto.")


@figure("f7-02-third-law", size=(3.7, 3.0), aspect="auto", alt=ALT)
def third_law(c):
    xt, yt = [2, 3, 5, 10, 20], [1, 2, 5, 10, 20]
    ph.plot_frame(c, X0, X1, Y0, Y1, x="a", y="T", xunit=r"\text{diameters}", yunit="d",
                  xticks=[L(v) for v in xt], xticklabels=[str(v) for v in xt],
                  yticks=[L(v) for v in yt], yticklabels=[str(v) for v in yt], grid=False)
    top = min(X1, (Y1 - C15) / 1.5)                                  # the accent line stops at T = 30 d
    low = max(X0, M14_FIT["marius_c"] / math.log(10))                # the dashed line starts at T = 1 d
    c.segment((X0, C15 + 1.5 * X0), (top, C15 + 1.5 * top), color="accent", width=1.1)
    c.segment((low, marius(low)), (L(16.5), marius(L(16.5))), color="ink", width=0.7, dash="dashed")
    for (a, t), (am, tm), name in zip(M14_MODERN, M14_PTS, NAMES):
        c.point((L(am), L(tm)), hollow=True, r=3.4)
        c.point((L(a), L(t)), color="accent", r=1.7)
        c.text((L(a), L(t)), name, pos="below right", gap=5)
    c.text((L(11.5), C15 + 1.5 * L(11.5)), r"$T \propto a^{3/2}$", pos="above left", gap=4, color="accent")
    c.text((L(10), marius(L(10))), r"Marius fit, $k = 1.62$", pos="below right", gap=6)
    c.point((L(2.35), L(21)), hollow=True, r=3.4)
    c.text((L(2.35), L(21)), "Marius 1614", pos="right", gap=6)
    c.point((L(2.35), L(14)), color="accent", r=1.7)
    c.text((L(2.35), L(14)), "Horizons", pos="right", gap=6)
