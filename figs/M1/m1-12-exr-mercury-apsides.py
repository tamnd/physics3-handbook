"""M1, Chapter 12, fig:exr-mercury-apsides. The orbit of Mercury with its two distances from the Sun.

The ellipse with r_p = 0.3075 au and r_a = 0.4667 au (JPL Horizons, the osculating elements of 2025 January 1), the
Sun S at a focus, the centre C, and the perihelion and aphelion distances along the major axis (@exr:mercury-apsides).
The program checks a and e against the values of Horizons, a = 0.3871 au and e = 0.2056.
"""

from _m1_12 import ellipse

from phb.figlib import HALF, figure, style

RP, RA = 0.3075, 0.4667
A, E = (RP + RA) / 2, (RA - RP) / (RA + RP)
assert abs(A - 0.3871) < 1e-4 and abs(E - 0.2056) < 1e-4

ALT = ("An ellipse that is visibly not a circle. The Sun sits on the long axis, to the right of the centre. Dashed "
       "lines along the axis mark the short distance r_p from the Sun to the right end and the long distance r_a "
       "from the Sun to the left end.")


@figure("m1-12-exr-mercury-apsides", size=(HALF, 1.9), alt=ALT)
def mercury_apsides(c):
    c.path(ellipse(A, E), color="accent", width=style.CURVE)
    c.segment((0, 0), (RP, 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (-RA, 0), color="muted", width=style.CTRL, dash="dashed")
    c.label((RP / 2, 0), "r_p", pos="below")
    c.label((-RA / 2, 0), "r_a", pos="below")
    c.point((0, 0), r=2.6, color="accent")
    c.label((0, 0), "S", pos="above")
    c.point((-A * E, 0), r=1.6, hollow=True)
    c.label((-A * E, 0), "C", pos="above")
    c.point((RP, 0), r=2.0)
    c.point((-RA, 0), r=2.0)
