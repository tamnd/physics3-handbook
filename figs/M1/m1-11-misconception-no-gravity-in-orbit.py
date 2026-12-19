"""M1, Chapter 11, fig:misconception-no-gravity-in-orbit. The Earth and the orbit of the International Space Station,
420 km above the ground, to scale (R = 6371 km). The arrows are drawn to the scale of the field: 9.81 m/s^2 at the
ground and g_s R^2/(R + h)^2 = 8.63 m/s^2 at the station, 0.88 of it."""

import math

from _m1_11 import G_SURF, R_MEAN, earth

from phb.figlib import WIDE, figure, style

H = 420e3
RO = (R_MEAN + H) / R_MEAN
G_ISS = G_SURF / RO ** 2
assert f"{G_ISS:.3g}" == "8.63" and round(100 * G_ISS / G_SURF) == 88
S = 0.05                      # drawing units per m/s^2

ALT = ("The Earth as a disc, with a thin ring just outside it: the orbit of the space station, 420 kilometres above "
       "the ground, drawn to scale. Two arrows point to the centre of the Earth, one at the ground, labelled 9.81 "
       "metres per second squared, and one at the station, labelled 8.63. The second arrow is almost as long as the "
       "first.")


@figure("m1-11-misconception-no-gravity-in-orbit", size=(WIDE, 2.4), alt=ALT)
def orbit(c):
    earth(c, (0, 0), 1.0)
    c.circle((0, 0), RO, color="accent", width=style.VECTOR, dash="dashed")
    a1 = math.radians(150)
    p1 = (math.cos(a1), math.sin(a1))
    c.arrow(p1, (p1[0] * (1 - S * G_SURF), p1[1] * (1 - S * G_SURF)), color="ink", width=style.CURVE)
    c.label(p1, r"9.81\ \mathrm{m/s^2}", pos="above left", size="small")
    a2 = math.radians(35)
    p2 = (RO * math.cos(a2), RO * math.sin(a2))
    c.point(p2, color="accent", r=2.6)
    k = 1 - S * G_ISS / RO
    c.arrow(p2, (p2[0] * k, p2[1] * k), color="accent", width=style.CURVE)
    c.label(p2, r"\text{ISS: } 8.63\ \mathrm{m/s^2}", pos="above right", size="small", color="accent")
    c.text((0, -1.0), "Earth", pos="above", size="small", gap=8)
    c.text((RO * math.cos(math.radians(-40)), RO * math.sin(math.radians(-40))), "orbit, 420 km up", pos="right",
           size="small", color="mutedtext", gap=5)
