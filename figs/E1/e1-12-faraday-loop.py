"""E1, Chapter 12, fig:mxw-faraday-loop. Faraday's law (eq:mxw-int-faraday) on a loop C in space, seen from a little
above. A uniform B points up and grows. The normal n of the surface goes with the direction of C by the right-hand
rule (anticlockwise seen from above). E goes round C the other way, clockwise seen from above: the minus sign. (a) A
flat surface on C. (b) A bag on the same C: the flux of B through it is the same, because the flat surface and the
bag close a region and no flux of B leaves it (eq:mxw-int-no-monopole)."""

import numpy as np
from _e1_12 import hloop, hloop_arrow

from phb.figlib import FULL, figure, style, tint

ALT = ("Two panels, each with a horizontal loop C seen from a little above. Upward arrows of a magnetic field "
       "that grows pass through it. Arrow heads on the loop show the electric field going round clockwise as seen "
       "from above. (a) The loop carries a flat shaded surface with a short normal arrow n that points up. (b) The "
       "same loop carries a shaded bag that hangs below it, and the arrows of B pass through the bottom of the "
       "bag instead.")

CTR = (0.0, 0.15)
R = 1.0
K = 0.35
XS = (-0.75, -0.4, 0.4, 0.75)


def field(c, y0):
    for x in XS:
        c.arrow((x, y0), (x, 1.05), color="accent")
    c.label((0.75, 1.05), r"\mathbf{B}", pos="right", color="accent")
    c.text((1.25, 0.75), "grows", color="accent", size="footnotesize")


def loop(c):
    hloop(c, CTR, R, k=K, color="ink")
    for ang in (270, 20):
        hloop_arrow(c, CTR, R, ang, k=K, ccw=False)
    c.label((CTR[0] - R, CTR[1]), "C", pos="left")
    c.label((0, CTR[1] - K * R), r"\mathbf{E}", pos="below")


@figure("e1-12-faraday-loop", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def faraday_loop(a, b):
    for p in (a, b):
        p.view(-1.6, 1.6, -1.25, 1.25)

    hloop(a, CTR, R, k=K, color="ink", fill="muted")
    field(a, -0.75)
    loop(a)
    a.arrow(CTR, (CTR[0], CTR[1] + 0.5), color="mutedtext", width=style.CTRL)
    a.label((CTR[0], CTR[1] + 0.5), r"\hat{\mathbf{n}}", pos="above", color="mutedtext")
    a.caption = "a flat surface on C"

    t = np.linspace(0, np.pi, 61)
    bag = np.stack([CTR[0] + R * np.cos(t), CTR[1] - 1.0 * np.sin(t)], axis=1)
    rim = np.stack([CTR[0] + R * np.cos(t[::-1]), CTR[1] + K * R * np.sin(t[::-1])], axis=1)
    b.path(np.vstack([bag, rim]), color="muted", width=style.VECTOR, closed=True, fill=tint("muted", 0.82))
    b.path(bag, color="ink", width=style.VECTOR)
    field(b, -1.15)
    loop(b)
    b.caption = "a bag on the same C"
