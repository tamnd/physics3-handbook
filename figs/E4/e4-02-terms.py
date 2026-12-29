"""E4, Chapter 2, fig:mpl-terms. Three charges on a line and the terms of their potential.

Charges q, q and -2q at z = d, 0 and -d, with q = 1 nC and d = 1 cm; p = 3qd and Q_zz = -2qd^2 about the middle
charge. (a) The equipotentials in a plane through the axis, inside r = 5d (the circle, grey), at V = +-25, 50, 100,
200, 400 and 800 V: positive values in ink, negative values dashed. (b) The potential on the circle r = 5d against
theta from the +z axis: the exact sum of the three point potentials (accent), the dipole term
k p cos(theta)/r^2 (dashed), and the dipole and quadrupole terms together, plus k Q_zz P2(cos theta)/(2 r^3) (ink).
Asserted, as in ex:mpl-line: exact 104.85 V above, -119.83 V below, 3.49 V to the side; dipole 107.85 V; dipole and
quadrupole 100.66 V, -115.04 V and 3.60 V.
"""

import math

from _e4_02 import K, keep
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, D = 1e-9, 0.01
CH = [(Q, D), (Q, 0.0), (-2 * Q, -D)]
R = 5 * D
P = 3 * Q * D
QZZ = sum(2 * q * z * z for q, z in CH)
assert abs(QZZ + 2 * Q * D * D) < 1e-25


def exact(th):
    x, z = R * math.sin(th), R * math.cos(th)
    return sum(K * q / math.hypot(x, z - z0) for q, z0 in CH)


def dip(th):
    return K * P * math.cos(th) / R ** 2


def quad(th):
    c = math.cos(th)
    return K * QZZ / 2 * (3 * c * c - 1) / 2 / R ** 3


assert abs(exact(0) - 104.85) < 0.01 and abs(exact(math.pi) + 119.83) < 0.01
assert abs(exact(math.pi / 2) - 3.49) < 0.01 and abs(dip(0) - 107.85) < 0.01
assert abs(dip(0) + quad(0) - 100.66) < 0.01 and abs(dip(math.pi) + quad(math.pi) + 115.04) < 0.01
assert abs(quad(math.pi / 2) - 3.60) < 0.01

LEVELS = [25, 50, 100, 200, 400, 800]


def v(x, z):
    """The potential in volts at (x, z) in units of d."""
    out = 0.0
    for q, z0 in CH:
        r = math.hypot(x, z - z0 / D) * D
        if r < 1e-9:
            return math.inf
        out += K * q / r
    return out


ALT = ("(a) A vertical line of three charges, plus at the top and in the middle and a larger minus at the bottom, "
       "inside a grey circle five times their spacing in radius. Solid ink equipotentials close round the top two "
       "charges and dashed ones round the bottom charge. (b) A graph of the potential on the circle against the "
       "angle from 0 to 180 degrees: it falls from about 105 volts to about -120 volts. The exact curve in accent, "
       "the dipole term dashed, a cosine from 108 to -108, and the dipole and quadrupole terms in ink, close to the "
       "exact curve.")


@figure("e4-02-terms", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.45), share=False, alt=ALT)
def terms(a, b):
    box = (-5.2, 5.2, -5.2, 5.2)
    a.view(*box)
    inside = lambda x, z: x * x + z * z < 25.0
    for lev in LEVELS:
        for sgn, dash in ((1, "solid"), (-1, "dashed")):
            for p in keep(ph.contour(v, box, sgn * lev, n=220), inside):
                a.path(p, color="ink", width=style.CTRL, dash=dash)
    a.circle((0, 0), 5.0, color="muted", width=style.VECTOR)
    for q, z0 in CH:
        ph.charge(a, (0, z0 / D), q, r=0.32)
    a.label((0.3, -1.0), "-2q", pos="right", size="footnotesize", halo=True)
    a.label((0.3, 1.0), "q", pos="right", size="footnotesize", halo=True)
    a.label((0.3, 0.0), "q", pos="right", size="footnotesize", halo=True)
    a.label((0, 5.0), "r = 5d", pos="above", color="muted", size="footnotesize")
    a.caption = "equipotentials"

    f = ph.Frame(b, (0, 180), (-130, 130), box=(0, -2.6, 6.0, 2.6))
    f.axes("\\theta", "V", "°", "V", xticks=[0, 45, 90, 135, 180], yticks=[-100, -50, 0, 50, 100], xat=-130,
           over=0.25)
    b.segment(f(0, 0), f(180, 0), color="muted", width=style.CONSTR)
    rad = math.radians
    f.curve(lambda t: dip(rad(t)), 0, 180, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda t: dip(rad(t)) + quad(rad(t)), 0, 180, color="ink", width=style.VECTOR)
    f.curve(lambda t: exact(rad(t)), 0, 180, color="accent", width=style.CURVE)
    for i, (words, color, dash) in enumerate((("exact", "accent", "solid"), ("dipole", "ink", "dashed"),
                                             ("dipole and quadrupole", "ink", "solid"))):
        y = 118 - 24 * i
        b.segment(f(100, y), f(118, y), color=color, width=style.VECTOR, dash=dash)
        b.text(f(120, y), words, pos="right", size="footnotesize")
    b.caption = "on the circle $r = 5d$"
