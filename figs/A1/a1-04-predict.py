"""A1, Chapter 4, fig:tel-predict. A small lamp in a dark room and a phone that reads the light in lux at 1, 2 and
3 m from it.

The phone reads 100 lx at 1.00 m; the readings at 2 m and 3 m are left for the reader, since the Predict asks for
them. The lamp and the phone are drawn larger than they are; the distances along the floor are to scale.
"""

import _a1_01 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

DISTS = (1.0, 2.0, 3.0)            # m
READ = ("100 lx", "?", "?")
LAMP_H = 0.55                      # m, the height of the lamp and of the phones above the floor
assert len(DISTS) == len(READ) and DISTS[0] == 1.0

ALT = ("A side view of a dark room. A small lamp stands on the left. A phone stands on the floor at 1 metre, at 2 "
       "metres and at 3 metres from the lamp, facing it. Above the phone at 1 metre the reading is 100 lux; above "
       "the phones at 2 and 3 metres the readings are question marks. The lamp and the phones are drawn larger "
       "than they are.")


def phone(c, x, y):
    """A phone standing upright with its centre at (x, y), the sensor at the top facing the lamp on the left."""
    c.rounded_rect(x - 0.035, y - 0.13, x + 0.035, y + 0.13, 0.02, color="ink", width=style.VECTOR)
    c.point((x - 0.035, y + 0.09), color="ink", r=1.2)


@figure("a1-04-predict", size=(WIDE, 1.6), alt=ALT)
def predict(c):
    ph.ground(c, -0.35, 3.35)
    # the lamp on its stand
    c.segment((0.0, 0.0), (0.0, LAMP_H - 0.07), color="ink", width=1.0)
    c.segment((-0.1, 0.0), (0.1, 0.0), color="ink", width=1.4)
    k.sun(c, (0.0, LAMP_H), r=0.06, ray=0.05)
    c.text((-0.08, LAMP_H), "lamp", pos="left", gap=6)
    for d, r in zip(DISTS, READ):
        c.segment((d, 0.0), (d, LAMP_H - 0.13), color="muted", width=style.CONSTR)
        phone(c, d, LAMP_H)
        c.text((d, LAMP_H + 0.13), r, pos="above", gap=3)
    y = -0.3
    c.arrow((0.0, y), (DISTS[-1], y), color="muted", width=style.CONSTR)
    c.tick((0.0, y), (0, 1), length=3)
    for d in DISTS:
        c.tick((d, y), (0, 1), length=3)
        c.label((d, y), rf"{d:.0f}\ \mathrm{{m}}", pos="below", gap=2)
    k.not_to_scale(c, (1.5, 1.0))
