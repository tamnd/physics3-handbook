"""F5, Chapter 3, fig:rts-opening. The orbit of 2P/Encke with the eccentric anomaly on three dates.

The ellipse has the semi-major axis and the eccentricity of kepler.go (from the JPL Small-Body Database), with its
centre at the origin and the Sun at the focus (a e, 0). The dashed circle of radius a shares the centre. On
1 January of 2025, 2026 and 2027 the eccentric anomaly E comes from Kepler of examples/F5/roots (kepler of _f5_03):
a thin line from the centre at the angle E meets the circle at (a cos E, a sin E), and the comet is at
(a cos E, b sin E) on the ellipse, straight below or above it. The arc marks E for 2027.
"""

import math

from _f5_03 import DATES, ENCKE_A, ENCKE_E, kepler, mean_anomaly

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, E = ENCKE_A, ENCKE_E
B = A * math.sqrt(1 - E * E)
ANOM = [kepler(mean_anomaly(jd), E)[0] for _, jd in DATES]
assert [round(math.degrees(x) % 360, 2) for x in ANOM] == [152.56, 212.80, 311.81]

ALT = ("An ellipse, long from left to right, inside a dashed circle with the same centre, whose radius is the half "
       "length of the ellipse. A thin horizontal line through the centre is the long axis. A dot on the axis near "
       "the right end of the ellipse is labelled Sun. Three thin lines run from the centre to the circle: up and to "
       "the left, down and to the left, and down and to the right. From the end of each a short dashed vertical line "
       "runs to a dot on the ellipse, labelled 2025, 2026 and 2027. An arc at the centre between the long axis and "
       "the line for 2027 is labelled E.")


@figure("f5-03-opening", size=(FULL, 2.9), aspect="equal", alt=ALT)
def opening(c):
    c.segment((-A - 0.2, 0), (A + 0.2, 0), color="ink", width=style.CONSTR)
    c.circle((0, 0), A, color="ink", width=style.CONSTR, dash="dashed")
    ph.ellipse(c, (0, 0), A, B, color="accent", width=style.CURVE)
    c.point((0, 0), r=1.2)
    c.point((A * E, 0), r=3.2, color="accent")
    c.text((A * E, 0), "Sun", pos="below left")
    for (year, _), x, pos in zip(DATES, ANOM, ["right", "right", "right"]):
        q = (A * math.cos(x), A * math.sin(x))
        p = (A * math.cos(x), B * math.sin(x))
        c.segment((0, 0), q, color="ink", width=style.CONSTR)
        c.segment(q, p, color="ink", width=style.CTRL, dash="dashed")
        c.point(q, r=1.4, hollow=True)
        c.point(p, r=2.2)
        c.label(p, f"{year}", pos=pos)
    d = math.degrees(ANOM[2])
    c.arc((0, 0), 0.55, d, 0, color="ink", width=style.CTRL)
    c.label((0.85 * math.cos(math.radians(d / 2)), 0.85 * math.sin(math.radians(d / 2))), "E", pos="center")
