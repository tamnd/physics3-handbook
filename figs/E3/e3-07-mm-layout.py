"""E3, Chapter 7, fig:ifr-mm-layout. The apparatus of Michelson and Morley (1887).

(a) The plan of the stone, not to scale, drawn schematically after the plan of 1887: the light of the lamp comes in
along one diagonal and splits at the plate b near the centre. One beam goes on toward a corner, the other turns at a
right angle toward the next corner. Each beam is sent to and fro across the stone between the mirrors at its corner
and the mirrors at the opposite corner, four at each corner, the last at normal incidence so that the light goes back
along its path to b. A compensator plate (glass like b, parallel to it) sits in one beam. The telescope receives both
beams. Each mirror is turned so that it reflects the beam from the mirror before it to the mirror after it (the law
of reflection; its normal is along the difference of the two directions).

(b) The expected shift N = (L beta^2 / lambda) cos 2 phi against the angle phi of the turn, for L = 11 m,
v = 29.8 km/s, c = 2.998e8 m/s and lambda = 550 nm: the amplitude is 0.198 fringe, and the shift swings by 0.40
fringe from peak to peak, twice in each turn (asserted).
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_06 import lamp
from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

L, V, C, LAM = 11.0, 29.8e3, 2.998e8, 550e-9
BETA = V / C
AMP = L * BETA ** 2 / LAM
assert round(AMP, 3) == 0.198 and round(2 * AMP, 2) == 0.40

H = 2.0                     # the drawn half side of the stone
S = 1.9                    # how far along a diagonal the mirrors stand
PERP = [0.0, 0.18, 0.28, 0.38, 0.48, 0.58, 0.68, 0.78, 0.88]   # offsets of the mirrors across the diagonal
MS = 0.075                  # the drawn half length of a mirror


def arm(u):
    """The points of the path of one beam along the diagonal u: b, then the mirrors at the far corner and at the
    opposite corner by turns, four at each."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    n = np.array([-u[1], u[0]])
    pts = [np.zeros(2)]
    for i, p in enumerate(PERP[1:]):
        along = S if i % 2 == 0 else -S
        pts.append(along * u + p * n)
    return pts


def mirrors(c, pts):
    for i in range(1, len(pts)):
        din = pts[i] - pts[i - 1]
        din /= np.linalg.norm(din)
        if i + 1 < len(pts):
            dout = pts[i + 1] - pts[i]
            dout /= np.linalg.norm(dout)
            nrm = dout - din
        else:
            nrm = -din                         # the last mirror: the light goes straight back
        nrm /= np.linalg.norm(nrm)
        t = np.array([-nrm[1], nrm[0]])
        c.segment(pts[i] - MS * t, pts[i] + MS * t, color="ink", width=1.6)


ALT = ("Two panels. (a) A plan of the square stone of Michelson and Morley, not to scale. Light from the lamp at one "
       "corner comes in along a diagonal and splits at the plate b near the centre. The two beams go toward two "
       "neighbouring corners. Mirrors at the corners send each beam to and fro across the stone, between its corner "
       "and the opposite one, before it returns to b. A compensator plate sits in one beam. The telescope at another "
       "corner receives both beams. (b) The expected fringe shift against the angle phi of the turn, from 0 to 360 "
       "degrees. It is a cosine of 2 phi with an amplitude of 0.20 fringe, so it swings by 0.40 fringe, twice in "
       "each turn.")


@figure("e3-07-mm-layout", size=(W(1.0), 2.7), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def mm_layout(a, b):
    # ------------------------------------------------------------------------------------- (a) the plan
    sq = [(-H, -H), (H, -H), (H, H), (-H, H)]
    a.region(sq, color="muted", k=0.88)
    a.polygon(sq, color="ink", width=style.CTRL)
    u1 = np.array([1.0, 1.0]) / math.sqrt(2)          # on through b, toward the upper right
    u2 = np.array([-1.0, 1.0]) / math.sqrt(2)         # turned by b, toward the upper left
    for u in (u1, u2):
        pts = arm(u)
        a.path(pts, color="accent", width=style.CTRL)
        mirrors(a, pts)
        a.arrow(pts[0], 0.55 * pts[1], color="accent", width=style.VECTOR)
    # the plate b and the compensator plate: both upright, at 45 degrees to the beams
    for x, hl in ((0.0, 0.22), (0.32, 0.17)):
        pts = [(x - 0.035, x - hl), (x + 0.035, x - hl), (x + 0.035, x + hl), (x - 0.035, x + hl)]
        glass(a, pts, k=0.6)
        a.polygon(pts, color="ink", width=style.CTRL)
    # the lamp: in along u1 from the lower left; the telescope: out along -u2 to the lower right
    pl = -3.3 * u1
    lamp(a, pl, s=0.13, up=u1)
    a.arrow(pl + 0.2 * u1, -1.0 * u1, color="accent", width=style.VECTOR)
    a.segment(-1.0 * u1, (0, 0), color="accent", width=style.VECTOR)
    pt = -2.95 * u2
    a.arrow((0, 0), pt, color="accent", width=style.VECTOR)
    tn = np.array([-u2[1], u2[0]])
    tube = [pt + 0.09 * tn, pt - 0.55 * u2 + 0.09 * tn, pt - 0.55 * u2 - 0.09 * tn, pt - 0.09 * tn]
    a.polygon(tube, color="ink", width=style.CTRL, fill="muted!45")
    # the labels of the plates sit in the empty wedge to the right of b, with thin leader lines
    a.segment((0.05, -0.03), (0.55, -0.32), color="muted", width=style.CONSTR)
    a.label((0.55, -0.32), "b", pos="right", gap=2)
    a.segment((0.37, 0.2), (0.75, 0.2), color="muted", width=style.CONSTR)
    a.text((0.75, 0.2), "compensator", pos="right", gap=2)
    a.text(pl, "lamp", pos="left", gap=8)
    a.text(pt - 0.55 * u2, "telescope", pos="below", gap=3)
    a.text((0.0, -H), "not to scale", pos="below", gap=4)
    a.caption = "the plan of the stone"
    # ------------------------------------------------------------------------------------- (b) the expected shift
    f = ph.Frame(b, (0, 360), (-0.25, 0.25), box=(0, 0, 3.6, 2.2))
    f.axes(r"\varphi", "N", r"{}^\circ", xticks=[0, 90, 180, 270, 360], yticks=[-0.2, -0.1, 0, 0.1, 0.2],
           grid=False)
    b.segment(f(0, 0), f(360, 0), color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda p: AMP * math.cos(2 * math.radians(p)), 0, 360, color="accent", width=style.CURVE, n=360)
    xr = f(360, 0)[0] + 0.35
    b.segment(f(270, -AMP), (xr + 0.1, f(270, -AMP)[1]), color="muted", width=style.CONSTR, dash="dotted")
    b.segment(f(360, AMP), (xr + 0.1, f(360, AMP)[1]), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(b, (xr, f(0, AMP)[1]), (xr, f(0, -AMP)[1]), r"0.40")
    b.caption = "the expected shift"
