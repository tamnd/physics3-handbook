"""E3, Chapter 9, fig:fpi-exr-ring (exr:fpi-mode-cleaner). The input mode cleaner of LIGO from above, not to scale: a
ring cavity of three mirrors in a long thin triangle. Two flat mirrors sit close together at the left end, the input
mirror (top) and the output mirror (bottom); a curved mirror sits at the far apex on the right. Each mirror is drawn
along the line that bisects the beams it joins, so that the beams obey the law of reflection. The light enters
through the input mirror ("in", along the beam to the far mirror), runs to the far mirror, back to the output mirror
and up to the input mirror, the arrows all one way round; part of it leaves through the output mirror ("out", along
the beam from the far mirror). The round trip is 32.9 m (the text, [@aasi2015]).
"""

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style

P_IN = np.array([0.0, 0.32])          # the input mirror
P_OUT = np.array([0.0, -0.32])        # the output mirror
P_FAR = np.array([4.0, 0.0])          # the curved far mirror
HM = 0.24                             # the half length of a flat mirror
TM = 0.07                             # the thickness of a mirror
EXT = 0.9                             # the length of the beams outside


def unit(v):
    v = np.asarray(v, float)
    return v / np.hypot(*v)


def flat(c, p, d_in, d_out):
    """A flat mirror at p that turns the beam from the direction d_in to d_out: its normal is along d_out - d_in;
    the glass lies on the side away from the beams."""
    n = unit(np.asarray(d_out) - np.asarray(d_in))          # points to the side of the beams
    t = np.array([-n[1], n[0]])
    a, b = p - HM * t, p + HM * t
    c.path([a, b, b - TM * n, a - TM * n], color="ink", width=style.CTRL, fill="muted!30", closed=True)
    c.segment(a, b, color="ink", width=2.0)


def curved(c, p, rc=1.6, half=0.26):
    """The far mirror, concave to the left, its vertex at p."""
    ys = np.linspace(-half, half, 41)
    front = [p + (-(rc - np.sqrt(rc ** 2 - y ** 2)), y) for y in ys]
    back = [q + (TM, 0.0) for q in front[::-1]]
    c.path(front + back, color="ink", width=style.CTRL, fill="muted!30", closed=True)
    c.path(front, color="ink", width=2.0)


ALT = ("A sketch from above, not to scale, of the input mode cleaner of LIGO: three mirrors at the corners of a long "
       "thin triangle. Two flat mirrors sit close together at the left end, one above the other, and a curved "
       "mirror sits at the far right corner. A beam marked in enters through the upper mirror and runs to the far "
       "mirror, back to the lower mirror, and up to the upper mirror again, with arrows all one way round. A beam "
       "marked out leaves through the lower mirror. A label reads round trip 32.9 metres.")


@figure("e3-09-exr-ring", size=(W(0.75), 1.25), alt=ALT)
def exr_ring(c):
    d1 = unit(P_FAR - P_IN)           # input mirror to far mirror
    d2 = unit(P_OUT - P_FAR)          # far mirror to output mirror
    d3 = unit(P_IN - P_OUT)           # output mirror to input mirror
    flat(c, P_IN, d3, d1)
    flat(c, P_OUT, d2, d3)
    curved(c, P_FAR)
    ray(c, P_IN, P_FAR, at=0.5)
    ray(c, P_FAR, P_OUT, at=0.5)
    ray(c, P_OUT, P_IN, at=0.6)
    # in and out, through the flat mirrors, along the beams inside
    p0 = P_IN - EXT * d1
    ray(c, p0, P_IN - 0.1 * d1, at=0.55)
    q1 = P_OUT + EXT * d2
    ray(c, P_OUT + 0.1 * d2, q1, at=0.6)
    c.text(p0, "in", pos="left", gap=3)
    c.text(q1, "out", pos="left", gap=3)
    c.text((2.0, -0.32), r"round trip $32.9\ \mathrm{m}$", pos="below", gap=2)
    c.text((2.0, 0.3), "not to scale", pos="above", gap=2)
