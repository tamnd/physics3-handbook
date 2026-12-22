"""Q1, Chapter 5, fig:xry-anderson. A scheme of Anderson's track of 2 August 1932 (Anderson 1933, Fig. 1), not a copy
of the photograph: a vertical chamber with a lead plate across it, a positive track that comes up from below with
Br = 0.21 T m (radius 14 cm at 1.5 T) and leaves the plate above with Br = 0.075 T m (radius 5 cm). One unit of the
drawing is 2 cm. The field points into the page, so a positive charge that moves up bends to the left."""

import math

from phb.figlib import WIDE, figure, style

ALT = ("A circle that stands for the chamber, with a thick horizontal bar across its middle labelled lead plate. A "
       "curved track comes up from the bottom, bends gently to the left and crosses the bar. Above the bar the track "
       "bends more sharply to the left and ends in an arrow. The part below the bar is labelled 63 MeV and the part "
       "above it 23 MeV. A small circle with a cross in the upper right is labelled B.")

B = 1.5                         # T
R1, R2 = 0.21 / B * 100 / 2, 0.075 / B * 100 / 2      # the radii in units of the drawing (2 cm)
assert f"{R1:.1f}" == "7.0" and f"{R2:.1f}" == "2.5"


def arc(cx: float, r: float, a0: float, a1: float, n: int = 40):
    angles = [math.radians(a0 + (a1 - a0) * k / n) for k in range(n + 1)]
    return [(cx + r * math.cos(a), r * math.sin(a)) for a in angles]


@figure("q1-05-anderson", size=(WIDE, 2.9), alt=ALT)
def anderson(c):
    c.circle((-0.6, 0.0), 4.0, color="ink", width=style.CTRL)
    c.region([(-4.3, -0.15), (3.1, -0.15), (3.1, 0.15), (-4.3, 0.15)], color="ink", k=0.7)
    c.text((-3.9, 0.15), "lead plate", pos="above right", gap=3)
    low = arc(-R1, R1, -31, 0)
    high = arc(-R2, R2, 0, 75)
    c.path(low, color="accent", width=style.VECTOR)
    c.path(high[:-2], color="accent", width=style.VECTOR)
    c.arrow(high[-3], high[-1], color="accent", width=style.VECTOR)
    c.label(low[12], r"63\ \mathrm{MeV}", pos="right", gap=6)
    c.label(high[22], r"23\ \mathrm{MeV}", pos="right", gap=6)
    c.circle((1.2, 2.7), 0.22, color="ink", width=style.CTRL)
    c.segment((1.2 - 0.155, 2.7 - 0.155), (1.2 + 0.155, 2.7 + 0.155), color="ink", width=style.CTRL)
    c.segment((1.2 - 0.155, 2.7 + 0.155), (1.2 + 0.155, 2.7 - 0.155), color="ink", width=style.CTRL)
    c.label((1.2, 2.7), "B", pos="right", gap=8)
