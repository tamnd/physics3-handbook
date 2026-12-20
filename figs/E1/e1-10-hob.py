"""E1, Chapter 10, fig:far-hob. Two uses of eddy currents: an induction hob and a metal detector; side cuts, not to
scale.

Both panels show one moment of an alternating current, a moment when the current in the coil grows. The B lines are
computed: they are curves of constant flux function Psi = 2 pi rho A_phi of circular loops (loop_flux of _e1_10), and
each arrowhead follows B_axial = dPsi/drho / (2 pi rho), B_rho = -dPsi/dz / (2 pi rho). A loop of positive current
has its field up at its centre, so in a side cut its wire comes out of the page (dot) on the left and goes into the
page (cross) on the right.

(a) The flat coil under the glass is four turns of radius 0.3 to 0.9, drawn as their cross-sections. The B lines go
up through the base of the pan and come back down outside the coil. The flux up through the base grows, so the eddy
currents in the base go the other way round: crosses on the left, dots on the right.

(b) The head of the detector has a sending coil and a receiving coil side by side. The solid lines are the field of
the sending coil; one of them passes the coin. The flux of that field through the coin grows, so the coin carries an
eddy current the other way round, and its own field (dashed) goes up through the receiving coil, where it makes an
emf.
"""

import math

import numpy as np
from _e1_10 import into_page, loop_flux, out_of_page, ring

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

NG = 200


class Field:
    """The field of coaxial loops with a vertical axis at x = cx: radii, heights and currents. Psi on the grid of
    contour for the box, and the direction of B at a point."""

    def __init__(self, cx, loops, box):
        self.cx, self.loops, self.box = cx, loops, box
        x0, x1, y0, y1 = box
        X, Y = np.meshgrid(np.linspace(x0, x1, NG + 1), np.linspace(y0, y1, NG + 1))
        self.grid = self.psi(X, Y)

    def psi(self, x, y):
        return sum(loop_flux(a, np.abs(x - self.cx), y - h, current=i) for a, h, i in self.loops)

    def at(self, x, y):
        x0, x1, y0, y1 = self.box
        return self.grid[int(round((y - y0) / (y1 - y0) * NG)), int(round((x - x0) / (x1 - x0) * NG))]

    def b(self, x, y, d=1e-4):
        rho = abs(x - self.cx)
        bz = (self.psi(self.cx + rho + d, y) - self.psi(self.cx + rho - d, y)) / (2 * d) / rho
        br = -(self.psi(x, y + d) - self.psi(x, y - d)) / (2 * d) / rho
        return np.array([math.copysign(1.0, x - self.cx) * br, bz])

    def line(self, seed):
        """The B line through the point seed: the piece of the contour Psi = Psi(seed) that passes nearest to it."""
        lines = ph.contour(self.at, self.box, float(self.psi(*seed)), n=NG)
        return min(lines, key=lambda q: np.min(np.hypot(q[:, 0] - seed[0], q[:, 1] - seed[1])))


def clip(pts, x0, x1, y0, y1):
    """The pieces of a polyline inside the box."""
    out, cur = [], []
    for p in pts:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
            cur.append(p)
        elif cur:
            out.append(np.array(cur))
            cur = []
    if cur:
        out.append(np.array(cur))
    return [q for q in out if len(q) > 1]


def heads(c, field, piece, ys):
    """Arrowheads along B where the piece crosses one of the heights ys."""
    for k in range(len(piece) - 1):
        (x0, y0), (x1, y1) = piece[k], piece[k + 1]
        for yh in ys:
            if (y0 - yh) * (y1 - yh) < 0:
                m = np.array([x0 + (x1 - x0) * (yh - y0) / (y1 - y0), yh])
                d = field.b(*m)
                d = d / np.hypot(*d)
                c.arrow(m - 0.06 * d, m + 0.06 * d, color="accent", width=style.VECTOR)


def draw_lines(c, field, seeds, clipbox, ys, dash=None):
    for s in seeds:
        line = field.line(s)
        for piece in clip(line, *clipbox):
            c.path(piece, color="accent", width=style.VECTOR, dash=dash)
            heads(c, field, piece, ys)


# ------------------------------------------------------------------------------------------ (a) the hob
RC = (0.3, 0.5, 0.7, 0.9)      # the turns of the flat coil
YC = -0.22                     # the plane of the coil
G0, G1 = -0.1, 0.0             # the glass
B0, B1 = 0.0, 0.2              # the base of the pan
PW, WT, PH = 1.3, 0.06, 1.15   # the half width of the pan, its wall, its height
BOXA = (-2.0, 2.0, -0.9, 1.7)
HOB = Field(0.0, [(a, YC, 1.0) for a in RC], BOXA)
SEEDS_A = [(s * r, YC) for r in (0.17, 0.24, 0.39) for s in (-1, 1)]      # between the axis and the turns
assert HOB.b(0.001, 0.1)[1] > 0 and HOB.b(-0.3, 0.1)[1] > 0       # B up through the middle of the base
assert HOB.b(1.4, 0.3)[1] < 0                                      # and down outside the coil

