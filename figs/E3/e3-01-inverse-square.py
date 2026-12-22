"""E3, Chapter 1, fig:lit-inverse-square. The inverse square law and the cosine law of the illuminance.

(a) A small lamp at the left sends a cone of light of a fixed solid angle. At the distance r the cone has the cross-
section A; at 2r it has 4A (drawn as squares of side s and 2s seen in perspective), so the same flux falls on four times
the area. (b) A parallel beam of the width w falls on a surface turned by theta = 50 degrees from the beam: the light
spreads over the length w / cos(theta), so the illuminance falls by cos(theta). Not to scale.
"""

import math

from phb.figlib import FULL, figure, style

TH = math.radians(50.0)

ALT = ("(a) A small lamp at the left sends a cone of light to the right. At the distance r the cone passes through a "
       "small square of area A; at twice the distance it fills a square of area 4 A. (b) A parallel beam of width w "
       "comes from the left and falls on a tilted surface, whose normal makes the angle theta with the beam. On the "
       "surface the beam covers the length w over cos theta.")


def square(c, x, h, k=0.75):
    d = 0.35 * h                                     # the depth of the square seen in perspective
    pts = [(x - d / 2, -h - d / 2), (x + d / 2, -h + d / 2), (x + d / 2, h + d / 2), (x - d / 2, h - d / 2)]
    c.region(pts, color="accent", k=k)
    c.polygon(pts, color="ink", width=style.VECTOR)


@figure("e3-01-inverse-square", size=(FULL - 0.1, 2.0), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def inverse_square(a, b):
    a.view(-0.4, 6.4, -1.9, 2.3)
    a.point((0.0, 0.0), None, r=2.6, color="accent")
    for s in (1, -1):
        a.segment((0.0, 0.0), (6.0, s * 1.5), color="accent", width=style.CONSTR)
    square(a, 3.0, 0.75)
    square(a, 6.0, 1.5, k=0.85)
    a.label((3.0, -0.75 - 0.15), "A", pos="below")
    a.label((6.0, -1.5 - 0.3), "4A", pos="below")
    a.text((0.0, 0.0), "lamp", pos="below")
    for y, x1, lab in ((1.0, 3.0, "r"), (1.95, 6.0, "2r")):
        a.segment((0.0, y), (x1, y), color="ink", width=style.CONSTR)
        for x in (0.0, x1):
            a.segment((x, y - 0.08), (x, y + 0.08), color="ink", width=style.CONSTR)
        a.label((x1 / 2, y), lab, pos="above")
    a.caption = "the inverse square"

    b.view(-0.3, 4.4, -1.9, 1.9)
    w = 1.2
    u = (math.cos(TH), math.sin(TH))                  # the normal of the surface
    t = (-u[1], u[0])                                 # along the surface
    o = (3.0, 0.0)
    half = w / 2 / math.cos(TH)
    p, q = (o[0] + half * t[0], o[1] + half * t[1]), (o[0] - half * t[0], o[1] - half * t[1])
    b.region([(0.0, q[1]), q, p, (0.0, p[1])], color="accent", k=0.8)
    for y in (p[1], q[1]):
        b.arrow((0.0, y), (o[0] + (y - o[1]) * t[0] / t[1] - 0.02, y), color="accent", width=style.VECTOR)
    e1, e2 = (o[0] + 1.6 * t[0], o[1] + 1.6 * t[1]), (o[0] - 1.6 * t[0], o[1] - 1.6 * t[1])
    b.segment(e1, e2, color="ink", width=2.2)
    b.segment(o, (o[0] - 1.0 * u[0], o[1] - 1.0 * u[1]), color="muted", width=style.CONSTR, dash="dashed")
    b.segment(o, (o[0] - 1.0, o[1]), color="muted", width=style.CONSTR, dash="dashed")
    b.angle(o, (o[0] - 1.0, o[1]), (o[0] - u[0], o[1] - u[1]), r"\theta", r=16.0)
    b.brace((0.3, q[1]), (0.3, p[1]), "w")
    b.brace(p, q, r"w/\cos\theta")
    b.caption = "the cosine law"
