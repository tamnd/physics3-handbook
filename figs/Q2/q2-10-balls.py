"""Q2, Chapter 10, fig:idp-balls. Two balls with paths, and two electrons with waves that overlap. A sketch.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Picture a: two balls come from the left and the right, bounce off each other in the middle and leave to the top and the "
       "bottom. Both paths are drawn, one in red and one in black. Picture b: two arrows point into a grey cross-shaped "
       "region from the left and the right, and two arrows leave it at the top and the bottom. There are no paths inside.")


def path(s, n=60):
    out = []
    for i in range(n + 1):
        t = 2 * i / n - 1
        w = math.sqrt(t * t + 0.05)
        out.append((s * (w - t) * 0.86 + s * 0.13, s * (w + t) * 0.86 + s * 0.13))
    return out


@figure("q2-10-balls", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def balls(a, b):
    for s, color in ((-1, "accent"), (1, "ink")):
        p = path(s)
        a.path(p[4:-5], color=color, width=style.VECTOR)
        a.arrow(p[-6], p[-2], color=color, width=style.VECTOR)
        a.circle(p[3], 0.13, color=color, width=style.VECTOR, fill=color)
        a.circle((s * 0.17, s * 0.17), 0.13, color=color, width=style.AXIS, dash="dashed")
    rim = []
    for i in range(181):
        t = 2 * math.pi * i / 180
        r = 0.42 + 1.25 * abs(math.cos(2 * t)) ** 3
        rim.append((r * math.cos(t), r * math.sin(t)))
    b.region(rim, color="ink", k=0.82)
    b.region([(0.62 * x, 0.62 * y) for x, y in rim], color="ink", k=0.68)
    for s in (1, -1):
        b.arrow((2.35 * s, 0), (1.75 * s, 0), color="ink", width=style.VECTOR)
        b.arrow((0, 1.75 * s), (0, 2.05 * s), color="ink", width=style.VECTOR)
    for c in (a, b):
        c.view(-2.5, 2.5, -2.1, 2.1)
    a.caption, b.caption = "two balls", "two electrons"
