"""M2, Chapter 1, fig:sho-phase-family. Four motions with one amplitude and period and phi = 0, pi/2, pi, 3pi/2.

x = A cos(2 pi t/T - phi) in four rows on one time axis, t from 0 to 1.5 T. A dot marks the first crest of each
row, at t = phi/omega0 = (phi/2pi) T; the dots step to the right by T/4 from row to row.
"""

import math

from _m2_01 import X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHIS = [(0, "0"), (math.pi / 2, "\\pi/2"), (math.pi, "\\pi"), (3 * math.pi / 2, "3\\pi/2")]
ALT = ("Four graphs of the position against time stacked above each other on one time axis from 0 to one and a half "
       "periods, labelled phi = 0, pi over 2, pi and 3 pi over 2 from top to bottom. Each is a cosine of the same "
       "height and period. A dot marks the first crest: at t = 0 in the top row, then a quarter period later in each "
       "row below, so the dots lie on a line that slopes down to the right.")


@figure("m2-01-phase-family", size=(FULL, 2.9), alt=ALT)
def family(c):
    h = 0.95
    for k, (phi, lab) in enumerate(PHIS):
        y0 = (3 - k) * h
        f = ph.Frame(c, (0, 1.5), (-1, 1), box=(0, y0 - 0.36, 6.0, y0 + 0.36))
        c.segment(f(0, 0), f(1.5, 0), color="muted", width=style.CONSTR)
        f.curve(lambda t, p=phi: math.cos(2 * math.pi * t - p), 0, 1.5, color=X)
        f.point(phi / (2 * math.pi), 1, r=1.8)
        c.label(f(0, 0), f"\\varphi = {lab}", pos="left", gap=6)
    bottom = ph.Frame(c, (0, 1.5), (-1, 1), box=(0, -0.36, 6.0, 0.36))
    for t in (0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5):
        c.segment(bottom(t, -1.35), (bottom(t, 0)[0], 3 * h + 0.42), color="light", width=style.GRID)
    c.path([bottom(0, -1.35), bottom(1.5, -1.35) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    labels = ["0", "T/4", "T/2", "3T/4", "T", "5T/4", "3T/2"]
    for t, lab in zip((0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5), labels):
        c.tick(bottom(t, -1.35), (0, 1))
        c.label(bottom(t, -1.35), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(bottom(1.5, -1.35) + (0.25, 0), "t", pos="right", gap=3)
