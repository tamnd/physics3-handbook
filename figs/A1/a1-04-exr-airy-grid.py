"""A1, Chapter 4, fig:tel-exr-airy-grid. The method of @exr:tel-airy-grid: (a) a square grid of points on a round
opening of diameter D, each a source of waves (Huygens); (b) in the direction theta, the wave from the point at the
height y along the opening has the extra path y sin(theta) towards the far screen. Panel (a) has 21 points across
the diameter on a grid of step D/20 and keeps those inside the circle: 317 points, a count the program checks. Not to
scale.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

M = 20
G = np.arange(-M // 2, M // 2 + 1) / M
PTS = [(x, y) for x in G for y in G if x * x + y * y <= 0.25 + 1e-12]
assert len(PTS) == 317
TH = math.radians(25)

ALT = ("Two panels, not to scale. a, a circle of diameter D filled with a square grid of small dots, the points "
       "that send out waves. b, the opening seen edge on as a vertical line, with two parallel rays leaving it at "
       "the angle theta to the axis, one from the centre and one from a point at the height y above it. A dashed "
       "line across the rays and a thick segment along the ray from the centre mark the difference of the two "
       "paths, y sin theta.")


@figure("a1-04-exr-airy-grid", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def airy_grid(a, b):
    a.circle((0, 0), 0.5, color="ink", width=0.8, fill=tint("muted", 0.88))
    for p in PTS:
        a.point(p, r=0.7)
    ph.dimension(a, (-0.5, -0.62), (0.5, -0.62), None)
    a.label((0, -0.62), "D", pos="below", gap=2)
    a.caption = "the grid"
    b.segment((0, -0.6), (0, 0.6), color="ink", width=1.4)
    b.segment((0, 0), (1.4, 0), color="muted", width=style.CONSTR, dash="dashed")
    u = np.array([math.cos(TH), math.sin(TH)])
    x = 0.45
    for y in (0.0, x):
        b.path([(0, y), np.array([0, y]) + 1.3 * u], color="accent", width=0.6, arrow="->")
    foot = x * math.sin(TH) * u                  # on the centre ray, level with the top point across the beam
    b.segment((0, x), foot, color="muted", width=style.CONSTR, dash="dashed")
    b.segment((0, 0), foot, color="ink", width=1.6)
    b.label((0, x), "y", pos="left", gap=2)
    b.angle((0, 0), (1.0, 0), u, r"\theta", r=18)
    b.label(foot / 2, r"y\sin\theta", pos="below right", gap=3)
    b.caption = "the extra path"
