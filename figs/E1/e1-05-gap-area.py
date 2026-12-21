"""E1, Chapter 5, fig:cap-mis-gap-area. Series acts like a larger gap, parallel like a larger area (mis:cap-series-add).

Two equal parallel-plate capacitors, each of plate area A and gap d, so that each has C = eps0 A / d (eq:cap-plates),
seen from the side. (a) In series: the lower plate of the first and the upper plate of the second are joined by a
wire. These two plates and the wire are one conductor with charge -Q above and +Q below, net charge zero. The field
is the same in the two gaps, so the voltages add, as across one gap of 2d: the pair acts like one capacitor of area A
and gap 2d, C_eq = eps0 A / (2d) = C/2, the value of 1/C_eq = 1/C + 1/C. (b) In parallel: the two upper plates are
joined, and the two lower plates. The pair acts like one capacitor of area 2A and gap d, C_eq = eps0 (2A) / d = 2C.
The signs show the charge: 4 in each row in (a), where each plate carries Q, and 2 + 2 = 4 in (b), where the charges
of the two capacitors add.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

EPS0, A, D = 1.0, 1.0, 1.0                         # in units of eps0, A and d: the rules do not depend on the values
C = EPS0 * A / D
C_SERIES = 1 / (1 / C + 1 / C)
C_PARALLEL = C + C
assert abs(C_SERIES - EPS0 * A / (2 * D)) < 1e-12 and abs(C_SERIES - C / 2) < 1e-12
assert abs(C_PARALLEL - EPS0 * (2 * A) / D) < 1e-12 and abs(C_PARALLEL - 2 * C) < 1e-12

G = 0.6                                            # the gap d in drawing units
PLATE = 2.4                                        # the line width of a plate

ALT = ("Two panels, each with two capacitors on the left, an equals sign, and one capacitor on the right, seen from "
       "the side. Left panel, series: two capacitors one above the other, each with the gap d; the lower plate of "
       "the upper capacitor and the upper plate of the lower capacitor are joined by a wire. Plus signs are under "
       "the first and the third plate, minus signs over the second and the fourth. They equal one capacitor of the "
       "same width with the gap 2d. Below: C eq equals epsilon 0 A over 2d, equals C over 2. Right panel, parallel: "
       "two narrow capacitors side by side with the gap d, each with the area A; wires join the two upper plates "
       "and the two lower plates. They equal one capacitor twice as wide, with the area 2A and the same gap d. "
       "Below: C eq equals epsilon 0 times 2A over d, equals 2C.")


def plates(c, x0, x1, ytop, n, gap=G):
    """A capacitor from x0 to x1 with its upper plate at ytop and the gap gap: the field tint, the plates, and n plus
    signs under the upper plate and n minus signs over the lower plate."""
    ybot = ytop - gap
    c.region([(x0, ybot), (x1, ybot), (x1, ytop), (x0, ytop)], color="accent", k=0.9)
    c.path([(x0, ytop), (x1, ytop)], color="ink", width=PLATE)
    c.path([(x0, ybot), (x1, ybot)], color="ink", width=PLATE)
    dx = (x1 - x0) / n
    for k in range(n):
        x = x0 + dx * (k + 0.5)
        c.label((x, ytop - 0.13), "+", pos="center", color="accent", size="footnotesize", gap=0)
        c.label((x, ybot + 0.13), "-", pos="center", size="footnotesize", gap=0)


def gap_mark(c, x, y0, y1, text, pos="left"):
    """A double arrow from y0 to y1 at x, with its label on the side pos."""
    c.path([(x, y0), (x, y1)], color="ink", width=style.CTRL, arrow="<->")
    c.label((x, (y0 + y1) / 2), text, pos=pos)


@figure("e1-05-gap-area", size=(FULL, 2.0), panels=2, alt=ALT)
def gap_area(a, b):
    # (a) series: two capacitors stacked, the inner plates joined
    a.view(-0.75, 4.0, -0.55, 2.2)
    w = 1.2
    top1, top2 = 2.0, 0.9
    plates(a, 0.0, w, top1, 4)
    plates(a, 0.0, w, top2, 4)
    ph.wire(a, [(w / 2, top1 - G), (w / 2, top2)])
    gap_mark(a, -0.25, top1 - G, top1, "d")
    gap_mark(a, -0.25, top2 - G, top2, "d")
    a.label((1.65, 1.15), "=", pos="center")
    ytop = 1.15 + G  # the gap 2G centred on the middle of the stack
    plates(a, 2.1, 2.1 + w, ytop, 4, gap=2 * G)
    gap_mark(a, 2.1 + w + 0.3, ytop - 2 * G, ytop, "2d", pos="right")
    a.label((1.6, -0.2), r"C_\mathrm{eq} = \frac{\varepsilon_0 A}{2d} = \frac{C}{2}", pos="center")
    a.caption = "series"
    # (b) parallel: two capacitors side by side, the upper plates joined and the lower plates joined
    b.view(-0.3, 4.9, -0.55, 2.2)
    w = 0.8
    ytop = 1.15 + G / 2
    ybot = ytop - G
    xs = (0.0, 1.1)
    for x in xs:
        plates(b, x, x + w, ytop, 2)
        b.label((x + w / 2, 0.42), "A", pos="center")
    m0, m1 = xs[0] + w / 2, xs[1] + w / 2
    ph.wire(b, [(m0, ytop), (m0, ytop + 0.3), (m1, ytop + 0.3), (m1, ytop)])
    ph.wire(b, [(m0, ybot), (m0, ybot - 0.3), (m1, ybot - 0.3), (m1, ybot)])
    b.label((2.3, 1.15), "=", pos="center")
    x0 = 2.7
    plates(b, x0, x0 + 2 * w, ytop, 4)
    b.label((x0 + w, 0.42), "2A", pos="center")
    gap_mark(b, x0 + 2 * w + 0.3, ybot, ytop, "d", pos="right")
    b.label((2.15, -0.2), r"C_\mathrm{eq} = \frac{\varepsilon_0 (2A)}{d} = 2C", pos="center")
    b.caption = "parallel"
