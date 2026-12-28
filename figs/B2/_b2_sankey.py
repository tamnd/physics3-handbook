"""B2: the bands of a Sankey diagram drawn to scale, shared by the node figures of Chapter 1 (b2-01-node,
b2-01-ex-refinery, b2-01-lab-sankey). k is the drawing units for one unit of energy; a band of v units is v * k wide.
A ribbon runs from one node to the next with a smooth S, and a grey band of rejected energy turns up out of a node."""

from __future__ import annotations

import math

import numpy as np


class Bands:
    def __init__(self, c, k: float, r: float = 0.1, nw: float = 0.07):
        self.c, self.k, self.r, self.nw = c, k, r, nw

    def ribbon(self, x0, y0, x1, y1, v, color, k=0.45):
        """A band of v from the top y0 at x0 to the top y1 at x1."""
        w = v * self.k
        t = np.linspace(0, 1, 32)
        s = 3 * t ** 2 - 2 * t ** 3
        xs = x0 + (x1 - x0) * t
        top = list(zip(xs, y0 + (y1 - y0) * s))
        bot = list(zip(xs[::-1], (y0 - w + (y1 - y0) * s)[::-1]))
        self.c.region(top + bot, color=color, k=k, edge=color, width=0.25)

    def turn_up(self, x, y, v, top):
        """A grey band of v that leaves a node at x with its top at y and turns up to the height top. Gives back
        the x of the middle of the band where it ends."""
        w, r = v * self.k, self.r
        a = np.linspace(-math.pi / 2, 0, 20)
        cy = y + r
        outer = [(x + (r + w) * math.cos(t), cy + (r + w) * math.sin(t)) for t in a]
        inner = [(x + r * math.cos(t), cy + r * math.sin(t)) for t in a[::-1]]
        self.c.region(outer + [(x + r + w, top), (x + r, top)] + inner, color="muted", k=0.7, edge="muted",
                      width=0.25)
        return x + r + w / 2

    def node(self, x, y, v):
        """A black bar as tall as v, with its top at y."""
        self.c.region([(x, y - v * self.k), (x + self.nw, y - v * self.k), (x + self.nw, y), (x, y)], color="ink",
                      k=0.0)
