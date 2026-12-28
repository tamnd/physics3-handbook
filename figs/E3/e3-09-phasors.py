"""E3, Chapter 9, fig:fpi-phasors. The phasors of the beams that leave a pair of lossless mirrors with R = 0.80 and
T = 0.20, tip to tail, in units of E_0: the k-th beam (k = 0, 1, 2, ...) has the phasor T R^k e^{i k delta}, so each
is R times shorter than the one before it and turned by delta. The sum of the series is T / (1 - R e^{i delta})
(eq:fpi-sum); the irradiance is its squared length (eq:fpi-airy).

(a) delta = 0: the phasors lie in a line and the sum has the length 1 (asserted).
(b) delta = 20 degrees: the chain curls into a spiral; the sum has the length 0.541, 0.54 of the peak field, and the
    irradiance 0.293, 29 percent of the light (asserted).
(c) delta = 180 degrees: the phasors point in turn forwards and back; each is drawn a little lower than the one
    before (DY) so that all show; a dotted line drops from the point they close in on to the sum, of length
    1/9 = 0.11 (asserted), drawn below them.

NK = 80 phasors are drawn in (a) and (b) (R^80 is 2e-8 of the first); the first NHEAD have arrow heads, the rest are
one thin line. In (c) the first seven are drawn, with heads; the rest are too short to see.
The sums of the drawn chains agree with the formula to 1e-6 (asserted). The three panels share one scale.
"""

import cmath
import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style

R, T = 0.80, 0.20
NK = 80
DY = 0.035                  # (c): the drop from one phasor to the next
DY0 = 0.03                  # (a): the drop of the sum below the chain


def chain(delta_deg, n=NK):
    """The tips of the chain of phasors: z_0 = 0, z_{k+1} = z_k + T R^k e^{i k delta}."""
    x = R * cmath.exp(1j * math.radians(delta_deg))
    z = [0j]
    for k in range(n):
        z.append(z[-1] + T * x ** k)
    return z


def total(delta_deg):
    return T / (1 - R * cmath.exp(1j * math.radians(delta_deg)))


for _d, _len in ((0, 1.0), (20, 0.54), (180, 0.11)):
    assert round(abs(total(_d)), 2) == _len and abs(chain(_d)[-1] - total(_d)) < 1e-6
assert round(abs(total(20)) ** 2, 2) == 0.29 and round(abs(total(180)), 6) == round(1 / 9, 6)

NHEAD = {0: 5, 20: 7, 180: 7}

ALT = ("Three panels of arrows drawn tip to tail, in units of E 0. The first arrow has the length 0.20 and each next "
       "one is 0.8 times as long. (a) At delta = 0 all the arrows point to the right along one line, and their sum "
       "has the length 1. (b) At delta = 20 degrees each arrow is turned 20 degrees from the one before, and the "
       "chain curls up into a spiral that winds in to a point; the sum, from the start to that point, has the length "
       "0.54. (c) At delta = 180 degrees the arrows point in turn to the right and to the left, each shorter, and "
       "they close in on a point; the sum has the length 0.11.")


def pt(z):
    return np.array([z.real, z.imag])


def draw_chain(c, zs, nhead, drop=0.0, ntail=0):
    """The chain: arrows for the first nhead phasors, then thin lines. With drop > 0 the k-th phasor is drawn
    k drop lower, joined to the one before by a dotted line, and only ntail thin phasors follow the arrows."""
    if not drop:
        for k in range(nhead):
            c.arrow(pt(zs[k]), pt(zs[k + 1]), color="ink", width=style.VECTOR)
        c.path([pt(z) for z in zs[nhead:]], color="ink", width=style.CONSTR)
        return
    for k in range(nhead + ntail):
        p, q = pt(zs[k]) - (0, k * drop), pt(zs[k + 1]) - (0, k * drop)
        if k < nhead:
            c.arrow(p, q, color="ink", width=style.VECTOR)
        else:
            c.segment(p, q, color="ink", width=style.CONSTR)
        if k > 0:
            c.segment(p + (0, drop), p, color="muted", width=style.CONSTR, dash="dotted")


@figure("e3-09-phasors", size=(W(1.0), 1.85), panels=3, ratios=(1.25, 1.0, 0.55), share=True, alt=ALT)
def phasors(a, b, cc):
    # ------------------------------------------------------------------------------------- (a) delta = 0
    zs = chain(0)
    draw_chain(a, zs, NHEAD[0])
    s = pt(total(0))
    a.arrow((0.0, -DY0 - 0.06), s - (0, DY0 + 0.06), color="accent", width=style.CURVE)
    a.label((T / 2, 0.0), "T", pos="above", gap=3)
    a.label(0.5 * s - (0, DY0 + 0.06), "1", pos="below", color="accent", gap=3)
    a.point((0.0, 0.0), r=1.4)
    a.caption = r"$\delta = 0$"
    # ------------------------------------------------------------------------------------- (b) delta = 20 degrees
    zs = chain(20)
    draw_chain(b, zs, NHEAD[20])
    s = pt(total(20))
    b.arrow((0.0, 0.0), s, color="accent", width=style.CURVE)
    b.label((T / 2, 0.0), "T", pos="below", gap=3)
    b.label(0.5 * s, "0.54", pos="above left", color="accent", gap=2)
    p1 = pt(zs[1])
    b.segment(p1, p1 + (0.13, 0.0), color="muted", width=style.CTRL, dash="dashed")
    b.angle(p1, p1 + (0.13, 0.0), pt(zs[2]), r"\delta", r=16)
    b.point((0.0, 0.0), r=1.4)
    b.caption = r"$\delta = 20^\circ$"
    # ------------------------------------------------------------------------------------- (c) delta = 180 degrees
    zs = chain(180)
    draw_chain(cc, zs, NHEAD[180], drop=DY)
    s = pt(total(180))
    yb = -(NHEAD[180] + 2.5) * DY
    cc.segment((0.0, 0.0), (0.0, yb), color="muted", width=style.CONSTR, dash="dotted")
    cc.segment((s[0], -(NHEAD[180] - 0.5) * DY), (s[0], yb), color="muted", width=style.CONSTR, dash="dotted")
    cc.arrow((0.0, yb), (s[0], yb), color="accent", width=style.CURVE)
    cc.label((T / 2, 0.0), "T", pos="above", gap=3)
    cc.label((s[0], yb), "0.11", pos="right", color="accent", gap=2)
    cc.point((0.0, 0.0), r=1.4)
    cc.caption = r"$\delta = 180^\circ$"
