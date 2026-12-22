"""E3, Chapter 1, fig:lit-romer. Rømer's geometry: the Sun, the orbit of the Earth, Jupiter and Io.

Circular orbits, drawn to scale in au: the Earth at 1 au and Jupiter at 5.203 au. Io goes round Jupiter every 1.769 d
and is eclipsed each time it enters Jupiter's shadow, which points away from the Sun. Seen from E1, with Jupiter opposite
the Sun, the Earth is 4.203 au from Jupiter; seen from E2, half a year later, 6.203 au. The extra 2 au take light
2 x 499.0 s = 16.6 min (asserted in _e3_01). (Near E2 Jupiter is close to the Sun in the sky, and the eclipses are
timed some weeks before or after.) The size of Jupiter and of the orbit of Io are not to scale.
"""

from _e3_01 import AU, C, R_J
from phb.figlib import FULL, figure, style

assert round(AU / C, 1) == 499.0

ALT = ("The Sun at the centre, the circular orbit of the Earth around it, and Jupiter far to the right, with the small "
       "orbit of its moon Io and Jupiter's shadow pointing away from the Sun. The Earth is drawn at two places: E1 on "
       "the side near Jupiter, 4.2 au from it, and E2 on the far side, 6.2 au from it. Dashed lines join each place to "
       "Jupiter. The difference of 2 au, the width of the Earth's orbit, is marked.")


@figure("e3-01-romer", size=(FULL, 1.8), alt=ALT)
def romer(c):
    c.view(-1.5, 6.3, -1.25, 1.25)
    c.circle((0.0, 0.0), 1.0, color="muted", width=style.CONSTR)
    c.circle((0.0, 0.0), 0.13, color="accent", fill="accent")
    c.text((0.0, 0.13), "Sun", pos="above")
    c.arc((0.0, 0.0), R_J, -12, 12, color="muted", width=style.CONSTR)
    c.circle((R_J, 0.0), 0.11, color="ink", fill="light")
    c.circle((R_J, 0.0), 0.32, color="muted", width=style.CONSTR, dash="dashed")
    c.region([(R_J, 0.11), (R_J + 0.9, 0.09), (R_J + 0.9, -0.09), (R_J, -0.11)], color="muted", k=0.5)
    c.point((R_J + 0.32, 0.0), r=1.6)
    c.text((R_J - 0.12, 0.34), "Jupiter and Io", pos="above left")
    c.text((R_J + 0.85, -0.09), "shadow", pos="below")
    for x, name in ((1.0, "E1"), (-1.0, "E2")):
        c.point((x, 0.0), name, pos="above left" if x > 0 else "above left")
    c.segment((1.0, -0.55), (R_J - 0.15, -0.55), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((-1.0, -0.95), (R_J - 0.15, -0.95), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((1.0, 0.0), (1.0, -0.55), color="muted", width=style.CONSTR)
    c.segment((-1.0, 0.0), (-1.0, -0.95), color="muted", width=style.CONSTR)
    c.label((2.6, -0.55), r"4.2\ \mathrm{au}", pos="above")
    c.label((2.6, -0.95), r"6.2\ \mathrm{au}", pos="below")
