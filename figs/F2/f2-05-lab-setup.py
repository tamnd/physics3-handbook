"""F2, Chapter 5, fig:bdg-lab-setup. The set-up of the phone-pendulum lab, drawn to scale except for the thickness of
the shelf and of the thread. (a) Front view, 1 cm = 100 mm: a shelf seen from the front with a heavy book on top that
holds the thread against the front edge; the thread hangs over the edge, ell = 704 mm, to the top of a zip bag
(184 mm by 90 mm) that holds a phone (160 mm by 75 mm). Dashed lines show the thread at +-0.13 rad, the swing in the
plane of the page, with a double arrow on an arc. A tape, as a dimension line, marks ell from the edge to the top of
the bag. (b) Top view, 1 cm = 25 mm: the bag lies on a round pencil, a strip of tape across it (outlined in the accent, with its centre line) marks the line
of balance, and a dimension line marks d = 96 mm from the top of the bag to that line. ell and d are those of the
simulated readings (_f2_05.AFTER_X).
"""

import math

from _f2_05 import AFTER_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

ELL, D = 704.0, 96.0                 # mm
BAG_L, BAG_W, PH_L, PH_W, GAP = 184.0, 90.0, 160.0, 75.0, 20.0
AMP = 0.13
assert (round(AFTER_X["ell"] * 1000, 1), round(AFTER_X["d"] * 1000, 1)) == (ELL, D)

ALT = ("(a) A front view: a thin horizontal shelf labelled shelf with a box labelled book on top. A thread runs from "
       "the front edge of the shelf straight down to a tall rectangle labelled phone in bag, which holds a smaller "
       "rectangle. Two dashed lines from the edge lean to either side, and a dashed arc with arrows at both ends runs "
       "between them near the bag. On the left a vertical dimension line labelled l runs from the shelf edge to the "
       "top of the bag. (b) A top view: a wide rectangle, the bag, holds a smaller grey rectangle, the phone; a long "
       "thin pencil labelled pencil runs across under it from top to bottom; a narrow outlined strip with a centre "
       "line, labelled tape, lies across the bag over the pencil; a dimension line below the bag, labelled d, runs "
       "from the left end of the bag to the centre line of the strip.")


def hang(c):
    s = 0.01                          # cm per mm
    c.polygon([(-2.0, 0), (2.0, 0), (2.0, -0.2), (-2.0, -0.2)], color="ink", width=style.CTRL, fill="light")
    c.text((2.0, -0.1), "shelf", pos="right", gap=3)
    c.rounded_rect(-0.9, 0, 0.9, 0.55, 0.04, color="ink", width=style.CTRL, fill="white")
    c.text((0, 0.275), "book")
    top = -s * ELL
    c.segment((0, 0), (0, top), color="ink", width=style.CTRL)
    r = s * (ELL + BAG_L / 2)
    for sg in (-1, 1):
        c.segment((0, 0), (sg * r * math.sin(AMP), -r * math.cos(AMP)), color="muted", width=style.CONSTR,
                  dash="dashed")
    ra = s * (ELL - 60)
    a0 = math.degrees(-math.pi / 2 - AMP)
    c.arc((0, 0), ra, a0, a0 + 2 * math.degrees(AMP), color="muted", width=style.CTRL, arrow="<->")
    w, wp = s * BAG_W / 2, s * PH_W / 2
    c.rounded_rect(-w, top - s * BAG_L, w, top, 0.03, color="muted", width=style.CTRL, fill="white")
    c.rounded_rect(-wp, top - s * (GAP + PH_L), wp, top - s * GAP, 0.05, color="ink", width=style.CTRL,
                   fill="light")
    c.text((w, top - s * BAG_L / 2), "phone in bag", pos="right", gap=4)
    x = -1.5
    c.path([(x, 0), (x, top)], color="muted", width=style.CONSTR, arrow="<->")
    c.segment((-w, top), (x - 0.12, top), color="muted", width=style.CONSTR)
    c.segment((-2.0, 0), (x - 0.12, 0), color="muted", width=style.CONSTR)
    c.label((x, top / 2), r"\ell", pos="left", gap=3)


def balance(c):
    s = 1 / 25                        # cm per mm
    L, W = s * BAG_L, s * BAG_W
    xd = s * D
    pw = s * 7 / 2
    c.polygon([(xd - pw, -0.7), (xd + pw, -0.7), (xd + pw, W + 0.6), (xd, W + 0.95), (xd - pw, W + 0.6)],
              color="ink", width=style.CTRL, fill="light")
    c.rounded_rect(s * GAP, s * (BAG_W - PH_W) / 2, s * (GAP + PH_L), s * (BAG_W + PH_W) / 2, 0.15, color="ink",
                   width=style.CTRL, fill="light")
    c.rounded_rect(0, 0, L, W, 0.06, color="muted", width=style.CTRL)
    t = 0.28
    c.polygon([(xd - t, -0.45), (xd + t, -0.45), (xd + t, W + 0.25), (xd - t, W + 0.25)], color="accent",
              width=style.CTRL, fill="white")
    c.segment((xd, -0.45), (xd, W + 0.25), color="accent", width=style.CONSTR)
    c.text((xd - pw, W + 0.65), "pencil", pos="left", gap=3)
    c.text((xd + t, -0.3), "tape", pos="right", gap=3)
    ph.dimension(c, (0, 0), (xd, 0), r"d", offset=-0.9)


@figure("f2-05-lab-setup", size=(5.3, 3.4), panels=2, ratios=(1, 1.35), alt=ALT)
def lab_setup(a, b):
    hang(a)
    balance(b)
