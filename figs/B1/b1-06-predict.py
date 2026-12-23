"""B1, Chapter 6, fig:cok-predict, the Predict box. Two eggs of the same shape in a pot of boiling water; the right
egg is twice as wide as the left one, so it has eight times the mass. The small egg is cooked through in 5 minutes;
the question mark asks for the time of the large one. The drawing is not to scale."""

import math

from phb.figlib import figure

ALT = ("A pot of water seen from the side, with bubbles rising. A small egg lies on the bottom on the left with the "
       "label 5 min, and an egg twice as wide lies on the right with a question mark. Under the eggs, their widths "
       "are marked d and 2d.")


def egg(cx, cy, w, n=120):
    """The outline of an egg of width w lying on its side, the blunt end to the right."""
    a, b = w * 0.65, w / 2
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        pts.append((cx + a * math.cos(t), cy + b * math.sin(t) * (1 + 0.12 * math.cos(t))))
    return pts


@figure("b1-06-predict", size=(3.7, 2.3), alt=ALT)
def predict(c):
    x0, x1, y0, y1 = 0.0, 5.4, 0.0, 3.0
    c.region([(x0, y0), (x1, y0), (x1, 2.6), (x0, 2.6)], color="accent", k=0.88)
    c.polyline([(x0 - 0.15, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (x1 + 0.15, y1)], color="ink", width=1.2)
    c.segment((x0, 2.6), (x1, 2.6), color="accent", width=0.6)
    for p, r in (((0.5, 1.7), 0.08), ((0.8, 2.2), 0.06), ((2.1, 2.0), 0.07), ((4.9, 1.9), 0.08), ((3.4, 2.35), 0.06)):
        c.circle(p, r, color="accent", width=0.5)
    c.polygon(egg(1.25, 0.52, 1.0), fill="white", color="ink", width=1.0)
    c.polygon(egg(3.75, 1.04, 2.0), fill="white", color="ink", width=1.0)
    c.text((1.25, 0.52), "5 min")
    c.label((3.75, 1.04), "?", size="large")
    c.segment((0.6, -0.25), (1.9, -0.25), color="muted", width=0.5)
    c.label((1.25, -0.25), "d", pos="below")
    c.segment((2.45, -0.25), (5.05, -0.25), color="muted", width=0.5)
    c.label((3.75, -0.25), "2d", pos="below")
    c.view(-0.3, 5.7, -0.75, 3.1)