# ------------------------------------------------------------------------------------------ (b) the detector
SX, RX, HY, RH = -0.6, 0.6, 1.3, 0.42      # the sending and receiving coils: centres x, height, radius
CX, CY, RCOIN = 0.6, -0.75, 0.26           # the coin, under the receiving coil
BOXB = (-1.8, 1.9, -1.5, 2.1)
SEND = Field(SX, [(RH, HY, -1.0)], BOXB)     # at this moment its field points down at its centre
BCOIN = SEND.b(CX, CY)
assert SEND.b(SX + 0.01, 0.5)[1] < 0             # the field of the sending coil points down into the ground
COIN_SENSE = -1 if BCOIN[1] > 0 else 1     # Lenz: against the growing flux of the sending coil through the coin
COIN = Field(CX, [(RCOIN, CY, float(COIN_SENSE))], BOXB)
SEEDS_S = [(CX - 0.45, CY), (SX + 0.15, -0.3), (SX - 0.6, -0.5)]
SEEDS_C = [(RX - 0.22, HY), (RX + 0.22, HY)]

ALT = ("Two panels, side cuts. (a) A pan on the glass of an induction hob, with a flat coil under the glass. Accent "
       "lines of B rise through the base of the pan and come back down outside the coil. Eddy currents in the base "
       "go opposite to the current in the coil. (b) A metal detector with a sending and a receiving coil above the "
       "ground. Lines of the sending field reach a coin in the ground, which carries a small loop of current. The "
       "dashed field of the coin goes up through the receiving coil.")


@figure("e1-10-hob", size=(FULL, 2.4), panels=2, alt=ALT)
def hob(a, b):
    # (a) the field first, then the glass, the pan and the coil over it
    draw_lines(a, HOB, SEEDS_A, (-1.75, 1.75, -0.85, 1.65), (0.6, -0.6))
    a.polygon([(-1.8, G0), (1.8, G0), (1.8, G1), (-1.8, G1)], fill=tint("muted", 0.8), color="ink",
              width=style.CTRL)
    pan = [(-PW, PH), (-PW, B0), (PW, B0), (PW, PH), (PW - WT, PH), (PW - WT, B1), (-PW + WT, B1), (-PW + WT, PH)]
    a.polygon(pan, fill=tint("muted", 0.3), color="ink", width=style.CTRL)
    for x in (-0.95, -0.45, 0.45, 0.95):
        a.circle((x, 0.5 * (B0 + B1)), 0.065, color="white", fill="white")
        (into_page if x < 0 else out_of_page)(a, (x, 0.5 * (B0 + B1)), r=0.065, color="ink")
    for r in RC:
        out_of_page(a, (-r, YC), r=0.07, color="ink")
        into_page(a, (r, YC), r=0.07, color="ink")
    a.text((PW, PH + 0.03), "pan", pos="above", size="small")
    a.text((1.85, 0.5 * (G0 + G1)), "glass", pos="right", size="small")
    a.text((1.85, YC), "coil", pos="right", size="small")
    a.caption = "an induction hob"

    # (b) the ground and the coin
    b.region([(-1.8, -1.5), (1.9, -1.5), (1.9, 0.0), (-1.8, 0.0)], color="muted", k=0.85)
    b.segment((-1.8, 0.0), (1.9, 0.0), color="ink", width=style.CTRL)
    draw_lines(b, SEND, SEEDS_S, (-1.75, 1.85, -1.45, HY + 0.3), (0.6,))
    draw_lines(b, COIN, SEEDS_C, (-1.75, 1.85, -1.45, HY + 0.3), (0.6,), dash="dashed")
    b.polygon([(CX - 0.2, CY - 0.04), (CX + 0.2, CY - 0.04), (CX + 0.2, CY + 0.04), (CX - 0.2, CY + 0.04)],
              fill=tint("muted", 0.3), color="ink", width=style.CTRL)
    ring(b, (CX, CY), RCOIN, axis="y", tilt=0.45, sense=COIN_SENSE)
    b.text((CX + RCOIN + 0.05, CY), "metal", pos="right", size="small")
    b.text((1.85, -1.3), "ground", pos="left", size="small")
    # the head: two flat coils on a bar, and the handle
    b.segment((SX, HY), (RX, HY), color="muted", width=style.CURVE)
    b.segment((0.0, HY), (0.0, 2.0), color="muted", width=style.CURVE)
    ring(b, (SX, HY), RH, axis="y", tilt=0.22, sense=-1)
    ring(b, (RX, HY), RH, axis="y", tilt=0.22)
    b.text((SX - RH - 0.05, HY), "send", pos="left", size="small")
    b.text((RX + RH + 0.05, HY), "receive", pos="right", size="small")
    b.caption = "a metal detector"
