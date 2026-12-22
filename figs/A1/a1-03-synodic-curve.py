"""A1, Chapter 3, fig:kep-synodic-curve. The synodic period T_syn of a planet against its sidereal period T_sid,
both in years, from 1/T_syn = |1 - 1/T_sid| (eq:kep-synodic-outer and eq:kep-synodic-inner), on a logarithmic
scale of T_sid. A planet close to the Earth in period has a long synodic period: the Earth takes a long time to
lap it, or to be lapped. A far planet has T_syn close to one year, and a fast inner planet has T_syn close to T_sid.

The sidereal periods are those of the helper _a1_03 (the mean J2000 orbits); the planets are drawn as dots.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

Y = p3.YEAR


def S(P):
    return 1.0 / abs(1.0 - 1.0 / P)


PL = {b: p3.P[b] / Y for b in ("Mercury", "Venus", "Mars", "Jupiter", "Saturn")}
# the numbers of the text: Venus 1.60 yr (584 d), Mars 2.14 yr (780 d), Jupiter 1.09 yr (399 d), Saturn 1.035 yr
assert abs(S(PL["Venus"]) * Y - 583.9) < 0.1 and abs(S(PL["Mars"]) * Y - 779.9) < 0.1
assert abs(S(PL["Jupiter"]) * Y - 398.9) < 0.1 and abs(S(PL["Saturn"]) * Y - 378.1) < 0.1
assert abs(S(PL["Mercury"]) * Y - 115.9) < 0.1

X0, X1 = math.log10(0.15), math.log10(40)
XT = [0.2, 0.5, 1, 2, 5, 10, 20]

ALT = ("A graph of the synodic period against the sidereal period, both in years, with the sidereal period on a "
       "logarithmic scale from 0.15 to 40 years and the synodic period from 0 to 3 years. The curve has two branches "
       "that rise steeply on either side of a dashed vertical line at a sidereal period of 1 year, the Earth. On the "
       "left, for inner planets, the synodic period grows from close to the sidereal period, with Mercury at 0.32 "
       "year and Venus at 1.60 years. On the right, for outer planets, it falls toward a dashed horizontal line at "
       "1 year, with Mars at 2.14, Jupiter at 1.09 and Saturn at 1.04 years.")


@figure("a1-03-synodic-curve", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def synodic_curve(c):
    f = ph.Frame(c, (X0, X1), (0, 3.2))
    f.axes(r"T_\mathrm{sid}", r"T_\mathrm{syn}", r"\mathrm{yr}", r"\mathrm{yr}", xticks=[math.log10(t) for t in XT],
           xticklabels=[f"{t:g}" for t in XT], yticks=[0, 1, 2, 3], over=(0.12, 0.2))
    c.path([f(0, 0), f(0, 3.2)], color="muted", width=0.5, dash="dashed")
    c.path([f(X0, 1), f(X1, 1)], color="muted", width=0.5, dash="dashed")
    for lo, hi in ((0.15, 0.76), (1.46, 40)):
        xs = np.exp(np.linspace(math.log(lo), math.log(hi), 300))
        c.curve([f(math.log10(x), S(x)) for x in xs], color="accent")
    for b, P in PL.items():
        q = f(math.log10(P), S(P))
        c.point(q, r=2.2)
        pos = {"Mercury": "below right", "Venus": "left", "Mars": "right", "Jupiter": "above",
               "Saturn": "above"}[b]
        c.text(q, b, pos=pos, gap=3)
    c.text(f(0, 3.2), "Earth", pos="above right", gap=2, color="muted")
