"""S15, Chapter 2, fig:wrk-ramps (ex:wrk-ramps), the still of the moving figure wrk-ramps at h = 0.80 m: the bag of
12 kg (LIFT_M of _s15_02a.py, F_g = m g = 117.72 N, LIFT_F) pushed at a steady speed up smooth ramps of height
0.80 m (RAMP_H) at 15, 30 and 60 degrees, and lifted straight up beside the table (RAMP_ANGLES). As in
interactive/wrk-ramps/figure.js, drawn in metres (its 80 px per metre): each ramp and its table are one wedge whose top
meets the left edge of the table top, 0.375 m wide, with h marked right of the table; the 15 degree ramp on the top
row, the 30 and 60 degree ramps and the lift on the bottom row. The bag is a box 0.25 m by 0.175 m (not to scale)
with the middle of its base max(L/2, 0.125 m) up the ramp from the foot; the push m g sin(alpha) (30.47, 58.86,
101.95 and 117.72 N, ramp() of _s15_02a.py) is a solid arrow up the ramp from the middle of the front face of the
bag, 0.004375 m for each newton (0.35 px per newton), so it is drawn to scale. No weight arrow is drawn; the mass and
the weight are written in the top left corner.
"""

import numpy as np
from _s15_02a import LIFT_F, LIFT_M, RAMP_ANGLES, RAMP_H, ramp
from _s15_02b import angle_mark, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

KF = 0.35 / 80                      # metres of the drawing for each newton
TW, BW, BH, HX = 0.375, 0.25, 0.175, 0.175   # the table top, the bag, and the measure of h right of the table (m)
GAP, LBL, Y1 = 0.3, 0.4, 1.3        # the gap between drawings, the room for the label of h, the top floor (m)


def run(a):
    """The run of the ramp at the angle a (m)."""
    return ramp(a)[1] * np.cos(np.radians(a))


# the left edge of the table top of each drawing and its floor: 30, 60 and 90 degrees from the left on the bottom
# row, 15 degrees on the top row, ending where the bottom row ends
PLACE = {30.0: (run(30.0), 0.0)}
PLACE[60.0] = (PLACE[30.0][0] + TW + HX + LBL + GAP + run(60.0), 0.0)
PLACE[90.0] = (PLACE[60.0][0] + TW + HX + LBL + GAP + BH + 0.6, 0.0)
W = PLACE[90.0][0] + TW + HX + LBL
PLACE[15.0] = (W - LBL - HX - TW, Y1)
MARK = {   # the arc of each angle (points) and the distance of its label from the foot (m)
    15.0: (44, 1.05), 30.0: (24, 0.6), 60.0: (12, 0.42)}

ALT = ("Four drawings of a bag pushed up to a table top 0.80 m high, each marked 0.80 m by a measure right of the "
       "table. At the top a long gentle ramp at 15 degrees, with the bag half way up it and a very short arrow up "
       "the ramp from its front face, marked 30.47 N. Below, a ramp at 30 degrees with an arrow marked 58.86 N, a "
       "steep ramp at 60 degrees with a longer arrow marked 101.95 N, and a table with the bag against its side and "
       "an arrow straight up, marked 117.72 N. At the top left: m equals 12 kg, F g equals 117.72 N.")


def unit_ramp(c, a, px, y0):
    """The wedge, the measure of h, the bag and the push for the angle a, with the top of the ramp at (px, y0 + h)."""
    push, length, _ = ramp(a)
    h, pr = RAMP_H, px + TW
    foot = np.array([px - length * np.cos(np.radians(a)), y0])
    c.path([tuple(foot), (pr, y0), (pr, y0 + h), (px, y0 + h)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!20")
    ph.dimension(c, (pr, y0), (pr, y0 + h), rf"{RAMP_H:.2f}\,\mathrm{{m}}", offset=-HX)
    u, n = unit(a), unit(a + 90)
    s = max(length / 2, BW / 2)
    ph.block(c, foot + s * u + BH / 2 * n, BW, BH, angle=a)
    p = foot + (s + BW / 2) * u + BH / 2 * n
    ph.force(c, p, KF * push * u, kind="push")
    # a short push has its label above its head, clear of the bag; a long one beside its middle
    at, pos = (1.0, a + 75) if a < 45 else (0.5, a + 90)
    c.label(tuple(p + at * KF * push * u), rf"{push:.2f}\,\mathrm{{N}}", pos=pos, gap=4)
    if a < 90:
        r, at = MARK[a]
        angle_mark(c, foot, foot + (1.0, 0.0), foot + u, rf"{a:.0f}^\circ", r=r, at=at)


@figure("s15-02-ramps", size=(5.25, 2.3), alt=ALT)
def ramps(c):
    for y in (0.0, Y1):
        ph.ground(c, -0.1, W + 0.1, y, depth=0.06, gap=0.12)
    for a in RAMP_ANGLES:
        unit_ramp(c, a, *PLACE[a])
    c.label((-0.05, Y1 + RAMP_H + 0.1), rf"m = {LIFT_M:.0f}\,\mathrm{{kg}},\ F_g = {LIFT_F:.2f}\,\mathrm{{N}}",
            pos="right", gap=0)
