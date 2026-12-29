"""S15, Chapter 13, fig:flu-lab-setup (lab:flu-bottle, sec:flu-bottle-lab), not to scale. (a) The side view: a box
10 cm high stands on the table against one end of a baking tray with a low rim, and a clear bottle stands on the box
at its edge, so that its wall is above the end of the tray. Three holes in a line up the side are 3, 9 and 15 cm
above the bottom of the bottle (LAB_* of _s15_13d.py); the bottom and top holes are covered with tape, and the jet
from the open middle hole lands in front of a ruler that stands on its long edge in the tray, held by a lump of
modelling clay at each end. A tape band marks the water level 20 cm above the bottom, and the level is drawn at the
mark. The depth h of the open hole below the mark and its height H above the tray are marked with double arrows.
(b) The view from above: the box, the bottle, the tray, the jet, the ruler on edge close behind the jet with clay at
its ends, and the phone opposite the splash on the near side (drawn closer than 1 m), with dashed lines of its view.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_13d import G, LAB_C, LAB_H, LAB_HH, LAB_HOLES, LAB_MARK, LAB_ST, LAB_STAND  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402
from phb.figlib.tikz import tint  # noqa: E402

assert LAB_HOLES == (0.03, 0.09, 0.15) and LAB_MARK == 0.20 and LAB_STAND == 0.10

WATER = "series1!22"
CLAY = tint("muted", 0.5)
BW = 0.09                     # m, the bottle across
BOXW = 0.13                   # m, the box
TRAY = 0.42                   # m, the tray as drawn
RIM = 0.02                    # m, the low rim of the tray as drawn
RW = 0.03                     # m, the ruler on edge: its width stands up
LEVEL = LAB_STAND + LAB_MARK  # the level at the mark, above the tray
HOLE = LAB_STAND + LAB_HOLES[1]   # the open middle hole
V = LAB_C * math.sqrt(2 * G * (LAB_H[1] - LAB_ST))   # the jet as the model draws it, a little short
XS = V * math.sqrt(2 * HOLE / G)                      # where it lands
assert abs(HOLE - LAB_HH[1]) < 1e-12 and 0.25 < XS < 0.30

ALT = ("Two drawings of the lab, not to scale. (a) The side view: a box stands on the hatched table at the left "
       "end of a tray with a low rim. A clear bottle of water stands on the box at its right edge, with a tape "
       "band at the water surface, labelled mark. Of the three holes up its right side, the bottom and top holes"
       " are covered with tape, and a jet from the middle hole curves down and splashes in front of a "
       "ruler. The ruler stands on its long edge, held by clay at each end. A double arrow left of the bottle, "
       "from the water surface down to the middle hole, is marked h. A longer double arrow, from the middle hole"
       " down to the tray, is marked H. (b) The view from above: the bottle as a circle on the square box, the "
       "tray to its right, and the jet as a straight line from the bottle along the tray. The ruler stands close "
       "behind the jet, on the far side from the phone. The phone is below the tray, opposite the splash, and "
       "dashed lines run from it to the bottle and to the far end of the ruler.")


def clay_side(c, x):
    c.path([(x - 0.014, 0.003), (x + 0.014, 0.003), (x + 0.01, 0.016), (x - 0.01, 0.016)], color="ink",
           width=style.CONSTR, closed=True, fill=CLAY)


def side(c):
    ph.ground(c, -0.27, TRAY, 0.0)       # the table ends below the end of the tray, clear of its label
    # the box and the tray with its low rim
    c.path([(-BOXW, 0.0), (0.0, 0.0), (0.0, LAB_STAND), (-BOXW, LAB_STAND)], color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.7))
    c.text((-0.5 * BOXW, 0.5 * LAB_STAND), "box", pos="center")
    # the ruler stands on its long edge behind the jet, a tick every 5 cm along its top, clay at each end
    c.path([(0.01, 0.003), (0.36, 0.003), (0.36, 0.003 + RW), (0.01, 0.003 + RW)], color="ink", width=style.CONSTR,
           closed=True, fill="light")
    for k in range(8):
        x = 0.01 + 0.05 * k
        c.path([(x, 0.003 + RW), (x, RW - 0.005)], color="ink", width=style.CONSTR)
    clay_side(c, 0.01)
    clay_side(c, 0.36)
    c.text((0.12, 0.006 + RW), "ruler", pos="above")
    c.text((0.36, 0.006 + RW), "clay", pos="above")
    c.path([(0.003, RIM), (0.008, 0.002), (TRAY - 0.005, 0.002), (TRAY, RIM)], color="ink", width=style.CURVE)
    c.text((TRAY + 0.005, 0.012), "tray", pos="right")
    # the water and the bottle
    x0, x1 = -BW, 0.0
    c.path([(x0, LAB_STAND), (x1, LAB_STAND), (x1, LEVEL), (x0, LEVEL)], color=None, closed=True, fill=WATER)
    c.path([(x0, LEVEL), (x1, LEVEL)], color="series1", width=style.CTRL)
    top = LAB_STAND + 0.24
    c.path([(-0.06, top + 0.06), (-0.06, top + 0.04), (x0, top), (x0, LAB_STAND), (x1, LAB_STAND), (x1, top),
            (-0.03, top + 0.04), (-0.03, top + 0.06)], color="ink", width=style.CURVE)
    # the tape band at the mark
    c.path([(x0 - 0.004, LEVEL - 0.004), (x1 + 0.004, LEVEL - 0.004), (x1 + 0.004, LEVEL + 0.004),
            (x0 - 0.004, LEVEL + 0.004)], color="ink", width=style.CONSTR, closed=True, fill=tint("muted", 0.25))
    c.text((x1 + 0.012, LEVEL + 0.016), "mark", pos="right")
    # the tape on the bottom and top holes
    for y in (LAB_HOLES[0], LAB_HOLES[2]):
        yy = LAB_STAND + y
        c.path([(x1, yy - 0.009), (x1 + 0.006, yy - 0.009), (x1 + 0.006, yy + 0.009), (x1, yy + 0.009)],
               color="ink", width=style.CONSTR, closed=True, fill=tint("muted", 0.4))
    c.text((x1 + 0.014, LAB_STAND + LAB_HOLES[2] - 0.006), "tape", pos="right")   # clear of the jet
    # the jet from the middle hole, and its splash on the floor of the tray
    tland = math.sqrt(2 * (HOLE - 0.004) / G)
    pts = [(V * t, HOLE - 0.5 * G * t * t) for t in (tland * k / 40 for k in range(41))]
    c.path(pts, color="series1", width=style.VECTOR)
    xs = pts[-1][0]
    for dx in (-0.012, 0.012):
        c.path([(xs + 0.6 * dx, 0.006), (xs + 1.4 * dx, 0.022)], color="series1", width=style.CTRL)
    # the depth h and the height H
    c.path([(x0 - 0.006, LEVEL), (-0.14, LEVEL)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(x0 - 0.006, HOLE), (-0.215, HOLE)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(-0.12, LEVEL), (-0.12, HOLE)], color="ink", width=style.CONSTR, arrow="<->")
    c.label((-0.12, 0.5 * (LEVEL + HOLE)), "h", pos="left", gap=2)
    c.path([(-0.195, HOLE), (-0.195, 0.0)], color="ink", width=style.CONSTR, arrow="<->")
    c.label((-0.195, 0.5 * HOLE), "H", pos="left", gap=2)
    c.view(-0.27, 0.48, -0.04, 0.42)


def above(c):
    # the tray, the box and the bottle
    c.path([(0.0, -0.15), (TRAY, -0.15), (TRAY, 0.15), (0.0, 0.15)], color="ink", width=style.CURVE, closed=True,
           fill="light")
    c.text((0.5 * TRAY, 0.16), "tray", pos="above")
    c.path([(-BOXW, -0.065), (0.0, -0.065), (0.0, 0.065), (-BOXW, 0.065)], color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.7))
    c.text((-BOXW - 0.01, 0.0), "box", pos="left")
    c.circle((-0.045, 0.0), 0.045, color="ink", width=style.CURVE, fill=WATER)
    c.circle((-0.045, 0.0), 0.015, color="ink", width=style.CONSTR, fill="white")
    # the ruler on its edge, close behind the path of the jet, with a lump of clay at each end
    c.path([(0.01, 0.012), (0.36, 0.012), (0.36, 0.018), (0.01, 0.018)], color="ink", width=style.CONSTR,
           closed=True, fill="white")
    for x in (0.01, 0.36):
        c.circle((x, 0.015), 0.013, color="ink", width=style.CONSTR, fill=CLAY)
    c.text((0.12, 0.022), "ruler", pos="above")
    c.text((0.33, 0.03), "clay", pos="above")
    # the jet, seen from above, and its splash
    c.path([(0.0, 0.0), (XS, 0.0)], color="series1", width=style.VECTOR)
    c.circle((XS, 0.0), 0.01, color="series1", width=style.CTRL)
    c.text((0.12, -0.01), "jet", pos="below")
    # the phone, held opposite the splash on the near side (drawn closer than 1 m)
    px, py = XS, -0.4
    c.path([(px - 0.035, py - 0.05), (px + 0.035, py - 0.05), (px + 0.035, py), (px - 0.035, py)], color="ink",
           width=style.CTRL, closed=True, fill=tint("muted", 0.6))
    c.rounded_rect(px - 0.07, py, px + 0.07, py + 0.022, 0.006, color="ink", width=style.CTRL, fill="ink")
    for q in ((-0.045, -0.05), (0.36, 0.002)):
        c.path([(px, py + 0.024), q], color="muted", width=style.CONSTR, dash="dashed")
    c.text((px - 0.08, py - 0.01), "phone", pos="left")
    c.view(-0.27, 0.48, -0.47, 0.22)


@figure("s15-13-lab-setup", size=(4.7, 2.3), panels=2, alt=ALT)
def lab_setup(a, b):
    a.caption = "side view"
    side(a)
    b.caption = "from above"
    above(b)
