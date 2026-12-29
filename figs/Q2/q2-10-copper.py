"""Q2, Chapter 10, fig:idp-copper. The X-ray of copper with a hole in 1s, and the one that never comes. Not to scale.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two pictures with the levels 1s, 2s and 2p of copper. Picture a: 1s has one electron and one empty place. An arrow leads "
       "from 2p down to the empty place, and a wave leaves with 8.04 kiloelectronvolts. Picture b: 1s has two electrons. A "
       "red electron comes from above. A dashed arrow leads from it down to 1s and ends at a cross. The wave with 7.73 "
       "kiloelectronvolts is dashed.")
LEVELS = (("1s", 0.0, 2), ("2s", 1.75, 2), ("2p", 2.15, 6))


def levels(c, hole):
    for name, y, n in LEVELS:
        c.segment((0, y), (3.0, y), color="ink", width=style.VECTOR)
        c.label((-0.08, y), rf"\mathrm{{{name}}}", pos="left", gap=3)
        for i in range(n):
            x = 1.5 + 0.36 * (i - (n - 1) / 2)
            c.point((x, y), color="ink", r=2.6, hollow=hole and name == "1s" and i == 1)


def wave(c, y, dash):
    pts = [(3.35 + 0.012 * i, y + 0.12 * math.sin(2 * math.pi * i / 20)) for i in range(91)]
    c.path(pts, color="accent", width=style.VECTOR, dash=dash)
    c.arrow((4.43, y), (4.72, y), color="accent", width=style.VECTOR)


@figure("q2-10-copper", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def copper(a, b):
    levels(a, True)
    levels(b, False)
    a.arrow((1.68, 2.04), (1.68, 0.14), color="accent", width=style.VECTOR)
    wave(a, 1.0, "solid")
    a.text((4.0, 1.22), "8.04 keV", pos="above", size="footnotesize", gap=3)
    b.point((2.75, 3.0), color="accent", r=2.6)
    b.text((2.85, 3.0), "new electron", pos="right", size="footnotesize", gap=4)
    b.arrow((2.75, 2.88), (2.75, 0.3), color="accent", width=style.VECTOR, dash="dashed")
    for s in (1, -1):
        b.segment((2.62, 0.17 - 0.13 * s), (2.88, 0.17 + 0.13 * s), color="accent", width=style.CURVE)
    wave(b, 1.0, "dashed")
    b.text((4.0, 1.22), "7.73 keV", pos="above", size="footnotesize", gap=3)
    for c in (a, b):
        c.view(-0.6, 5.0, -0.25, 3.3)
    a.caption, b.caption = "a hole in 1s", "1s is full"
