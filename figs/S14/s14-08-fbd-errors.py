"""S14, Chapter 8, fig:trd-fbd-errors (sec:trd-fbd). Three common errors in a free-body diagram, each wrong arrow
crossed out. (a) A puck slides to the right on smooth ice: no "force of motion" (the first law). (b) A book at rest on
a table: the push of the book on the table acts on the table, not on the book. (c) A ball in flight after a throw: the
hand no longer touches it, so there is no push of the hand. The air is left out. No values; the forces that are drawn
balance in (a) and (b), so their arrows have the same length.
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_08a import book, cross, table

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.34

ALT = ("Three panels. (a) A flat puck on ice with an open arrow above it pointing to the right, marked v. From the "
       "puck an arrow points down, marked weight, and an arrow of the same length points up, marked push of the "
       "ice. A dashed arrow from its right end points to the right, marked force of motion, and it is crossed out. "
       "(b) A book on a table. From the book an arrow points down, marked weight, and an arrow of the same length "
       "points up, marked push of the table. A dashed arrow from the bottom of the book points down, marked book on "
       "table, and it is crossed out. (c) A ball on a dashed curved path, with an open arrow marked v beside the "
       "path, up and to the right. From the ball an arrow points down, marked weight. A dashed arrow along the path, "
       "marked push of the hand, is crossed out.")


def wrong(c, p, v, words, pos, gap=3):
    """A wrong force: a dashed arrow from p along v with its words, crossed out at its middle."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    ph.force(c, p, v, color="ink", dash="dashed")
    cross(c, tuple(p + 0.55 * v))
    c.text(tuple(p + v), words, pos=pos, gap=gap)


@figure("s14-08-fbd-errors", size=(5.3, 1.9), panels=3, ratios=(1.0, 1.0, 1.0), alt=ALT)
def fbd_errors(a, b, c):
    ph.ground(a, -0.6, 0.6, 0.0)
    ph.block(a, (0.0, 0.06), 0.36, 0.12)
    m = np.array([-0.06, 0.06])
    open_arrow(a, (-0.2, 0.8), (0.2, 0.8), color="ink", w=0.03, head=0.12)
    a.label((0.2, 0.8), r"\mathbf{v}", pos="right", gap=3)
    ph.force(a, m, (0.0, -F), kind="weight")
    ph.force(a, m, (0.0, F), kind="normal")
    a.text(tuple(m + (0.0, -F)), "weight", pos="below", gap=2, color="series1")
    a.text(tuple(m + (0.0, F)), "push of the ice", pos="above", gap=2, color="series3")
    wrong(a, (0.18, 0.06), (0.32, 0.0), "force of motion", "above", gap=9)

    table(b, -0.85, 0.85, 0.0, leg=0.18)
    mb = book(b, -0.25, 0.0, w=0.5, h=0.12)
    ph.force(b, mb - (0.15, 0.0), (0.0, -F), kind="weight")
    ph.force(b, (mb[0] + 0.02, 0.0), (0.0, F), kind="normal")
    b.text(tuple(mb + (-0.15, -F)), "weight", pos="left", gap=3, color="series1")
    b.text((mb[0] + 0.02, F), "push of the table", pos="above", gap=2, color="series3")
    wrong(b, (mb[0] + 0.22, 0.0), (0.0, -F), "book on table", "below")

    s = np.linspace(-0.55, 0.5, 40)
    c.path(np.stack([s, 0.3 - 1.1 * (s - 0.15) ** 2], axis=1), color="ink", width=style.CONSTR, dash="dashed")
    pb = np.array([-0.2, 0.3 - 1.1 * 0.35 ** 2])
    slope = -2.2 * (pb[0] - 0.15)
    u = np.array([1.0, slope]) / np.hypot(1.0, slope)
    n = np.array([-u[1], u[0]])
    ph.ball(c, tuple(pb), r=0.06)
    v0 = pb - 0.18 * n
    open_arrow(c, tuple(v0), tuple(v0 + 0.32 * u), color="ink", w=0.03, head=0.12)
    c.label(tuple(v0 + 0.32 * u), r"\mathbf{v}", pos="right", gap=3)
    ph.force(c, pb, (0.0, -F), kind="weight")
    c.text(tuple(pb + (0.0, -F)), "weight", pos="right", gap=3, color="series1")
    wrong(c, pb + 0.06 * u, 0.34 * u, "push of the hand", "above")
