"""M3, Chapter 6, fig:sml-parabola. The potential energy of a pendulum, U/(mgl) = 1 - cos(theta), and the parabola
theta^2/2 of the small-oscillation approximation, for theta from -60 to 60 degrees. The band marks the angles where
the parabola is above the curve by less than one percent of it: |theta| < 19.8 degrees (the first estimate theta^2/12 = 0.01 gives 19.85)."""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def excess(t):
    return (t * t / 2) / (1 - math.cos(t)) - 1


lo, hi = 0.1, 1.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if excess(mid) < 0.01 else (lo, mid)
EDGE = math.degrees(lo)
assert round(EDGE, 1) == 19.8 and round(excess(math.radians(45)), 3) == 0.053
ALT = ("A graph of U over m g l against the angle theta from minus 60 to 60 degrees. Two curves start together at "
       "zero at the bottom and rise on both sides. The parabola, dashed, rises a little faster than the true curve, "
       "and at 60 degrees it is clearly above it. A shaded band from minus 20 to 20 degrees marks where the two "
       "differ by less than one percent; there they can hardly be told apart.")


@figure("m3-06-parabola", size=(3.7, 2.2), aspect="auto", alt=ALT)
def parabola(c):
    f = ph.Frame(c, (-60, 60), (0, 0.6), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", r"U/mgl", xticks=[-60, -30, 0, 30, 60],
           xticklabels=[r"-60^\circ", r"-30^\circ", r"0^\circ", r"30^\circ", r"60^\circ"],
           yticks=[0, 0.25, 0.5], yat=-60)
    c.region([f(-EDGE, 0), f(EDGE, 0), f(EDGE, 0.6), f(-EDGE, 0.6)], color="accent")
    f.curve(lambda d: 1 - np.cos(np.radians(d)), color="ink", width=style.CURVE)
    f.curve(lambda d: np.radians(d) ** 2 / 2, color="accent", width=style.CURVE, dash="dashed")
    c.label(f(48, 1 - math.cos(math.radians(48))), r"1 - \cos\theta", pos="below right", gap=3)
    c.label(f(-48, math.radians(48) ** 2 / 2), r"\theta^2/2", pos="above right", color="accent", gap=3)
