"""M1, Chapter 8, fig:i-table-shapes. The moments of inertia of ten uniform bodies of mass M. A dot with a ring is an
axis at right angles to the page; a dashed line is an axis in the page. The formulas are derived in Section 8.2 and
Section 8.3 or in the problems."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("Ten small drawings in two rows, each with its axis and its moment of inertia. Row one: a thin ring about its "
       "axis, M R squared; a disc or solid cylinder about its axis, one half M R squared; a thick ring between R1 and "
       "R2, one half M times R1 squared plus R2 squared; a thin spherical shell about a diameter, two thirds M R "
       "squared; a solid ball about a diameter, two fifths M R squared. Row two: a thin rod about its centre, one "
       "twelfth M L squared; a thin rod about one end, one third M L squared; a flat rectangular plate of sides a and "
       "b about an axis at right angles through its centre, one twelfth M times a squared plus b squared; a disc about "
       "a diameter, one quarter M R squared; a thin ring about a diameter, one half M R squared.")

FILL = tint("muted", 0.8)


def axis_out(c, p):
    c.circle(p, 0.07, color="accent", width=style.VECTOR, fill="white")
    c.point(p, r=1.0, color="accent")


def axis_in(c, p, q):
    c.segment(p, q, color="accent", width=style.VECTOR, dash="dashed")


def ellipse(cx, cy, a, b, t0=0.0, t1=360.0, n=80):
    return [(cx + a * math.cos(math.radians(t0 + (t1 - t0) * i / n)),
             cy + b * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]


def ring(c, o):
    c.circle(o, 0.55, color="ink", width=style.CURVE + 0.6)
    axis_out(c, o)
    c.label((o[0] + 0.27, o[1]), "R", pos="above", size="footnotesize")
    c.segment(o, (o[0] + 0.55, o[1]), color="ink", width=style.CONSTR)


def disc(c, o):
    c.circle(o, 0.55, color="ink", width=style.VECTOR, fill=FILL)
    axis_out(c, o)
    c.segment(o, (o[0] + 0.55, o[1]), color="ink", width=style.CONSTR)
    c.label((o[0] + 0.27, o[1]), "R", pos="above", size="footnotesize")


def thick_ring(c, o):
    n = 100
    outer = [(o[0] + 0.55 * math.cos(2 * math.pi * i / n), o[1] + 0.55 * math.sin(2 * math.pi * i / n))
             for i in range(n + 1)]
    inner = [(o[0] + 0.3 * math.cos(-2 * math.pi * i / n), o[1] + 0.3 * math.sin(-2 * math.pi * i / n))
             for i in range(n + 1)]
    c.polygon(outer + inner, fill=FILL, color=None)
    c.circle(o, 0.55, color="ink", width=style.VECTOR)
    c.circle(o, 0.3, color="ink", width=style.VECTOR)
    axis_out(c, o)
    c.segment(o, (o[0] - 0.3, o[1]), color="ink", width=style.CONSTR)
    c.segment(o, (o[0] + 0.55 * math.cos(-0.5), o[1] + 0.55 * math.sin(-0.5)), color="ink", width=style.CONSTR)
    c.label((o[0] - 0.15, o[1]), "R_1", pos="above", size="footnotesize")
    c.label((o[0] + 0.55, o[1] - 0.25), "R_2", pos="right", size="footnotesize")


def shell(c, o):
    c.circle(o, 0.55, color="ink", width=style.CURVE + 0.4, fill=tint("muted", 0.93))
    c.path(ellipse(o[0], o[1], 0.55, 0.16, 180, 360), color="muted", width=style.CONSTR)
    axis_in(c, (o[0], o[1] - 0.8), (o[0], o[1] + 0.8))


def ball(c, o):
    c.circle(o, 0.55, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.circle((o[0] - 0.17, o[1] + 0.17), 0.13, color=None, fill=tint("muted", 0.88))
    axis_in(c, (o[0], o[1] - 0.8), (o[0], o[1] + 0.8))


def rod(c, o, end=False):
    x0, x1 = o[0] - 0.7, o[0] + 0.7
    c.polygon([(x0, o[1] - 0.05), (x1, o[1] - 0.05), (x1, o[1] + 0.05), (x0, o[1] + 0.05)], fill=FILL, color="ink",
              width=style.VECTOR)
    ax = x0 if end else o[0]
    axis_in(c, (ax, o[1] - 0.6), (ax, o[1] + 0.6))
    c.label((o[0] + 0.35 if not end else o[0], o[1] - 0.05), "L", pos="below", size="footnotesize")


def plate(c, o):
    a, b = 0.6, 0.4
    c.polygon([(o[0] - a, o[1] - b), (o[0] + a, o[1] - b), (o[0] + a, o[1] + b), (o[0] - a, o[1] + b)], fill=FILL,
              color="ink", width=style.VECTOR)
    axis_out(c, o)
    c.label((o[0], o[1] - b), "a", pos="below", size="footnotesize")
    c.label((o[0] + a, o[1]), "b", pos="right", size="footnotesize")


def disc_edge(c, o):
    c.polygon(ellipse(o[0], o[1], 0.55, 0.2), fill=FILL, color="ink", width=style.VECTOR)
    axis_in(c, (o[0] - 0.8, o[1]), (o[0] + 0.8, o[1]))


def ring_edge(c, o):
    c.path(ellipse(o[0], o[1], 0.55, 0.2), color="ink", width=style.CURVE + 0.6)
    axis_in(c, (o[0] - 0.8, o[1]), (o[0] + 0.8, o[1]))


ROWS = [
    [(ring, "MR^2"), (disc, r"\tfrac12 MR^2"), (thick_ring, r"\tfrac12 M(R_1^2 + R_2^2)"), (shell, r"\tfrac23 MR^2"),
     (ball, r"\tfrac25 MR^2")],
    [(rod, r"\tfrac1{12} ML^2"), (lambda c, o: rod(c, o, end=True), r"\tfrac13 ML^2"),
     (plate, r"\tfrac1{12} M(a^2 + b^2)"), (disc_edge, r"\tfrac14 MR^2"), (ring_edge, r"\tfrac12 MR^2")],
]


@figure("m1-08-i-table-shapes", size=(FULL, 3.3), alt=ALT)
def table(c):
    dx, dy = 2.3, 2.3
    for j, row in enumerate(ROWS):
        for i, (draw, formula) in enumerate(row):
            o = (i * dx, -j * dy)
            draw(c, o)
            c.label((o[0], o[1] - 0.85), "I = " + formula, pos="below")
