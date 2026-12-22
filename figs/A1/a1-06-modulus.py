"""A1, Chapter 6, fig:dst-modulus. The distance modulus m - M = 5 log10(d / 10 pc) (eq:dst-distance-modulus)
against the distance d on a log scale, from 1 pc to 10 kpc: a straight line that rises 5 magnitudes for each factor
of 10 in distance and crosses zero at 10 pc.

On the line: Proxima Centauri (the 10 parsec sample, Reyle et al. 2021), and Sirius, Vega, Aldebaran, Betelgeuse
and Deneb (Hipparcos, van Leeuwen 2007), all from data/A1/nearby-stars. The bars span the distances for the parallax
plus and minus its standard error, 1/(parallax + error) to 1/(parallax - error); they grow with the distance, from
less than the dot for the near stars to 380 to 503 pc for Deneb.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_06 as t

PROXIMA = next(r for r in t.nearby() if r["name"] == "Proxima Cen")
STARS = [("Proxima", PROXIMA, "below right"), ("Sirius", t.hip_named("Sirius"), "below right"),
         ("Vega", t.hip_named("Vega"), "above left"), ("Aldebaran", t.hip_named("Aldebaran"), "below right"),
         ("Betelgeuse", t.hip_named("Betelgeuse"), "above left"), ("Deneb", t.hip_named("Deneb"), "below right")]
D_DENEB = t.d_range(t.hip_named("Deneb")["plx_mas"], t.hip_named("Deneb")["e_plx_mas"])
assert [round(v) for v in D_DENEB] == [433, 380, 503]
assert round(t.modulus(t.distance(PROXIMA["plx_mas"])), 2) == -4.43

XR, YR = (0.0, 4.0), (-6.5, 15.0)
BOX = (0.0, 0.0, 4.0, 2.6)

ALT = ("A graph of the distance modulus, m minus M, from minus 5 to 15 magnitudes, against the distance on a log "
       "scale from 1 parsec to 10 kiloparsecs. It is a straight line: minus 5 at 1 parsec, 0 at 10 parsecs, 5 at "
       "100 parsecs, 10 at 1 kiloparsec and 15 at 10 kiloparsecs. Six stars sit on the line: Proxima at 1.3 parsecs, "
       "Sirius at 2.6, Vega at 7.7, Aldebaran at 20, Betelgeuse at 153 and Deneb at 433. Horizontal error bars from "
       "the parallax errors are hidden by the dots for the near stars and grow for the far ones, to 380 to 503 "
       "parsecs for Deneb.")


@figure("a1-06-modulus", size=(4.25, 2.8), aspect="auto", alt=ALT)
def modulus(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"d", r"m_V - M_V", "pc", "mag", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "100", "1000", r"10^4"], yticks=[-5, 0, 5, 10, 15], over=(0.2, 0.15))
    for dec in range(4):
        for m in range(2, 10):
            c.tick(f(dec + math.log10(m), YR[0]), (0, 1), length=1.8)
    c.curve(f.pts(XR, [t.modulus(10 ** x) for x in XR]))
    for words, r, pos in STARS:
        d, near, far = t.d_range(r["plx_mas"], r["e_plx_mas"])
        y = t.modulus(d)
        p, q = f(math.log10(near), y), f(math.log10(far), y)
        if q[0] - p[0] > 0.05:
            t.bar(c, p, q, color="accent")
        c.point(f(math.log10(d), y), color="accent", r=1.9)
        c.text(f(math.log10(d), y), words, pos=pos, gap=3.5, size="footnotesize", halo=True)
