"""S15, Chapter 11, fig:moi-lab-setup (lab:moi-race, sec:moi-race-lab), not to scale. (a) The side view: the board lies
with its bottom end on the floor and its top end on a pile of books, at the height h; the slope is drawn steeper (18
degrees) than the 5 degrees of the text. A ruler stands on its edge across the board near the top, and a can rests
against its uphill side, seen end on (the glyph of _s15_11b.py). The finish tape lies across the board at the
distance d below the ruler, and a cushion on the floor past the bottom end stops the bodies. The height h and the
run d above the board are marked with double arrows. (b) The view from above: the board with two lanes, the ruler
across it, the full can and the empty can against its uphill side (each a rectangle, its axis across the board), the
length L, the finish tape, the cushion, and the phone on a high stand beside the board, opposite the middle of the
run, with dashed lines of its view to the ruler and to the finish tape.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_11b import body  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402
from phb.figlib.tikz import tint  # noqa: E402

TH = math.radians(18.0)       # the slope as drawn (the text has 5 degrees)
BL = 3.0                      # the length of the board in the drawing
X0 = 0.32                     # the downhill face of the ruler = the front of the bodies, from the top end
RUN = 2.4                     # the run d in the drawing (1.20 m of 1.50 m)
TOP = np.array([0.0, BL * math.sin(TH)])
DOWN = np.array([math.cos(TH), -math.sin(TH)])
NRM = np.array([math.sin(TH), math.cos(TH)])
THK = 0.05                    # the thickness of the board

ALT = ("Two drawings of the lab, not to scale. (a) The side view: a board slopes down to the right, from a pile "
       "of books on the left to the hatched floor. A double arrow from the floor to the top end of the board is "
       "marked h. Near the top, a ruler stands across the board, and a can rests against its upper side. Further"
       " down, a short mark crosses the board. A double arrow above the board, from the ruler to this mark, is "
       "marked d. A cushion lies on the floor past the bottom end. (b) The view from above: the board as a long "
       "strip with two lanes and a double arrow along its whole length marked L. A ruler lies across it near the"
       " left end, with a tinted can and a white can against its left side, one in each lane. A finish tape "
       "crosses the board near the right end, and a cushion lies past the end. Below the board, opposite the "
       "middle of the run, sits a phone, and two dashed lines run from the phone to the ruler and to the finish "
       "tape.")


def along(s, n=0.0):
    """The point at the distance s down the top face of the board, and n above it."""
    return TOP + s * DOWN + n * NRM


def side(c):
    ph.ground(c, -0.7, 3.8, 0.0)
    # the books under the top end
    y0 = 0.0
    for i, hgt in enumerate((0.31, 0.31, TOP[1] - 0.62)):
        c.path([(-0.3, y0), (0.12, y0), (0.12, y0 + hgt), (-0.3, y0 + hgt)], color="ink", width=style.CTRL,
               closed=True, fill=tint("muted", 0.7 - 0.12 * i))
        y0 += hgt
    c.text((-0.33, 0.3), "books", pos="left")
    # the board
    bot = along(BL)
    c.polygon([tuple(along(0.0)), tuple(bot), tuple(bot - THK * NRM), tuple(along(0.0) - THK * NRM)],
              fill="light", color="ink", width=style.CTRL)
    # the height h at the top end
    xh = -1.55
    c.path([(xh, TOP[1]), (xh, 0.0)], color="ink", width=style.CONSTR, arrow="<->")
    c.path([(xh - 0.06, TOP[1]), (-0.3, TOP[1])], color="muted", width=style.CONSTR, dash="dashed")
    c.label((xh, 0.5 * TOP[1]), "h", pos="left", gap=2)
    # the ruler, on its edge across the board
    c.polygon([tuple(along(X0)), tuple(along(X0 + 0.03)), tuple(along(X0 + 0.03, 0.4)), tuple(along(X0, 0.4))],
              fill=tint("muted", 0.4), color="ink", width=style.CTRL)
    c.text(tuple(along(X0 + 0.015, 0.4)), "ruler", pos="above")
    # a can against the uphill side of the ruler, seen end on
    rb = 0.11
    body(c, "full can", along(X0 - rb, rb), rb)
    # the finish tape
    c.path([tuple(along(X0 + RUN - 0.03)), tuple(along(X0 + RUN + 0.03))], color="ink", width=4.0)
    # the cushion on the floor past the bottom end
    c.rounded_rect(3.2, 0.0, 3.55, 0.18, 0.06, color="ink", width=style.CTRL, fill=tint("accent", 0.85))
    c.text((3.375, 0.18), "cushion", pos="above")
    # the run d, above the board, from the ruler to the finish tape
    a, b = along(X0 + 0.03, 0.25), along(X0 + RUN, 0.25)
    c.path([tuple(along(X0 + RUN, 0.05)), tuple(along(X0 + RUN, 0.32))], color="muted", width=style.CONSTR,
           dash="dashed")
    c.path([tuple(a), tuple(b)], color="ink", width=style.CONSTR, arrow="<->")
    c.label(tuple(0.5 * (a + b)), "d", pos="above right", gap=1)
    c.view(-1.8, 3.95, -0.12, 1.6)


def above(c):
    w = 0.34                  # half the width of the board
    c.path([(0.0, -w), (BL, -w), (BL, w), (0.0, w)], color="ink", width=style.CTRL, closed=True, fill="light")
    c.path([(0.0, 0.0), (BL, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
    # the length L of the board, above it
    c.path([(0.0, w + 0.15), (BL, w + 0.15)], color="ink", width=style.CONSTR, arrow="<->")
    for x in (0.0, BL):
        c.path([(x, w + 0.04), (x, w + 0.22)], color="muted", width=style.CONSTR)
    c.label((0.5 * BL, w + 0.15), "L", pos="above", gap=1)
    # the ruler across the board
    c.path([(X0, -w - 0.1), (X0 + 0.03, -w - 0.1), (X0 + 0.03, w + 0.06), (X0, w + 0.06)], color="ink",
           width=style.CTRL, closed=True, fill=tint("muted", 0.4))
    c.text((X0 - 0.02, -w - 0.12), "ruler", pos="left")
    # the two cans against the uphill side of the ruler: the full can (tinted) and the empty can (white)
    dc, lc = 0.2, 0.26        # the diameter along the board, the length across it
    for y, fill in ((0.17, tint("accent", 0.75)), (-0.17, "white")):
        c.path([(X0 - dc, y - lc / 2), (X0, y - lc / 2), (X0, y + lc / 2), (X0 - dc, y + lc / 2)], color="ink",
               width=style.CURVE, closed=True, fill=fill)
    # the finish tape and the cushion
    xf = X0 + RUN
    c.path([(xf, -w), (xf, w)], color="ink", width=3.0)
    c.text((xf + 0.04, -w - 0.03), "finish tape", pos="below right")
    c.rounded_rect(BL + 0.12, -0.3, BL + 0.42, 0.3, 0.06, color="ink", width=style.CTRL, fill=tint("accent", 0.85))
    # the phone on a high stand, beside the board, opposite the middle of the run
    px, py = X0 + 0.5 * RUN, -1.4
    c.path([(px - 0.3, py - 0.14), (px + 0.3, py - 0.14), (px + 0.3, py + 0.02), (px - 0.3, py + 0.02)],
           color="ink", width=style.CTRL, closed=True, fill=tint("muted", 0.6))
    c.rounded_rect(px - 0.12, py + 0.02, px + 0.12, py + 0.1, 0.02, color="ink", width=style.CTRL, fill="ink")
    for q in ((X0 + 0.015, -w - 0.1), (xf, -w)):
        c.path([(px, py + 0.1), q], color="muted", width=style.CONSTR, dash="dashed")
    c.text((px + 0.32, py - 0.06), "phone", pos="right")
    c.view(-0.75, 3.85, -1.65, 0.85)


@figure("s15-11-lab-setup", size=(4.7, 2.3), panels=2, alt=ALT)
def lab_setup(a, b):
    a.caption = "side view"
    side(a)
    b.caption = "from above"
    above(b)
