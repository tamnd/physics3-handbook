"""M1, Chapter 10, fig:ladder-lab-setup and lab:ladder-slip. A metre stick with a phone taped at its middle leans
against the side of a box full of books, on a sheet of paper taped to a table. The foot moves away from the box in
steps of about 5 mm; the phone records the angle theta. A folded towel lies on the table where the stick falls, to
the left of its foot."""

import math

from _m1_10 import BODY, GROUND, add, ground, mul, polar

from phb.figlib import FULL, figure, style, tint

TH = 62.0
LEN = 2.6       # the stick, 1 m
BOX_X, BOX_W, BOX_H = 2.0, 1.6, 2.6

ALT = ("A side view of a table. On the right stands a large cardboard box, filled with books drawn as vertical lines. "
       "A metre stick leans against the left side of the box, at the angle theta to the table. A phone is taped flat "
       "on the stick at its middle. The foot of the stick stands on a sheet of paper on the table. A small arrow at "
       "the foot points away from the box and is marked steps of 5 mm. A folded towel lies on the table to the left, "
       "where the stick falls.")


@figure("m1-10-ladder-lab-setup", size=(FULL, 2.3), alt=ALT)
def setup(c):
    ground(c, -1.9, BOX_X + BOX_W + 0.3, 0.0, step=0.2, depth=0.12, color=GROUND)
    c.polygon([(BOX_X, 0), (BOX_X + BOX_W, 0), (BOX_X + BOX_W, BOX_H), (BOX_X, BOX_H)], fill=tint("ink", 0.85),
              color="ink", width=style.VECTOR)
    for i in range(7):
        x = BOX_X + 0.15 + i * 0.2
        c.segment((x, 0.1), (x, BOX_H - 0.5), color="muted", width=style.CTRL)
    c.text((BOX_X + BOX_W / 2, BOX_H - 0.25), "box of books", pos="center", color="mutedtext")
    T = math.radians(TH)
    top = (BOX_X, LEN * math.sin(T))
    foot = (BOX_X - LEN * math.cos(T), 0.0)
    c.polygon([(foot[0] - 0.5, 0), (foot[0] + 0.5, 0), (foot[0] + 0.5, 0.03), (foot[0] - 0.5, 0.03)],
              fill="white", color="ink", width=style.CTRL)
    c.text((foot[0] - 0.05, -0.15), "paper", pos="below", color="mutedtext")
    u = polar(1, TH)
    n = polar(1, TH + 90)
    w = 0.05
    c.polygon([add(foot, mul(w, n)), add(foot, mul(-w, n)), add(top, mul(-w, n)), add(top, mul(w, n))],
              fill=BODY, color="ink", width=style.VECTOR)
    mid = add(foot, mul(LEN / 2, u))
    ph = [add(mid, mul(a, u), mul(b, n)) for a, b in ((-0.3, w), (0.3, w), (0.3, w + 0.08), (-0.3, w + 0.08))]
    c.polygon(ph, fill="ink", color="ink", width=style.CTRL)
    c.text(add(mid, mul(0.25, n)), "phone", pos="above left")
    c.angle(foot, (foot[0] + 1, 0.0), top, label="\\theta", r=22)
    c.arrow((foot[0] - 0.05, 0.2), (foot[0] - 0.4, 0.2), color="accent", width=style.VECTOR)
    c.text((foot[0] - 0.4, 0.2), "steps of 5 mm", pos="left", color="accent")
    tw = [(-1.8, 0), (-0.9, 0), (-0.9, 0.12), (-1.8, 0.12)]
    c.polygon(tw, fill=tint("accent", 0.8), color="ink", width=style.CTRL)
    c.text((-1.35, 0.12), "towel", pos="above", color="mutedtext")
