"""Q1, Chapter 10, fig:stg-dipole-gradient. A small magnet in a field that grows upwards, a sketch. The field lines
x = x0 (1 - 0.18 y) for y from 0 to 3 crowd together towards the top, where the field is stronger. (a) A moment along
the field feels F_z = mu_z G > 0 and moves up; (b) a moment against the field moves down (eq:stg-force-z).
"""

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Each shows field lines that come up from the bottom and crowd together towards the top, so the "
       "field is stronger higher up. Panel a, moment up: a small arrow labelled mu points up, and a thick arrow "
       "labelled F points up from it. Panel b, moment down: the small arrow points down, and the thick arrow F points "
       "down. An axis arrow labelled z points up beside the panels.")

X0S = (-1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5)
SQ = 0.18
assert 1 - SQ * 3 > 0.4


def lines(c):
    for x0 in X0S:
        pts = [(x0 * (1 - SQ * y), y) for y in (0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)]
        c.path(pts, color="muted", width=style.CTRL)
        c.path([pts[4], pts[5]], color="muted", width=style.CTRL, arrow="->")
    c.label((0.0, 3.0), r"\mathbf{B}", pos="above", color="muted", gap=2)


def magnet(c, up):
    s = 1 if up else -1
    c.polygon([(-0.16, 1.15), (0.16, 1.15), (0.16, 1.85), (-0.16, 1.85)], fill="white", color="ink",
              width=style.CTRL)
    c.arrow((0, 1.5 - 0.3 * s), (0, 1.5 + 0.3 * s), color="ink", width=style.VECTOR)
    c.label((0.16, 1.5), r"\boldsymbol{\mu}", pos="right", color="ink", gap=2)
    c.arrow((-0.55, 1.5 - 0.1 * s), (-0.55, 1.5 + 0.75 * s), color="accent", width=2.0, label=r"\mathbf{F}",
            pos="left")


@figure("q1-10-dipole-gradient", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def dipole_gradient(a, b):
    a.arrow((-2.2, 0.3), (-2.2, 1.3), color="ink", width=style.VECTOR, label="z", pos="left")
    for p, up, name in ((a, True, "moment up"), (b, False, "moment down")):
        lines(p)
        magnet(p, up)
        p.caption = name
