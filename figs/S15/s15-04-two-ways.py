"""S15, Chapter 4, fig:cen-two-ways (ex:cen-two-ways). A block of 2.0 kg slides from rest down a ramp of 30 degrees,
2.0 m along the slope and 1.0 m high, with mu_k = 0.20 (TW_* of _s15_04b.py). (a) The ramp, rising to the left, with
the block on it and its free-body diagram in the colours of ph.FORCES: the weight F_g = 19.62 N from the centre, the
normal force F_N = 16.9914 N and the kinetic friction F_f,k = 3.3983 N up the slope from the bottom face; 0.05 units of
the drawing for each newton. (b) The energy bars of the block, the Earth and the ramp at the top (U_g = 19.62 J) and
at the foot (K = 12.8234 J, E_th = 6.7966 J), with the level of zero at the foot, drawn with stage_bars of
_s15_03b.py; one unit for 19.62 J.
"""

import math

from _s15_03b import stage_bars
from _s15_04b import TW_ETH, TW_F, TW_FN, TW_K, TW_M, TW_T, TW_U, G

from phb.figlib import figure, style
from phb.figlib import physics as ph

KF = 0.05                      # units of the drawing for each newton
LD = 2.6                       # the slope as drawn
XF = 2.2                       # the foot of the ramp
BW, BH = 0.42, 0.28            # the block
c30, s30 = math.cos(math.radians(TW_T)), math.sin(math.radians(TW_T))
T = (c30, -s30)                # down the slope
N = (s30, c30)                 # out of the slope
assert f"{TW_U:.1f}" == "19.6" and f"{TW_K:.1f}" == "12.8" and f"{TW_ETH:.1f}" == "6.8"

ALT = ("Two parts. (a) A ramp rises to the left at 30 degrees, marked 30 degrees at its foot. A block sits on the "
       "slope. Three solid arrows act on it: F_g straight down from its centre, F_N out of the slope at right angles "
       "to it, and a short arrow F_f,k up the slope along its bottom face. (b) Two groups of bars, K, U_g and E_th, "
       "headed top and foot. At the top U_g is 19.6 J and the other two have no bar. At the foot K is 12.8 J, U_g "
       "has no bar and E_th is 6.8 J.")


def at(p, d, n=0.0):
    """The point d down the slope from p and n out of it."""
    return (p[0] + d * T[0] + n * N[0], p[1] + d * T[1] + n * N[1])


@figure("s15-04-two-ways", size=(5.2, 2.2), panels=2, ratios=(1.25, 1), alt=ALT)
def two_ways(a, b):
    a.caption = "the forces"
    top = (XF - LD * c30, LD * s30)
    ph.ground(a, top[0] - 0.2, XF + 0.3, 0.0)
    a.path([top, (XF, 0.0), (top[0], 0.0)], color="ink", width=style.CURVE, closed=True, fill="muted!20")
    a.arc((XF, 0.0), 0.42, 150, 180, color="ink", width=style.CTRL)
    a.label((XF - 0.5, 0.1), r"30^\circ", pos="left", gap=1)
    p = at(top, 0.8)                       # the middle of the bottom face of the block
    corners = [at(p, -BW / 2), at(p, BW / 2), at(p, BW / 2, BH), at(p, -BW / 2, BH)]
    a.path(corners, color="ink", width=style.CURVE, closed=True, fill="muted")
    centre = at(p, 0.0, BH / 2)
    tip = ph.force(a, centre, (0.0, -KF * TW_M * G), kind="weight")
    a.label(((centre[0] + tip[0]) / 2, (centre[1] + tip[1]) / 2 - 0.15), "F_g", pos="right", gap=3, color="series1")
    tip = ph.force(a, at(p, 0.08), (KF * TW_FN * N[0], KF * TW_FN * N[1]), kind="normal")
    a.label(tuple(tip), "F_N", pos="above right", gap=2, color="series3")
    back = at(p, -BW / 2, 0.02)
    tip = ph.force(a, back, (-KF * TW_F * T[0], -KF * TW_F * T[1]), kind="friction")
    a.label(tuple(tip), r"F_{f,k}", pos="above", gap=6, color="series2")
    b.caption = "energy bars"
    vals = [{"Ug": r"19.6\,\mathrm{J}"}, {"K": r"12.8\,\mathrm{J}", "Eth": r"6.8\,\mathrm{J}"}]
    stage_bars(b, [0.0, 1.75], 0.0, [{"Ug": TW_U}, {"K": TW_K, "Eth": TW_ETH}], keys=("K", "Ug", "Eth"),
               scale=1 / TW_U, w=0.3, gap=0.22, values=vals, heads=("top", "foot"), head_y=-0.36)
