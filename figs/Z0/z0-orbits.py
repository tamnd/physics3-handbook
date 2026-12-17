"""Z0, the gallery of the physics kit (docs/figures.md): a Kepler orbit with its foci, apsides and semi-axes, and two
areas swept in equal times. orbit solves Kepler's equation, so the two areas are equal by computation."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


@figure("z0-orbits", size=(FULL, 2.0), panels=2, ratios=(1.25, 1),
        alt="An ellipse with eccentricity 0.6, the Sun S at one focus, the empty focus F', the perihelion P, the "
            "aphelion A and the semi-axes a and b; the same orbit with two shaded areas swept in equal times.")
def orbits(a, b):
    o = ph.orbit(a, a=1.5, e=0.6, sun="S", labels={"peri": "P", "apo": "A", "focus": "F'"})
    ph.semi_axes(a, o)
    assert math.isclose(o.b, 1.5 * math.sqrt(1 - 0.6**2))
    a.caption = "an ellipse"
    o2 = ph.orbit(b, a=1.5, e=0.6, sun=None, foci=False)
    b.circle(o2.focus, 0.07, color="accent", fill="accent!40")
    areas = []
    for f0 in (0.0, 0.45):                      # a tenth of the period, near perihelion and near aphelion
        p0, p1 = o2.at_time(f0), o2.at_time(f0 + 0.1)
        nu0, nu1 = (math.degrees(math.atan2(p[1] - o2.focus[1], p[0] - o2.focus[0])) for p in (p0, p1))
        areas.append(ph.swept_area(b, o2, nu0, nu1))
    assert math.isclose(areas[0], areas[1], rel_tol=0.01)
    b.caption = "equal times"
