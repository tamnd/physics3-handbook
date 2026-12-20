"""M1, Chapter 12, fig:halley. The orbit of comet 1P/Halley among the orbits of the planets.

The ellipse of Halley from the elements of the JPL Small-Body Database (solution 75: e = 0.96794, q = 0.5749 au,
a = 17.93 au) drawn in its own plane with the perihelion to the right, and the orbits of the planets from the Earth
to Neptune as circles of radius a (from _m1_12_data.py) for scale, cut at the top and the bottom of the frame. The
orbit of Halley is tilted by 162 degrees to the ecliptic, so the drawing shows the sizes, not the true crossings. The
program checks q = a (1 - e).
"""

import numpy as np
from _m1_12 import ellipse
from _m1_12_data import DATA

from phb.figlib import figure, style

H = DATA["halley"]
A, E = H["a_au"], H["e"]
assert abs(A * (1 - E) - H["q_au"]) < 1e-6 and abs(A * (1 + E) - H["Q_au"]) < 1e-6
PL = DATA["planets"]

ALT = ("A long, thin ellipse that reaches from a little inside the orbit of the Earth, on the right, to beyond the "
       "orbit of Neptune, on the left. Circles for the orbits of the Earth, Mars, Jupiter, Saturn, Uranus and Neptune "
       "are centred on the Sun near the right end of the ellipse.")


@figure("m1-12-halley", size=(4.4, 2.0), alt=ALT)
def halley(c):
    c.view(-37, 31.5, -13, 13)
    th = np.linspace(0, 2 * np.pi, 480)
    for name in ("Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"):
        a = PL[name]["a"]
        c.path(np.column_stack([a * np.cos(th), a * np.sin(th)]), color="muted", width=style.CONSTR)
    c.path(ellipse(A, E, n=2001), color="accent", width=style.CURVE)
    c.point((0, 0), r=2.0)
    for name, ang, pos in (("Jupiter", 90, "above"), ("Saturn", 90, "above"), ("Uranus", -40, "left"),
                          ("Neptune", 20, "left")):
        a = PL[name]["a"]
        c.text((a * np.cos(np.radians(ang)), a * np.sin(np.radians(ang))), name, pos=pos, size="scriptsize", halo=True)
    c.label((A * (1 - E), 0), r"q=0.575\ \mathrm{au}", pos="below right", size="scriptsize", color="accent",
            halo=True)
    c.label((-A * (1 + E), 0), r"Q=35.3\ \mathrm{au}", pos="left", size="scriptsize", color="accent")
    c.segment((-26.5, -11.5), (-16.5, -11.5), width=style.AXIS)
    c.label((-21.5, -11.5), r"10\ \mathrm{au}", pos="above", size="scriptsize")
