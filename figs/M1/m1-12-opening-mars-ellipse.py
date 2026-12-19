"""M1, Chapter 12, fig:opening-mars-ellipse. The orbits of the inner planets and the orbit of Mars, from JPL Horizons.

(a) The paths of Mercury, Venus, the Earth and Mars in the plane of the ecliptic over one orbit each, from the
heliocentric positions of DE441 in _m1_12_data.py (the last full orbit before 2025). (b) The path of Mars alone,
at about the same scale: twelve positions at equal steps of time (one twelfth of the period), the Sun at the
focus S, the empty centre C of the ellipse, and two shaded sectors of one step each, near perihelion and near aphelion.
The program fits the ellipse to the data points (focus at the Sun) and checks that the two sectors have equal areas to 1 %.
"""

import math

import numpy as np
from _m1_12 import position
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style, tint

P = DATA["planets"]
MARS = np.array(P["Mars"]["orbit"])
R = np.hypot(MARS[:, 0], MARS[:, 1])
i_p, i_a = int(np.argmin(R)), int(np.argmax(R))
W = math.atan2(MARS[i_p, 1], MARS[i_p, 0])           # the direction of the perihelion
A_M = 0.5 * (R.min() + R.max())
E_M = (R.max() - R.min()) / (R.max() + R.min())
assert abs(A_M - P["Mars"]["a"]) < 1e-3 and abs(E_M - 0.0934) < 2e-3


def rot(p, w=W):
    c, s = math.cos(w), math.sin(w)
    return np.array([c * p[0] - s * p[1], s * p[0] + c * p[1]])


def area(poly):
    x, y = np.asarray(poly).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


ALT = ("Two panels. Left: four nested closed paths around the Sun, the orbits of Mercury, Venus, the Earth and Mars, "
       "drawn from measured positions. Right: the orbit of Mars alone, with twelve dots at equal steps of time; the "
       "dots are farther apart near the Sun. The Sun sits at a focus, away from the centre of the ellipse, and two "
       "shaded slices of one time step each, a long thin one and a short wide one, have the same area.")


@figure("m1-12-opening-mars-ellipse", size=(FULL, 3.2), panels=2, share=False, ratios=(1, 1.05), alt=ALT)
def opening(pa, pb):
    pa.view(-1.75, 1.75, -1.75, 1.75)
    names = ["Mercury", "Venus", "Earth", "Mars"]
    for name in names:
        o = np.array(P[name]["orbit"])
        o = np.vstack([o, o[:1]])
        pa.path(o, color="accent" if name == "Mars" else "ink", width=style.CURVE if name == "Mars" else style.VECTOR)
    pa.point((0, 0), r=2.6, color="accent")
    pa.label((0, 0), "S", pos="left", size="footnotesize")
    places = {"Mercury": 100, "Venus": 120, "Earth": 135, "Mars": 150}
    for name, deg in places.items():
        o = np.array(P[name]["orbit"])
        ang = np.degrees(np.arctan2(o[:, 1], o[:, 0]))
        j = int(np.argmin(np.abs((ang - deg + 180) % 360 - 180)))
        assert abs(ang[j] - deg) < 3   # the dot is a measured point of the drawn path, so it sits on the orbit
        pa.point(o[j], r=2.2)
    pa.text((0.0, -0.2), "Mercury", size="scriptsize")
    pa.text((0.0, -0.58), "Venus", size="scriptsize")
    pa.text((0.0, -0.87), "Earth", size="scriptsize")
    pa.text((0.0, -1.27), "Mars", size="scriptsize", color="accent")
    pa.segment((1.0, -1.62), (1.5, -1.62), width=style.AXIS)
    pa.label((1.25, -1.62), r"0.5\ \mathrm{au}", pos="above", size="scriptsize")
    pa.caption = "the inner planets"

    # (b) Mars, with the perihelion on the right
    a, e = A_M, E_M
    pb.view(-1.9, 1.62, -1.55, 1.55)
    o = np.array([rot(p, -W) for p in MARS])
    pb.path(np.vstack([o, o[:1]]), color="accent", width=style.CURVE)
    s1 = np.array([position(a, e, f) for f in np.linspace(-1 / 24, 1 / 24, 40)])
    s2 = np.array([position(a, e, f) for f in np.linspace(0.5 - 1 / 24, 0.5 + 1 / 24, 40)])
    reg1, reg2 = np.vstack([[0, 0], s1]), np.vstack([[0, 0], s2])
    assert abs(area(reg1) / area(reg2) - 1) < 0.01
    pb.region(reg1, color="accent", k=0.7)
    pb.region(reg2, color="accent", k=0.7)
    for k in range(12):
        pb.point(position(a, e, k / 12), r=1.6)
    c = (-a * e, 0.0)
    pb.segment((-a * (1 + e), 0), (a * (1 - e), 0), color="muted", width=style.CONSTR, dash="dashed")
    pb.point((0, 0), r=2.6, color="accent")
    pb.label((0, 0), "S", pos="above right", size="footnotesize")
    pb.point(c, r=1.6, hollow=True)
    pb.label(c, "C", pos="below left", size="footnotesize")
    pb.text((a * (1 - e) + 0.05, -0.32), "perihelion", size="scriptsize", pos="right")
    pb.text((-a * (1 + e) - 0.04, -0.32), "aphelion", size="scriptsize", pos="left")
    pb.caption = "Mars: twelve equal steps of time"
