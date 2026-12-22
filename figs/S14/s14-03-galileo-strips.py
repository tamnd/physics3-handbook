"""S14, Chapter 3, fig:acc-galileo-strips. Galileo's odd numbers 1, 3, 5, 7 for a ball that starts from rest.

Two New Sciences, Third Day, Theorem II, Corollary I (Crew and de Salvio 1914, p. 175; data/S14/galileo-1638-ramp).
(a) The positions of the ball after 0, 1, 2, 3 and 4 equal times: 0, 1, 4, 9 and 16 units from the start, so the
distances in the four times are 1, 3, 5 and 7 units. (b) The straight velocity-time graph of the same motion, cut by
a grid into 16 equal small triangles. The strip of each equal time holds 1, 3, 5 and 7 of them, so its area, the
distance in that time, goes as the odd numbers.
"""

from _s14_03b import ODD, TOTAL

from phb.figlib import figure, style
from phb.figlib import physics as ph

POS = [0, *TOTAL]
assert [q - p for p, q in zip(POS, POS[1:])] == ODD

ALT = ("Two panels. (a) A straight groove with five balls on it, marked 0, 1, 4, 9 and 16 under the groove, with "
       "the words distance from the start. Braces over the gaps are marked 1, 3, 5 and 7, under the words distance "
       "in each equal time. (b) A graph of velocity v against time t from 0 to 4 equal times: a straight line from "
       "the origin, and under it a triangle cut by a grid into 16 equal small triangles. Four vertical strips, one "
       "for each equal time, are shaded in turn and are marked 1, 3, 5 and 7.")


def place(x):
    """The place of a ball x units from the start, in the drawing of panel (a)."""
    return 0.1 + 2.2 * x / 16


@figure("s14-03-galileo-strips", size=(5.1, 2.1), panels=2, share=False, alt=ALT)
def strips(a, b):
    y = 1.0
    a.path([(0.0, y - 0.05), (2.4, y - 0.05)], color="ink", width=style.VECTOR)
    for x in POS:
        a.circle((place(x), y + 0.005), 0.05, color="ink", width=style.CTRL, fill="accent!50")
        a.label((place(x), y - 0.05), str(x), pos="below", gap=3)
    a.text((1.2, 0.55), "distance from the start", pos="center")
    for p, q, n in zip(POS, POS[1:], ODD):
        a.brace((place(p), y + 0.12), (place(q), y + 0.12), str(n))
    a.text((1.2, 1.7), "distance in each equal time", pos="center")

    g = ph.Frame(b, (0, 4.4), (0, 4.6), box=(0.25, 0.2, 2.15, 1.9))
    g.axes("t", "v", "", "", xticks=[0, 1, 2, 3, 4], yticks=[], grid=False, over=(0.08, 0.06))
    for k in range(4):
        pts = [g(k, 0), g(k + 1, 0), g(k + 1, k + 1), g(k, k)]
        b.region(pts, color="accent", k=0.75 if k % 2 == 0 else 0.5, edge="ink", width=style.CTRL)
    for k in range(1, 4):
        b.path([g(k, k), g(4, k)], color="ink", width=style.CONSTR)
        b.path([g(k, 0), g(4, 4 - k)], color="ink", width=style.CONSTR)
    g.curve(lambda t: t, 0, 4, color="accent")
    for k, n in enumerate(ODD):
        b.label(g(k + 0.5, k + 0.5), str(n), pos="above left", gap=3)
