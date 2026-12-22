"""A1, Chapter 6, fig:dst-exr-sun-limit (exr:dst-sun-limit). The apparent magnitude in V that the Sun would have at
a distance d, m_V = M_V,sun + 5 log10(d / 10 pc) with M_V,sun = 4.81 (ex:dst-sun-absolute), on a log scale from
0.1 pc to 1000 pc, against the limit of the eye, m_V = 6 (dashed). Two dotted lines mark the distances of
Proxima Centauri, 1.30 pc (the 10 parsec sample, Reyle et al. 2021), and of Deneb, 433 pc (Hipparcos,
van Leeuwen 2007), both from data/A1/nearby-stars; the exercise asks for the magnitudes there and for the distance
at which the line crosses the limit.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_06 as t

D_PROXIMA = t.distance(next(r for r in t.nearby() if r["name"] == "Proxima Cen")["plx_mas"])
D_DENEB = t.distance(t.hip_named("Deneb")["plx_mas"])
assert round(D_PROXIMA, 2) == 1.30 and round(D_DENEB) == 433
assert round(4.81 + t.modulus(D_PROXIMA), 2) == 0.38 and round(t.M_V_SUN + t.modulus(D_DENEB), 1) == 13.0
assert round(10 * 10 ** ((6 - t.M_V_SUN) / 5), 1) == 17.3

XR, YR = (-1.0, 3.0), (-3.0, 16.0)
BOX = (0.0, 0.0, 4.0, 2.5)

ALT = ("A graph of the apparent magnitude the Sun would have, from minus 3 to 16 with the fainter values up, against "
       "the distance on a log scale from 0.1 to 1000 parsecs. A straight rising line gives 4.81 at 10 parsecs. A "
       "dashed level line marks magnitude 6, the limit of the eye. Two dotted upright lines mark the distances of "
       "Proxima Centauri and of Deneb.")


@figure("a1-06-exr-sun-limit", size=(4.25, 2.7), aspect="auto", alt=ALT)
def sun_limit(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"d", r"m_V", "pc", "", xticks=[-1, 0, 1, 2, 3], xticklabels=["0.1", "1", "10", "100", "1000"],
           yticks=[0, 5, 10, 15], over=(0.2, 0.15))
    for dec in range(-1, 3):
        for m in range(2, 10):
            c.tick(f(dec + math.log10(m), YR[0]), (0, 1), length=1.8)
    x0 = 1 + (YR[0] - t.M_V_SUN) / 5                       # where the line leaves the bottom of the frame
    c.curve(f.pts((x0, XR[1]), [t.M_V_SUN + t.modulus(10 ** x) for x in (x0, XR[1])]))
    c.path([f(XR[0], 6), f(XR[1], 6)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(XR[1], 6), "limit of the eye", pos="below left", gap=2, size="footnotesize", color="muted")
    for d, words in ((D_PROXIMA, "Proxima"), (D_DENEB, "Deneb")):
        x = math.log10(d)
        c.path([f(x, YR[0]), f(x, YR[1])], color="muted", width=style.CONSTR, dash="dotted")
        c.text(f(x, YR[1]), words, pos="above", gap=2, size="footnotesize")
