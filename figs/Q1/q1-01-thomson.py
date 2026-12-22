"""Q1, Chapter 1, fig:cri-thomson. Thomson's model of the atom (1904), a sketch not to scale: a sphere of positive
charge with six electrons inside, one moved from its place, oscillating and sending out light."""

import math

from phb.figlib import figure, style

ALT = ("A shaded circle, the sphere of positive charge, with six small dots for electrons inside it. One "
       "electron is drawn moved from its place, with a double arrow for its oscillation and wavy lines for the "
       "light it sends out.")
SIX = [(0.45 * math.cos(math.radians(a)), 0.45 * math.sin(math.radians(a))) for a in range(30, 390, 60)]


@figure("q1-01-thomson", size=(3.1, 2.0), alt=ALT)
def thomson(c):
    c.circle((0, 0), 1.0, color="accent", fill="accent!15", width=style.VECTOR)
    for k, p in enumerate(SIX):
        q = p if k else (p[0] + 0.25, p[1] + 0.05)
        c.circle(q, 0.07, color="ink", fill="ink", width=style.CTRL)
    q = (SIX[0][0] + 0.25, SIX[0][1] + 0.05)
    c.arrow((q[0] - 0.25, q[1] - 0.18), (q[0] + 0.2, q[1] - 0.18), color="ink", width=style.CTRL, both=True)
    for k in range(3):
        x0 = 1.15 + 0.0 * k
        y0 = 0.55 - 0.45 * k
        pts = [(x0 + 0.6 * s / 40, y0 + 0.06 * math.sin(2 * math.pi * 3 * s / 40)) for s in range(41)]
        c.path(pts, color="accent", width=style.CTRL)
    c.text((0, -1.05), "positive charge", pos="below", size="footnotesize")
    c.text((-1.1, 0.6), "electrons", pos="left", size="footnotesize")
    c.segment((-1.08, 0.6), (SIX[2][0] - 0.08, SIX[2][1]), color="muted", width=style.CTRL)
    c.text((1.85, 0.1), "light", pos="right", size="footnotesize")
