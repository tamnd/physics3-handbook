"""F4, Chapter 12, fig:tns-cut. A bar pulled along its axis, cut straight across and at a slant.

The left part of the bar is drawn, 0.5 units thick; the stress sigma_0 is drawn 0.8 units long. (a) A cut straight
across: the traction sigma_0 along the axis. (b) A cut with its normal at 30 degrees to the axis: the traction
t = sigma_0 cos 30 = 0.866 sigma_0 along the axis, split into sigma_n = sigma_0 cos^2 30 = 0.75 sigma_0 along the
normal and tau = sigma_0 sin 30 cos 30 = 0.433 sigma_0 along the cut. (c) sigma_n / sigma_0 = cos^2 theta and the size
of the shear tau / sigma_0 = sin(2 theta)/2 from 0 to 90 degrees, with a dotted line at 30 degrees and the largest
shear, 0.5, at 45 degrees.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

K, H, X0 = 0.8, 0.25, -1.1
TH = 30.0
_t = math.radians(TH)
SN, TAU = math.cos(_t) ** 2, math.sin(_t) * math.cos(_t)
assert round(SN, 2) == 0.75 and round(TAU, 3) == 0.433 and round(math.cos(_t), 3) == 0.866

ALT = ("(a) The left part of a bar cut straight across, pulled to the left at its far end. On the cut face, small "
       "arrows sigma 0 point to the right, along the axis. (b) The same bar cut at a slant, the normal n of the cut "
       "30 degrees from the axis. The traction t on the cut still points along the axis and splits into sigma n "
       "along the normal and tau along the cut. (c) A graph against the angle theta from 0 to 90 degrees: sigma n "
       "over sigma 0 falls from 1 to 0 as cos squared theta, and the shear rises from 0 to its largest value, one "
       "half, at 45 degrees and falls back to 0.")


def bar(c, dx):
    """The left part of the bar, its cut through (0, 0) leaning by dx at the top."""
    c.path([(X0, -H), (dx, -H), (-dx, H), (X0, H)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.85))
    c.path([(dx, -H), (-dx, H)], color="ink", width=style.CURVE)
    c.arrow((X0, 0), (X0 - 0.4, 0), color="ink", width=style.VECTOR)


@figure("f4-12-cut", size=(FULL, 1.9), panels=3, ratios=(1.0, 1.05, 1.5), alt=ALT)
def cut(a, b, c):
    bar(a, 0.0)
    for y in (-0.15, 0.0, 0.15):
        a.arrow((0, y), (0.45, y), color="accent", width=style.VECTOR)
    a.label((0.45, 0.15), "\\sigma_0", pos="right", gap=2)
    a.caption = "straight across"

    dx = H * math.tan(_t)
    bar(b, dx)
    n = np.array([math.cos(_t), math.sin(_t)])
    q = np.array([-0.6 * dx, 0.6 * H])
    b.arrow(q, q + 0.3 * n, color="muted", width=style.CTRL, dash="dashed")
    b.label(q + 0.3 * n, "\\hat{\\mathbf{n}}", pos="above", gap=2)
    t = np.array([K * math.cos(_t), 0.0])
    b.arrow((0, 0), t, color="accent", width=style.CURVE)
    b.label(t, "\\mathbf{t}", pos="right", gap=3)
    ph.components(b, (0, 0), t, labels=("\\sigma_\\mathrm{n}", "\\tau"), axis=TH, pos=("above right", "below"))
    b.caption = "at a slant"

    f = ph.Frame(c, (0, 90), (0, 1), box=(0, -0.7, 1.9, 0.6))
    f.axes("\\theta", "", xticks=(0, 30, 45, 90), yticks=(0, 0.5, 1),
           xticklabels=("0", "30^\\circ", "45^\\circ", "90^\\circ"), yticklabels=("0", "0.5", "1"))
    f.curve(lambda x: math.cos(math.radians(x)) ** 2, color="accent", label="\\sigma_\\mathrm{n}/\\sigma_0",
            at=0.25, pos="above right")
    f.curve(lambda x: 0.5 * math.sin(math.radians(2 * x)), color="ink", label="\\tau/\\sigma_0", at=0.75,
            pos="above right")
    c.path([f(TH, 0), f(TH, SN)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(TH, SN)
    f.point(TH, TAU)
    f.point(45, 0.5)
