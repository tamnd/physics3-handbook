"""F6, Chapter 6, fig:mce-lab-trace. The phone pendulum of the lab and the first seconds of its gyroscope.

(a) A sketch of the set-up seen along the broom handle: the handle in section, with the x axis of the phone out of
the page along it, the cords as one line, and the phone in its bag, swung by an angle drawn larger than the real
0.15 rad; L runs from the top of the handle to the middle of the phone at rest. (b) The first 6 s of the simulated
rate of turn about x, from sims/F6/bootstrap/out/lab-trace.csv, with open circles at the upward crossings of the
mean, 1.062, 2.857 and 4.654 s; the thin line is the offset 0.003 rad/s, the mean of the readings.
"""
import math

import numpy as np

from _f6_06 import table

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R = table("lab-trace.csv")
P = table("lab-periods.csv")
CROSS = [float(t) for t in P["crossing"][:3]]
OFF = 0.003
assert len(R["t"]) == 601 and R["t"][-1] == 6.0 and CROSS == [1.0620, 2.8574, 4.6539]
assert 0.5 < max(R["w"]) < 0.6 and -0.6 < min(R["w"]) < -0.5
_W = R["w"] - OFF
_UP = [R["t"][i] - _W[i] * 0.01 / (_W[i + 1] - _W[i]) for i in range(600) if _W[i] < 0 <= _W[i + 1]]
assert len(_UP) == 3 and all(abs(u - c) < 0.002 for u, c in zip(_UP, CROSS))

ALT = ("Two pictures. (a) A side view of the set-up: a small circle for the broom handle with a dot in it, marked x, "
       "a cord from the handle down to a bag with a phone in it, swung a little to the right of a dashed vertical "
       "line, and an arrow L from the top of the handle down to the middle of "
       "the phone at rest. (b) The rate of turn in radians per second against the time from 0 to 6 seconds: a "
       "smooth wave between about minus 0.53 and 0.53, with a period near 1.8 seconds. Open circles mark where it "
       "crosses zero going up, at 1.06, 2.86 and 4.65 seconds.")


def box(c, centre, w, h, th, **kw):
    """A rectangle of width w and height h about centre, turned by th radians."""
    u, v = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)])
    pts = [centre + sx * w / 2 * u + sy * h / 2 * v for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.polygon(pts, **kw)


@figure("f6-06-lab-trace", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lab_trace(a, b):
    o, rh, ln, th = np.array([1.2, 1.6]), 0.08, 1.3, 0.32
    top = o + (0, rh)
    a.segment(top, top - (0, ln + 0.3), color="muted", width=style.CTRL, dash="dashed")
    d = np.array([math.sin(th), -math.cos(th)])
    mid = top + ln * d
    a.segment(top, top + (ln - 0.24) * d, color="ink", width=style.CTRL)
    a.circle(o, rh, color="ink", width=style.VECTOR, fill=tint("ink", 0.92))
    a.point(o, r=0.9, color="ink")
    a.label(o + (rh * 0.7, rh * 0.7), "x", pos="above right")
    box(a, mid, 0.3, 0.48, th, color="ink", width=style.CTRL, fill=tint("ink", 0.92))
    box(a, mid, 0.2, 0.38, th, color="ink", width=style.CTRL, fill="muted")
    a.arrow(top + (-0.45, 0), top + (-0.45, -ln), color="ink", width=style.CTRL, both=True)
    a.segment(top + (-0.55, 0), top, color="muted", width=style.GRID)
    a.segment(top + (-0.55, -ln), top + (0, -ln), color="muted", width=style.GRID)
    a.label(top + (-0.45, -ln / 2), "L", pos="left")
    a.caption = "the set-up, seen from the side"
    f = ph.Frame(b, (0, 6), (-0.6, 0.6), box=(0, 0, 2.3, 1.7))
    f.axes("t", "\\omega_x", "s", "rad/s", xticks=[0, 2, 4, 6], yticks=[-0.5, 0, 0.5], grid=False, over=0.1)
    b.segment(f(0, OFF), f(6, OFF), color="muted", width=style.GRID)
    b.path(f.pts(R["t"], R["w"]), color="accent", width=style.VECTOR)
    for t in CROSS:
        f.point(t, OFF, r=2.1, color="ink", hollow=True)
    b.caption = "the gyroscope, simulated"
