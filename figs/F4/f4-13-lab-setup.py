"""F4, Chapter 13, fig:var-lab-setup. The two tracks of the marble race, cut from cardboard, with channels of foam.

(a) From the front, in metres: the two profiles stand one behind the other on the table, their starts 0.50 m up.
The cycloid (accent, in front) has R = 0.207 m and phi = 3.508, goes 0.40 m down and 0.80 m along and dips 1.4 cm
below the end at 65.0 cm; the straight ramp (ink) is behind it. A ruler across the start holds a marble, a spoon at
the end stops it, and the phone lies on the table halfway along.
(b) A cut through a channel, in mm: half a tube of foam with a bore of 22 mm and a wall of 9 mm on the edge of the
cardboard, and a marble 16 mm across that touches it along the bottom.
"""

import math

import numpy as np
from _f4_13 import cycloid
from _f4_13b import DL, HL, PHI, RL

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TOP, END_X = 0.50, 0.88
BORE, WALL, BALL = 11.0, 9.0, 8.0
PHONE = (DL ** 2 + (TOP - HL) ** 2 - TOP ** 2) / (2 * DL)
assert round(PHONE, 3) == 0.250
assert round(RL, 3) == 0.207 and round(2 * RL - HL, 3) == 0.014 and round(math.pi * RL, 3) == 0.650

ALT = ("(a) Two pieces of cardboard stand on a table, one behind the other, seen from the front. The top edge of "
       "the front piece is the cycloid: it starts straight down from a point 50 centimetres up, dips a little below "
       "the end and rises to it, 40 centimetres lower and 80 centimetres along. The top edge of the piece behind is "
       "a straight ramp between the same points. A ruler lies across the start with a marble on it, a spoon "
       "stands at the end, and a phone lies on the table as far from the start as from the end, a little before "
       "halfway. (b) A cut through a track: half a foam tube, open upward, sits on the edge of the "
       "cardboard, and a marble lies in it, touching the bottom.")


@figure("f4-13-lab-setup", size=(FULL, 2.5), panels=2, ratios=(2.2, 0.9), share=False, alt=ALT)
def setup(a, b):
    a.path([(-0.2, 0), (1.05, 0)], color="ink", width=style.CTRL)
    a.path([(0, TOP), (DL, TOP - HL), (END_X, TOP - HL), (END_X, 0), (0, 0)], color="ink", width=style.CONSTR,
           closed=True, fill=tint("ink", 0.85))
    cx, cy = cycloid(PHI * np.linspace(0, 1, 300) ** 1.5, RL)
    prof = np.stack([cx, TOP - cy], axis=1)
    a.path(np.vstack([prof, [(END_X, TOP - HL), (END_X, 0), (0, 0)]]), color="accent", width=style.CONSTR,
           closed=True, fill=tint("accent", 0.8))
    a.path([(0, TOP), (DL, TOP - HL)], color="ink", width=style.CURVE)
    a.path(prof, color="accent", width=style.CURVE)
    a.path([(-0.14, TOP + 0.004), (0.05, TOP + 0.004), (0.05, TOP + 0.018), (-0.14, TOP + 0.018)], color="ink",
           width=style.CONSTR, closed=True, fill=tint("ink", 0.5))
    a.point((0.0, TOP + 0.03), r=2.6)
    a.label((-0.14, TOP + 0.011), "ruler", math=False, pos="left", size="small", gap=3)
    a.path([(DL + 0.012, TOP - HL - 0.005), (DL + 0.012, TOP - HL + 0.06)], color="ink", width=2.4)
    a.label((DL + 0.012, TOP - HL + 0.06), "spoon", math=False, pos="above right", size="small", gap=2)
    a.path([(PHONE - 0.06, 0.0), (PHONE + 0.06, 0.0), (PHONE + 0.06, -0.014), (PHONE - 0.06, -0.014)], color="ink",
           width=style.CONSTR, closed=True, fill=tint("ink", 0.3))
    a.label((PHONE, -0.014), "phone", math=False, pos="below", size="small", gap=3)
    a.label((0.47, TOP - 0.235), "ramp", math=False, pos="above right", size="small", gap=3)
    a.label((0.22, 0.09), "cycloid", math=False, pos="center", size="small", color="accent")
    ph.dimension(a, (0, TOP + 0.09), (DL, TOP + 0.09), "80\\,\\mathrm{cm}", offset=0.0)
    ph.dimension(a, (0.98, TOP - HL), (0.98, TOP), "40\\,\\mathrm{cm}", offset=0.0)
    a.caption = "two profiles from the front"

    t = np.radians(np.linspace(180, 360, 90))
    outer = np.stack([(BORE + WALL) * np.cos(t), (BORE + WALL) * np.sin(t)], axis=1)
    inner = np.stack([BORE * np.cos(t[::-1]), BORE * np.sin(t[::-1])], axis=1)
    b.path(np.vstack([outer, inner]), color="ink", width=style.CTRL, closed=True, fill=tint("muted", 0.75))
    b.path([(-1.5, -BORE - WALL + 1), (1.5, -BORE - WALL + 1), (1.5, -BORE - WALL - 16), (-1.5, -BORE - WALL - 16)],
           color="ink", width=style.CONSTR, closed=True, fill=tint("ink", 0.85))
    b.circle((0, -BORE + BALL), BALL, color="ink", width=style.CTRL, fill=tint("ink", 0.6))
    b.point((0, -BORE), r=1.6)
    ph.dimension(b, (-BALL, 9), (BALL, 9), "16\\,\\mathrm{mm}", offset=0.0)
    ph.dimension(b, (-BORE, 17), (BORE, 17), "22\\,\\mathrm{mm}", offset=0.0)
    b.label((BORE + WALL, -6), "foam", math=False, pos="right", size="small", gap=3)
    b.caption = "a channel, cut across"
