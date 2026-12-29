"""E4, Chapter 2, fig:mpl-opening. The field of one disc magnet and of an opposite pair, against the distance.

One disc, 10 mm across and 3 mm thick, of remanence 1.3 T, has m = 0.24375 A m^2 (_e4_02.M). On the table, in the
plane of its middle, the vertical field of its dipole is (mu0/4 pi) m / r^3: 195 uT at 5 cm, 24.4 uT at 10 cm and
7.22 uT at 15 cm. The pair is a disc north up at -s/2 and one south up at +s/2, s = 1 cm, so that the edges touch;
along the line through the centres its field is the exact sum of the two dipole fields,
(mu0/4 pi) m (1/(r - s/2)^3 - 1/(r + s/2)^3): 7.37 uT at 10 cm and 1.45 uT at 15 cm, a fifth (0.201) of one disc.
The two are equal at r = 3.25 cm; closer in the pair is larger.

Log scales: x = log10(r / 1 cm) from 1.5 cm to 25 cm, y = log10(B / 1 uT) from 0.25 uT to 28 mT. The curves are the
formulas; the dots are the values at 2, 3, 4, 5, 7, 10, 15 and 20 cm rounded to 0.01 uT as a phone shows them.
The triangles are guides of slope -3 and -4 in these log units. The inset draws the pair and the phone from the side to
scale (1 cm = 0.62 units of the drawing): discs 10 mm by 3 mm with their centres 1 cm apart, the phone 8 mm thick.
"""

import math

from _e4_02 import M, one, pair, phone
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = 0.01
RS = [0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.15, 0.20]

assert abs(M - 0.24375) < 1e-4
assert abs(phone(one(0.05)) - 195.0) < 0.1 and abs(phone(one(0.10)) - 24.4) < 0.05 and round(phone(one(0.15))) == 7
assert abs(phone(pair(0.10)) - 7.4) < 0.05 and abs(phone(pair(0.15)) - 1.5) < 0.06
assert abs(pair(0.15) / one(0.15) - 0.2) < 0.005


def crossing():
    lo, hi = 0.011, 0.1
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pair(mid) > one(mid) else (lo, mid)
    return lo


RX = crossing()
assert abs(RX - 0.0325) < 0.0005
# the slopes of the two curves in log units, far out
slope1 = math.log10(one(0.2) / one(0.1)) / math.log10(2)
slope2 = math.log10(pair(0.2) / pair(0.1)) / math.log10(2)
assert abs(slope1 + 3) < 1e-9 and abs(slope2 + 4) < 0.05

XR = (math.log10(1.5), math.log10(25.0))
YR = (math.log10(0.25), math.log10(2.8e4))
BOX = (0.0, 0.0, 5.3, 3.4)


def lx(r):
    return math.log10(r * 100)


def ly(b):
    return math.log10(b * 1e6)


def guide(c, f, x1, y1, dx, slope, color, label, below):
    """A slope triangle: the hypotenuse from (x1, y1) down to (x1 + dx, y1 + slope dx), in log units."""
    y2 = y1 + slope * dx
    corner = (x1, y2) if below else (x1 + dx, y1)
    c.path([f(x1, y1), f(x1 + dx, y2), f(*corner)], color=color, width=style.CTRL, closed=True)
    if below:
        c.label(f(x1, (y1 + y2) / 2), label, pos="left", color=color, size="footnotesize")
    else:
        c.label(f(x1 + dx, (y1 + y2) / 2), label, pos="right", color=color, size="footnotesize")


ALT = ("A graph on log scales of the vertical field, from 1 to 10000 microtesla, against the distance from the middle, "
       "from 2 to 20 centimetres. A dark line for one disc magnet falls with the slope -3, and an accent line for the "
       "pair of opposite discs falls with the slope -4; small triangles mark the two slopes. The accent line is above "
       "the dark one closer than 3.2 centimetres and below it farther out, a fifth of it at 15 centimetres. Dots on "
       "each line mark the values a phone would show. An inset on the right shows the two discs from the side, 10 "
       "millimetres across and 3 millimetres thick, touching, one with its north pole up and one with its south pole "
       "up, and the flat phone on the table at the distance r from the middle.")


