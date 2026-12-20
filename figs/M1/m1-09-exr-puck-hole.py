"""M1, Chapter 9, fig:exr-puck-hole (exr:puck-hole). A puck of 0.20 kg on a smooth table moves on a circle of 0.40 m
at 2.0 m/s; its string goes down through a hole at the centre, and a hand below pulls it slowly to 0.10 m."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A table seen at a slant with a small hole in the middle. A puck on the table moves on a dashed circle round "
       "the hole, with a velocity arrow along the circle. A string goes from the puck to the hole and down below the "
       "table, where a hand pulls it down.")


@figure("m1-09-exr-puck-hole", size=(WIDE, 1.6), alt=ALT)
def puck(c):
    c.polygon([(-2.4, 0.0), (2.4, 0.0), (1.8, 1.0), (-1.8, 1.0)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))
    for x in (-2.1, 2.1):
        c.segment((x, 0.0), (x * 0.95, -1.2), color="ink", width=style.VECTOR)
    hole = (0.0, 0.5)
    c.path([(1.6 * math.cos(t / 60 * 2 * math.pi), 0.5 + 0.35 * math.sin(t / 60 * 2 * math.pi)) for t in
            range(61)], color="muted", width=style.CTRL, dash="dashed")
    c.circle(hole, 0.05, color="ink", width=style.CTRL, fill=tint("ink", 0.1))
    p = (1.6 * math.cos(math.radians(-60)), 0.5 + 0.35 * math.sin(math.radians(-60)))
    c.segment(hole, p, color="ink", width=style.CTRL)
    c.circle(p, 0.13, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))
    t = math.radians(-60)                 # the tangent of the circle at the puck, seen at a slant
    tx, ty = -1.6 * math.sin(t), 0.35 * math.cos(t)
    n = math.hypot(tx, ty)
    c.arrow((p[0] + 0.15 * tx / n, p[1] + 0.15 * ty / n), (p[0] + 0.9 * tx / n, p[1] + 0.9 * ty / n),
            color="accent", width=style.CURVE, label=r"2.0\ \mathrm{m/s}", pos="below")
    c.label(((hole[0] + p[0]) / 2, (hole[1] + p[1]) / 2), r"0.40\ \mathrm{m}", pos="above right",
            size="footnotesize")
    c.segment(hole, (0.0, -0.9), color="ink", width=style.CTRL, dash="dashed")
    c.rounded_rect(-0.12, -1.25, 0.12, -0.9, 0.06, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    c.arrow((0.26, -0.9), (0.26, -1.3), color="ink", width=style.CTRL)
    c.text((0.34, -1.1), "pull", pos="right")
