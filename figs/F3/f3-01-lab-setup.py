"""F3, Chapter 1, fig:vec-lab-setup. The five positions of the phone in @lab:vec-phone-vectors, seen from the side.

The phone is drawn 1.0 long, 0.5 wide and 0.1 thick (thicker than a phone, so that the screen shows), with the screen
as a dark line on one face. P1 flat, screen up; P2 on its left edge; P3 on its bottom edge, screen to the left (to
you); P4 and P5 on the bottom edge, the back on the top corner of a book, at alpha = 30.5 and 59.5 degrees from the
table (the angles of the table of the lab). A small block stops the foot from sliding, and a protractor at the foot
measures alpha. The arrow in each drawing is the reading, -g, which points up in every position.
"""

import math

import numpy as np
from _f3_01 import BODY, pol, slab

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, WD, T = 1.0, 0.5, 0.1                      # the length, width and thickness of the phone
UP = 0.5                                      # the length of the reading
TILTS = ((2.95, 30.5, 0.36, "\\alpha_4"), (4.5, 59.5, 0.62, "\\alpha_5"))   # foot, alpha, height of book, name


def phone(c, foot, d, length, screen_left=True):
    """The phone from its foot (on the back face) along the unit direction d, the screen on the left of d."""
    foot, d = np.asarray(foot, float), np.asarray(d, float)
    n = np.array([-d[1], d[0]])
    if not screen_left:
        n = -n
    slab(c, foot + n * T / 2, d, length, T)
    s0 = foot + n * T + 0.04 * d
    c.segment(s0, s0 + (length - 0.08) * d, color="ink", width=2.0)
    return foot + n * T / 2 + d * length / 2              # the centre


def reading(c, p, label=None):
    c.arrow(p, p + (0, UP), color="accent", width=style.CURVE, label=label, pos="right")


ALT = ("Five side views of a phone on a table, labelled P1 to P5. A dark line marks the screen. P1: the phone lies "
       "flat, screen up. P2: it stands on its long left edge, so it looks short and upright. P3: it stands on its "
       "bottom edge, upright, with the screen facing left. P4: it stands on its bottom edge and leans back on the "
       "corner of a book, at the angle alpha 4, near 30 degrees, to the table; a small block stops its foot, and a "
       "protractor at the foot measures the angle. P5: the same with a taller book, at the angle alpha 5, near 60 "
       "degrees. In each drawing an arrow from the middle of the phone, or beside an upright phone, points "
       "straight up; in P1 it is labelled minus g.")


@figure("f3-01-lab-setup", size=(FULL, 1.75), alt=ALT)
def setup(c):
    ph.ground(c, -0.15, 5.45, 0.0)
    m = phone(c, (0.0, 0.0), (1, 0), L, screen_left=True)
    reading(c, m, "-\\mathbf{g}")
    c.label((L / 2, 0), "\\mathrm{P1}", pos="below", gap=12)
    m = phone(c, (1.4, 0.0), (0, 1), WD, screen_left=False)
    reading(c, m + (0.2, 0))
    c.label((1.5, 0), "\\mathrm{P2}", pos="below", gap=12)
    m = phone(c, (2.05, 0.0), (0, 1), L, screen_left=True)
    reading(c, m + (0.17, 0))
    c.label((2.05, 0), "\\mathrm{P3}", pos="below", gap=12)
    for k, (x0, al, hb, name) in enumerate(TILTS):
        foot = np.array([x0, 0.0])
        d = pol(1, al)
        xb = x0 + hb / math.tan(math.radians(al))         # the corner of the book on the back of the phone
        c.polygon([(xb, 0), (xb + 0.42, 0), (xb + 0.42, hb), (xb, hb)], fill=BODY)
        c.polygon([(x0 - 0.12, 0), (x0, 0), (x0, 0.07), (x0 - 0.12, 0.07)], fill="ink")
        c.region([foot + pol(0.45, t) for t in np.linspace(0, 180, 61)], color="ink", k=0.93, edge="muted",
                 width=style.CONSTR)
        for t in range(15, 180, 15):
            c.segment(foot + pol(0.45, t), foot + pol(0.42 if t % 45 else 0.39, t), color="muted",
                      width=style.CONSTR)
        m = phone(c, foot, d, L, screen_left=True)
        reading(c, m)
        c.angle(foot, foot + (1, 0), foot + d, label=name, r=15)
        c.label((x0 + 0.4, 0), f"\\mathrm{{P{4 + k}}}", pos="below", gap=12)
