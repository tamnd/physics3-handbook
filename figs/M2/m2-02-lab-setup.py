"""M2, Chapter 2, fig:dmp-lab-setup. The set-up of lab:dmp-pendulum-decay, to scale, in metres, front view.

(a) In air: the pivot (a hook in a door frame, or a broom handle across two supports) is 2.00 m above the floor. The
thread holds a bottle 6.5 cm across and 20 cm tall with its centre L = 1.00 m below the pivot, and a tape flag
l_f = 0.60 m below the pivot. A ruler at the height of the flag gives the scale. The bottle is drawn at its
release, 15 cm to the side (the thread at asin 0.15 = 8.6 degrees, the flag 9 cm to the side). (b) In water: a
bucket 40 cm across and 40 cm high inside stands on a table 0.75 m high, filled to 1.13 m, so the top of the bottle
at rest (1.10 m) is 3 cm under the surface and its bottom (0.90 m) is 15 cm above the bottom of the bucket.
"""

import math

import numpy as np
from _m2_02_lab import DIAM, HEIGHT, L, L_FLAG

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PIVOT = np.array([0.0, 2.0])
TABLE, BUCKET_H, BUCKET_W, SURFACE = 0.75, 0.40, 0.40, 1.13
assert SURFACE - (PIVOT[1] - L + HEIGHT / 2) >= 0.03 - 1e-12
assert (PIVOT[1] - L - HEIGHT / 2) - TABLE > 0.1 and SURFACE < TABLE + BUCKET_H


def pendulum(c, angle):
    """The thread, the flag and the bottle with the thread at `angle` (radians) from the vertical."""
    u = np.array([math.sin(angle), -math.cos(angle)])
    n = np.array([-u[1], u[0]])
    top = PIVOT + (L - HEIGHT / 2) * u
    c.segment(PIVOT, top, color="ink", width=style.CTRL)
    w, h = DIAM / 2, HEIGHT / 2
    ctr = PIVOT + L * u
    corners = [ctr + sx * w * n + sy * h * u for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.path(corners, color="ink", width=style.CTRL, closed=True, fill=tint("muted", 0.6))
    flag = PIVOT + L_FLAG * u
    c.path([flag, flag + 0.05 * n, flag + 0.05 * n + 0.025 * u, flag + 0.025 * u], color="series2",
           width=style.CTRL, closed=True, fill="series2")
    return flag, ctr


def support(c):
    ph.ceiling(c, -0.3, 0.3, PIVOT[1] + 0.02)
    c.segment(PIVOT + (0, 0.02), PIVOT, color="ink", width=ph.PART)
    c.point(PIVOT, r=1.6)


@figure("m2-02-lab-setup", size=(FULL, 3.4), panels=2, ratios=(1.0, 1.0), share=False,
        alt=("(a) A front view, to scale, of a pendulum in air. A thread hangs from a pivot under a beam and "
             "holds a bottle 1 metre below the pivot. A dashed vertical line marks the thread at rest, and the "
             "thread is drawn pulled to one side so that the bottle is 15 centimetres from the dashed line. A small "
             "flag of tape sits on the thread 0.6 metres below the pivot, beside a horizontal ruler at the same "
             "height. A scale of heights at the left runs from 0.6 to 2 metres. (b) The same pendulum at rest, "
             "with the bottle under the surface of the water in a bucket that stands on a table 0.75 metres high."))
def setup(a, b):
    for c in (a, b):
        c.view(-0.62, 0.55, 0.62, 2.12)
        support(c)
        c.segment(PIVOT, PIVOT - (0, L + 0.12), color="muted", width=style.CONSTR, dash="dashed")
        x = -0.5
        c.segment((x, 0.7), (x, 2.0), color="ink", width=style.CONSTR)
        for y in (0.75, 1.0, 1.25, 1.5, 1.75, 2.0):
            c.segment((x, y), (x + 0.025, y), color="ink", width=style.CONSTR)
            c.label((x, y), f"{y:g}\\ \\mathrm{{m}}", pos="left", size="footnotesize", gap=2)

    flag, ctr = pendulum(a, math.asin(0.15 / L))
    yf = PIVOT[1] - L_FLAG * math.cos(math.asin(0.15 / L))
    a.path([(-0.18, yf - 0.07), (0.25, yf - 0.07), (0.25, yf - 0.03), (-0.18, yf - 0.03)], color="ink",
           width=style.CONSTR, closed=True, fill="white")
    for k in range(-3, 5):
        xk = 0.05 * k
        a.segment((xk, yf - 0.03), (xk, yf - (0.045 if k % 2 else 0.055)), color="ink", width=style.CONSTR)
    a.text((0.25, yf - 0.05), "ruler", pos="right", size="small", gap=3)
    a.text(flag + (0.05, 0.0), "flag", pos="right", size="small", gap=3)
    a.text(ctr + (0.04, 0), "bottle", pos="right", size="small", gap=3)
    a.segment((0, PIVOT[1] - L - 0.16), (0.15, PIVOT[1] - L - 0.16), color="ink", width=style.CTRL, arrow="<->")
    a.label((0.075, PIVOT[1] - L - 0.16), r"15\ \mathrm{cm}", pos="below", size="footnotesize", gap=2)
    a.caption = "in air"

    x0, x1 = -BUCKET_W / 2, BUCKET_W / 2
    b.region([(x0, TABLE), (x1, TABLE), (x1, SURFACE), (x0, SURFACE)], "series1", k=0.75)
    pendulum(b, 0.0)
    b.path([(x0, TABLE + BUCKET_H), (x0, TABLE), (x1, TABLE), (x1, TABLE + BUCKET_H)], color="ink", width=ph.PART)
    b.segment((x0, SURFACE), (x1, SURFACE), color="series1", width=style.CTRL)
    b.segment((-0.35, TABLE), (0.42, TABLE), color="ink", width=ph.PART)
    for xl in (-0.3, 0.37):
        b.segment((xl, TABLE), (xl, 0.62), color="ink", width=ph.PART)
    b.text((x1, SURFACE + 0.02), "water", pos="right", size="small", gap=3)
    b.text((0.42, TABLE + 0.03), "table", pos="above left", size="small", gap=2)
    b.caption = "in water"
