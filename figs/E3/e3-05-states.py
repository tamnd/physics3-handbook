"""E3, Chapter 5, fig:pol-states. The path of the tip of E at z = 0 as the receiver sees it (x to the right, y up, the
light out of the page), from E_x = E0x cos(wt), E_y = E0y cos(wt + delta) (tip in _e3_05), with E0x = 1:
(a) linear light at 30 degrees, E0y/E0x = tan 30, delta = 0: a line, the tip swings both ways (a double arrow);
(b) right circular, E0y = E0x, delta = +90: clockwise; (c) left circular, delta = -90: anticlockwise;
(d) elliptical, E0y = 0.6 E0x, delta = +60: clockwise, in the dashed rectangle of sides 2 E0x and 2 E0y, which it
touches on all four sides (asserted). The dot is the tip at t = 0, and the arrow head sits on the path a little
later, pointing the way the tip goes; its sense is asserted against sense() of _e3_05.
"""

import math

import numpy as np

from _e3_05 import W, out_of_page, sense, tip, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

T30 = math.tan(math.radians(30))
STATES = [(1.0, T30, 0.0, 0), (1.0, 1.0, 90.0, -1), (1.0, 1.0, -90.0, 1), (1.0, 0.6, 60.0, -1)]
for _a, _b, _d, _s in STATES:
    assert sense(_a, _b, _d) == _s
_wt = np.linspace(0, 2 * math.pi, 2001)
_p = tip(1.0, 0.6, 60.0, _wt)
assert abs(_p[:, 0].max() - 1) < 1e-6 and abs(_p[:, 0].min() + 1) < 1e-6
assert abs(_p[:, 1].max() - 0.6) < 1e-6 and abs(_p[:, 1].min() + 0.6) < 1e-6
assert np.allclose(tip(1.0, 0.6, 60.0, 0.0), (1.0, 0.3))

ALT = ("Four small panels, each with an x axis to the right, a y axis up, and a circle with a dot that marks the "
       "z axis coming out of the page toward the reader. (a) Delta zero: the tip of the field swings along a straight "
       "line at 30 degrees to the x axis, both ways. (b) Delta plus 90 degrees: the tip goes round a circle, "
       "clockwise. (c) Delta minus 90 degrees: the same circle, anticlockwise. (d) Delta plus 60 degrees with the "
       "y amplitude 0.6 of the x amplitude: a tilted ellipse that goes round clockwise and touches all four sides "
       "of a dashed rectangle 2 E0x wide and 2 E0y high. In each panel a dot marks the tip at time zero.")

AX = 1.55


def _frame(c, x0=-1.3, y0=-1.3, x1=AX, y1=AX, zmark=(-1.12, 1.12)):
    c.arrow((x0, 0.0), (x1, 0.0), color="ink", width=style.AXIS)
    c.arrow((0.0, y0), (0.0, y1), color="ink", width=style.AXIS)
    c.label((x1, 0.0), "x", pos="below", gap=2.5)
    c.label((0.0, y1), "y", pos="right", gap=2.5)
    out_of_page(c, zmark)
    c.label(zmark, "z", pos="right", gap=4.5)


def _path(c, e0x, e0y, delta, s, t_arrow):
    wt = np.linspace(0, 2 * math.pi, 361)
    c.curve(tip(e0x, e0y, delta, wt), closed=True)
    # the arrow head: a short piece of the path, from t_arrow to a moment later, in the sense of the motion
    ts = np.linspace(t_arrow, t_arrow + 0.3, 12)
    piece = tip(e0x, e0y, delta, ts)
    a, b = piece[0], piece[-1]
    assert np.sign(a[0] * b[1] - a[1] * b[0]) == s
    c.path(piece, color="accent", width=style.CURVE, arrow="->")
    c.point(tip(e0x, e0y, delta, 0.0), r=2.4, color="accent")


@figure("e3-05-states", size=(W(1.0), 1.55), panels=4, alt=ALT)
def states(a, b, cc, d):
    # (a) linear at 30 degrees: the tip swings along the line, both ways
    _frame(a)
    p = tip(1.0, T30, 0.0, 0.0)
    assert abs(math.degrees(math.atan2(p[1], p[0])) - 30) < 1e-9
    assert abs(np.hypot(*p) - 1 / math.cos(math.radians(30))) < 1e-9
    a.curve([-p, p])
    a.point(p, r=2.4, color="accent")
    n = np.array([-p[1], p[0]]) / np.hypot(*p)
    a.arrow(0.2 * p + 0.24 * n, 0.8 * p + 0.24 * n, color="accent", width=style.VECTOR, both=True)
    a.arc((0.0, 0.0), 0.62, 0.0, 30.0, color="ink", width=style.CTRL)
    a.label(0.62 * unit(15.0), r"30^\circ", pos=15.0, gap=2.0)
    a.caption = r"$\delta = 0$"
    # (b) and (c) circular
    caps = (r"$\delta = +90^\circ$", r"$\delta = -90^\circ$")
    for c, (e0x, e0y, dl, s), cap in ((b, STATES[1], caps[0]), (cc, STATES[2], caps[1])):
        _frame(c)
        _path(c, e0x, e0y, dl, s, 0.55)
        c.caption = cap
    # (d) elliptical, in its dashed rectangle
    _frame(d, x0=-1.25, y0=-0.85, y1=1.15, zmark=(-1.12, 1.0))
    d.polygon([(-1, -0.6), (1, -0.6), (1, 0.6), (-1, 0.6)], color="muted", width=style.CTRL, dash="dashed")
    _path(d, *STATES[3][:3], STATES[3][3], 0.45)
    ph.dimension(d, (1.0, -0.6), (-1.0, -0.6), r"2E_{0x}", offset=0.26)
    ph.dimension(d, (-1.0, -0.6), (-1.0, 0.6), r"2E_{0y}", offset=0.2)
    d.caption = r"$\delta = +60^\circ$"
