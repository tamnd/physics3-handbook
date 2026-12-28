"""M3, Chapter 4, fig:noe-shift. Three bodies joined by springs (grey), and the same system shifted by epsilon n
(ink). Not to scale."""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

P = [np.array(p) for p in ((0.0, 0.0), (1.3, 0.15), (0.55, 0.95))]
S = np.array([0.75, 0.45])
RB = 0.13
ALT = ("Three balls joined by three springs in a triangle, drawn in grey. The same triangle of balls and springs is "
       "drawn again in black, moved up and to the right. An arrow labelled epsilon n goes from one grey ball to "
       "its black copy.")


def system(a, shift, color, fill):
    q = [p + shift for p in P]
    for i, j in ((0, 1), (1, 2), (2, 0)):
        u = (q[j] - q[i]) / np.linalg.norm(q[j] - q[i])
        ph.spring(a, q[i] + RB * u, q[j] - RB * u, coils=5, width=0.12, color=color)
    for p in q:
        ph.ball(a, p, r=RB, color=color, fill=fill, k=0.75)


@figure("m3-04-shift", size=(3.4, 2.2), alt=ALT)
def shift(a):
    system(a, np.zeros(2), "muted", "muted")
    system(a, S, "ink", "series1")
    a.arrow(P[0] + 0.1 * S / np.linalg.norm(S), P[0] + S - RB * S / np.linalg.norm(S), color="series2",
            label=r"\varepsilon\mathbf{n}", pos="below right", at=0.5)
