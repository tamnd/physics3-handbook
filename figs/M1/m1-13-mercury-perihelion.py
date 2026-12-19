"""M1, Chapter 13, fig:mercury-perihelion. A turning orbit, drawn far from scale: r = p / (1 + e cos(k phi)) with
e = 0.45 (Mercury: 0.2056) and k = 0.93, so that the perihelion moves by 360 (1/k - 1) = 27 degrees in each orbit
(Mercury: 0.1035 arcseconds). Three orbits are drawn; the dots mark the perihelia. At 43.0 arcseconds a century, a
full turn of the perihelion takes 3.0 million years."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import MERC_CENT

ALT = ("A small disc, the Sun, near the middle. Around it an orbit shaped like an ellipse is drawn three times, each "
       "time turned a little further anticlockwise, so that the three loops form a rosette. Dots mark the point of "
       "each loop nearest to the Sun, the perihelion, and a curved arrow shows that the perihelion moves around the "
       "Sun in the same direction as the planet.")

E, K, P = 0.45, 0.93, 1.0
TURN = 360 * (1 / K - 1)
assert abs(TURN - 27.1) < 0.05
assert abs(1296000 / MERC_CENT * 100 / 1e6 - 3.0) < 0.05     # a full turn in 3.0 million years


def orbit(phi):
    r = P / (1 + E * math.cos(K * phi))
    return (r * math.cos(phi), r * math.sin(phi))


@figure("m1-13-mercury-perihelion", size=(3.2, 2.7), alt=ALT)
def mercury(c):
    n = 3
    phis = [2 * math.pi * n / K * i / 900 for i in range(901)]
    c.curve([orbit(p) for p in phis], width=style.VECTOR)
    c.circle((0, 0), 0.12, color="ink", width=style.VECTOR, fill=tint("accent", 0.4))
    c.label((0, 0), "\\text{Sun}", pos="below left", gap=6)
    peri = [orbit(2 * math.pi * j / K) for j in range(n + 1)]
    for j, q in enumerate(peri):
        c.point(q, color="ink", r=2.4)
        c.segment((0, 0), q, color="muted", width=style.CONSTR, dash="dashed")
    c.label(peri[0], "\\text{perihelion}", pos="below right", gap=4, halo=True)
    rp = P / (1 + E) + 0.3
    c.arc((0, 0), rp, 8, TURN * n + 6, color="ink", width=style.VECTOR, arrow="->")
    ang = math.radians(TURN * 1.5)
    c.label((rp * math.cos(ang), rp * math.sin(ang)), "\\text{turn}", pos="above right", gap=2)
    # The motion of the planet: an arrow along the first orbit, far from the Sun.
    q0 = orbit(math.radians(200))
    c.path([orbit(math.radians(200 + i)) for i in range(26)], color="ink", width=style.VECTOR, arrow="->")
    q0 = (q0[0] - 0.12, q0[1])
    c.label(q0, "\\text{planet}", pos="left", gap=4)
