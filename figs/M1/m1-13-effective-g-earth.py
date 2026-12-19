"""M1, Chapter 13, fig:effective-g-earth. The effective gravity at the latitude 45 degrees on a round Earth: the pull
g0 toward the centre plus the centrifugal acceleration Omega^2 rho away from the axis gives the free fall g of the
frame of the ground. The centrifugal arrow is drawn 50 times too long, so the angle delta between g and the line to
the centre is drawn about 55 times too large (5.4 degrees for 0.099 degrees); the plumb line, drawn on through the
Earth, misses the centre on the side of the equator."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import CF_EQ, G, add, plumb_dev, rot

ALT = ("A round Earth cut through its axis, with the axis upright and the equator as a dashed line across. A point "
       "on the surface at the latitude 45 degrees north carries three arrows: the pull of gravity g0 toward the "
       "centre, a short arrow away from the axis for the centrifugal acceleration, and their sum g, which leans a "
       "little toward the equator. A dashed plumb line along g goes on through the Earth and passes just south of "
       "the centre. A small angle delta marks the angle between g and the line to the centre.")

R = 2.0          # the drawn radius of the Earth
LG = 1.15        # the drawn length of g0
K = 50.0         # the centrifugal arrow is drawn K times too long
LAT = 45.0


@figure("m1-13-effective-g-earth", size=(3.2, 2.9), alt=ALT)
def effective_g(c):
    lam = math.radians(LAT)
    p = (R * math.cos(lam), R * math.sin(lam))
    c.circle((0, 0), R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.segment((0, -R - 0.35), (0, R + 0.2), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, R + 0.2), (0, R + 0.75), color="ink", width=style.VECTOR)
    c.label((0, R + 0.75), "\\boldsymbol{\\Omega}", pos="right")
    c.segment((-R - 0.2, 0), (R + 0.2, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text((-R + 0.1, 0), "equator", pos="above right", size="small")
    c.point((0, 0), r=1.6)
    c.segment((0, 0), p, color="muted", width=style.CONSTR)
    c.angle((0, 0), (1, 0), p, label="\\lambda", r=16)
    c.segment((0, p[1]), p, color="muted", width=style.CTRL, dash="dotted")
    c.label((p[0] / 2, p[1]), "\\rho", pos="above")
    g0 = (-LG * math.cos(lam), -LG * math.sin(lam))
    cf = (K * LG * CF_EQ * math.cos(lam) / G, 0.0)
    g = add(g0, cf)
    delta = math.degrees(math.atan2(g0[0] * g[1] - g0[1] * g[0], g0[0] * g[0] + g0[1] * g[1]))
    assert abs(abs(delta) - 5.40) < 0.005, delta       # 55 times 0.099 degrees: the long arrow also shortens g
    # the plumb line, on through the Earth: it passes the centre on the side of the equator
    far = add(p, g, 2.15 * R / LG)
    c.segment(p, far, color="accent", width=style.CTRL, dash="dashed")
    miss = abs(p[0] * g[1] - p[1] * g[0]) / math.hypot(*g)
    assert abs(miss / R - math.sin(math.radians(abs(delta)))) < 1e-9
    c.arrow(p, add(p, g0), color="ink", width=style.VECTOR)
    c.label(add(p, g0, 0.55), "\\mathbf{g}_0", pos="above left")
    c.arrow(p, add(p, cf), color="ink", width=style.VECTOR)
    c.label(add(p, cf), "\\Omega^2\\rho", pos="right")
    c.arrow(p, add(p, g), color="accent", width=style.CURVE)
    c.label(add(p, g, 0.75), "\\mathbf{g}", pos="below right", color="accent")
    c.angle(p, add(p, g0), add(p, g), r=30)
    u = (g0[0] / LG + g[0] / math.hypot(*g), g0[1] / LG + g[1] / math.hypot(*g))
    c.label(add(p, u, 0.31), "\\delta", pos="right", gap=4)