@figure("e4-02-opening", size=(FULL, 2.25), alt=ALT)
def opening(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    rt = [2, 3, 5, 10, 15, 20]
    f.axes("r", "\\lvert B_z\\rvert", "cm", "µT", xticks=[math.log10(r) for r in rt],
           xticklabels=[str(r) for r in rt], yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "100", "10^3", "10^4"], over=0.2)
    lo, hi = 0.015, 0.21
    f.curve(lambda x: ly(one(10 ** x / 100)), lx(lo), lx(hi), color="ink", width=style.CURVE)
    f.curve(lambda x: ly(pair(10 ** x / 100)), lx(lo), lx(hi), color="accent", width=style.CURVE)
    for r in RS:
        f.point(lx(r), math.log10(phone(one(r))), color="ink", r=1.9)
        f.point(lx(r), math.log10(phone(pair(r))), color="accent", r=1.9)
    c.text(f(lx(hi), ly(one(hi))), "one disc", pos="right", size="footnotesize")
    c.text(f(lx(hi), ly(pair(hi))), "pair", pos="above right", color="accent", size="footnotesize")
    # slope guides, in decades
    guide(c, f, 0.86, ly(one(0.0724)) + 0.45, 0.28, -3, "ink", "\\text{slope}\\ {-3}", False)
    guide(c, f, 0.86, ly(pair(0.0724)) - 0.45, 0.28, -4, "accent", "\\text{slope}\\ {-4}", True)
    # where the two are equal
    xc, yc = lx(RX), ly(one(RX))
    c.segment(f(xc, YR[0]), f(xc, yc), color="muted", width=style.CTRL, dash="dashed")
    c.point(f(xc, yc), color="ink", hollow=True, r=2.4)
    c.label(f(xc, yc), "3.2\\ \\mathrm{cm}", pos="above right", size="footnotesize")

    # the inset: the pair and the phone from the side, to scale
    k = 0.62                       # units of the drawing per centimetre
    ox, oy = 7.4, 1.25             # the middle of the pair on the table
    def p(xcm, ycm):
        return (ox + k * xcm, oy + k * ycm)
    c.rounded_rect(*p(-1.75, -1.25), *p(4.45, 2.15), 0.1, color="light", width=style.GRID)
    c.segment(p(-1.6, 0), p(4.3, 0), color="ink", width=style.VECTOR)
    for i in range(12):
        x = -1.25 + 0.5 * i
        c.segment(p(x, 0), p(x - 0.25, -0.25), color="muted", width=style.CONSTR)
    for xc_, up in ((-0.5, True), (0.5, False)):
        c.polygon([p(xc_ - 0.5, 0), p(xc_ + 0.5, 0), p(xc_ + 0.5, 0.3), p(xc_ - 0.5, 0.3)],
                  fill=tint("ink", 0.55), color="ink", width=style.VECTOR)
        a, b = (0.45, 1.3) if up else (1.3, 0.45)
        c.arrow(p(xc_, a), p(xc_, b), color="accent", width=style.VECTOR)
        c.label(p(xc_, 1.3), "N" if up else "S", pos="above", math=False, size="footnotesize")
    # the phone: 8 mm thick, from 2.2 cm on, broken off at the right
    x0, x1, h = 2.2, 4.3, 0.8
    c.path([p(x1, 0.02), p(x0 + 0.15, 0.02), p(x0, 0.17), p(x0, h - 0.15), p(x0 + 0.15, h), p(x1, h)],
           color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.text(p(3.3, h), "phone", pos="above", size="footnotesize")
    c.point(p(2.8, 0.15), color="ink", r=1.5)
    c.arrow(p(0, -0.65), p(2.8, -0.65), color="ink", width=style.CTRL, both=True)
    c.label(p(1.4, -0.65), "r", pos="below", size="footnotesize")
    c.segment(p(0, -0.4), p(0, -0.85), color="muted", width=style.CONSTR)
    c.segment(p(2.8, 0.1), p(2.8, -0.85), color="muted", width=style.CONSTR, dash="dashed")
