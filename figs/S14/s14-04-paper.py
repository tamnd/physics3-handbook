"""S14, Chapter 4, fig:ffa-paper. A book and a sheet of paper dropped together from the same height, at the instant
when the book lands (a drawing, not a measurement).

(a) A flat sheet: it is still high, tilted, and slides to the side. (b) The same sheet crumpled into a ball: it is just
above the floor. (c) The flat sheet on top of the book: it lands with the book. A dashed line marks the start height.
"""

import numpy as np

from _s14_04b import book

from phb.figlib import figure, style
from phb.figlib import physics as ph

START = 1.6

ALT = ("Three drawings of a book and a sheet of paper dropped from the same height, a dashed line, at the instant "
       "when the book lands on the floor. (a) A flat sheet is still high up, tilted, near the start line. (b) A "
       "crumpled ball of paper is just above the floor beside the book. (c) A flat sheet lies on top of the book on "
       "the floor.")


def scene(c, words):
    ph.ground(c, -0.45, 1.25, y=0.0)
    c.path([(-0.45, START), (1.25, START)], color="muted", width=style.CTRL, dash="dashed")
    book(c, -0.25, 0.0, w=0.55, h=0.14)
    c.text((0.4, -0.12), words, pos="below", gap=2)


def crumpled(c, p, r=0.1):
    t = np.linspace(0, 2 * np.pi, 15)[:-1]
    rr = r * (1 + 0.18 * np.cos(5 * t) + 0.1 * np.sin(3 * t))
    pts = [(p[0] + q * np.cos(a), p[1] + q * np.sin(a)) for q, a in zip(rr, t)]
    c.polygon(pts, fill="accent!25", color="ink", width=style.CTRL)
    c.path([(p[0] - 0.5 * r, p[1]), (p[0], p[1] + 0.3 * r), (p[0] + 0.4 * r, p[1] - 0.2 * r)], color="ink",
           width=style.AXIS)


def sheet(c, p, q):
    c.path([p, q], color="accent", width=2.2)


@figure("s14-04-paper", size=(5.1, 1.9), panels=3, alt=ALT)
def paper(a, b, d):
    scene(a, "flat sheet")
    sheet(a, (0.55, 1.25), (1.05, 1.08))
    scene(b, "crumpled sheet")
    crumpled(b, (0.75, 0.16))
    scene(d, "sheet on the book")
    sheet(d, (-0.27, 0.155), (0.32, 0.155))
    for c in (a, b, d):
        c.text((-0.45, START), "start", pos="above right", gap=2)
