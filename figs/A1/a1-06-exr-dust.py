"""A1, Chapter 6, fig:dst-exr-dust (exr:dst-dust). The difference m_V - M_V of a star against its distance d, from
100 pc to 2000 pc on a log scale: in space with no dust, 5 log10(d / 10 pc) (eq:dst-distance-modulus; solid), and
with dust that dims the light by 1 magnitude for each kiloparsec of path, 5 log10(d / 10 pc) + d / (1 kpc)
(dashed), about the mean dimming near the plane of the Galaxy [carroll2007, Section 12.1]. A level line marks
m_V - M_V = 10; it meets the curve without dust at 1000 pc and the curve with dust at 718 pc.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_06 as t

KPC_MAG = 1.0                      # the dimming in magnitudes for each kiloparsec


def with_dust(d: float) -> float:
    return t.modulus(d) + KPC_MAG * d / 1000


def solve(target: float) -> float:
    """The distance in pc at which the curve with dust reaches target, by bisection between 10 pc and 10 kpc."""
    a, b = 10.0, 10000.0
    for _ in range(80):
        m = math.sqrt(a * b)
        a, b = (m, b) if with_dust(m) < target else (a, m)
    return math.sqrt(a * b)


D_DUST = solve(10.0)
assert round(D_DUST) == 718 and round(t.modulus(1000), 6) == 10

XR, YR = (2.0, math.log10(2000)), (4.0, 14.0)
BOX = (0.0, 0.0, 4.0, 2.5)

ALT = ("A graph of apparent minus absolute magnitude, from 4 to 14, against distance on a log scale from 100 to 2000 "
       "parsecs. A solid line, space with no dust, rises from 5 at 100 parsecs to 11.5 at 2000 parsecs. A dashed "
       "curve, dust that dims by 1 magnitude per kiloparsec, starts a little above it and bends further up. A level "
       "line at 10 meets the dashed curve at 718 parsecs and the solid line at 1000 parsecs; dotted lines drop from "
       "the two crossings to the distance axis.")


@figure("a1-06-exr-dust", size=(4.25, 2.7), aspect="auto", alt=ALT)
def dust(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"d", r"m_V - M_V", "pc", "mag", xticks=[2, math.log10(500), 3],
           xticklabels=["100", "500", "1000"], yticks=[4, 6, 8, 10, 12, 14], over=(0.2, 0.15))
    for m in range(2, 10):
        c.tick(f(2 + math.log10(m), YR[0]), (0, 1), length=1.8)
    c.tick(f(math.log10(2000), YR[0]), (0, 1), length=1.8)
    xs = [XR[0] + (XR[1] - XR[0]) * i / 120 for i in range(121)]
    c.path(f.pts(xs, [t.modulus(10 ** x) for x in xs]), color="series1", width=style.CURVE)
    c.path(f.pts(xs, [with_dust(10 ** x) for x in xs]), color="series2", width=style.CURVE, dash="dashed")
    c.path([f(XR[0], 10), f(XR[1], 10)], color="muted", width=style.CTRL)
    for d in (D_DUST, 1000.0):
        c.path([f(math.log10(d), 10), f(math.log10(d), YR[0])], color="muted", width=style.CONSTR, dash="dotted")
        c.point(f(math.log10(d), 10), color="ink", r=1.7)
    c.text(f(math.log10(1700), t.modulus(1700)), "no dust", pos="below right", gap=3, size="footnotesize")
    c.text(f(math.log10(1150), with_dust(1150)), "1 mag per kpc", pos="above left", gap=4, size="footnotesize",
           halo=True)
