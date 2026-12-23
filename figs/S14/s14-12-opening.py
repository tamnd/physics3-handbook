"""S14, Chapter 12, fig:spr-opening (index.md). Two things that are pulled tight. (a) A lift car hangs from a steel
cable in its shaft; the forces on the car are the pull of the cable, up, at the top of the car, and its weight, down,
from its middle, with the same length (the car at rest). (b) A guitar string runs from a tuning peg on the head, along
the neck, to the bridge on the body; the forces on the string are the pull of the peg, to the left, and the pull of the
bridge, to the right, with the same length. No numbers.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A lift car hangs from a cable; the cable runs up to a wheel under a beam. An arrow from the "
       "top of the car points up along the cable, marked pull of the cable. An arrow of the same length from the middle "
       "of the car points down, marked weight. (b) A guitar seen from the front, lying on its side: a round body on "
       "the right, a long neck to the left, and a head with a tuning peg at the far left. One string runs from the peg "
       "to the bridge on the body. Under the guitar, the words on the string stand under a line. An arrow at its left "
       "end points left, marked pull of the peg, and one at its right end points right, marked pull of the bridge.")


@figure("s14-12-opening", size=(5.25, 2.5), panels=2, ratios=(0.8, 1.75), alt=ALT)
def opening(a, b):
    a.caption = "lift"
    top = 2.0
    ph.ceiling(a, -0.45, 0.45, 2.25)
    ph.pulley(a, (0.0, top), r=0.12, support=(0.0, 2.25))
    w, h = 0.9, 1.0
    yb = 0.2
    a.path([(-w / 2, yb), (w / 2, yb), (w / 2, yb + h), (-w / 2, yb + h)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!15")
    roof = np.array([0.0, yb + h])
    a.path([tuple(roof), (0.0, top - 0.12)], color="ink", width=style.CTRL)
    F = 0.42
    ph.force(a, roof, (0.0, F), kind="tension")
    a.text((0.04, yb + h + F - 0.06), "pull of the cable", pos="right", gap=3, color="series4")
    a.text((-0.04, yb + h + 0.25), "cable", pos="left", gap=3)
    mid = np.array([0.0, yb + h / 2])
    ph.force(a, mid, (0.0, -F), kind="weight")
    a.point(tuple(mid), r=1.6)
    a.text((0.04, yb + h / 2 - F + 0.06), "weight", pos="right", gap=3, color="series1")
    a.view(-0.6, 1.45, 0.0, 2.35)

    b.caption = "guitar string"
    t = np.radians(np.linspace(0, 360, 73))
    yc = 1.15
    body = [(2.35 + 0.5 * np.cos(u) * (1.0 + 0.12 * np.cos(u)), yc + 0.55 * np.sin(u) * (1.0 - 0.18 * np.cos(2 * u)))
            for u in t]
    b.path(body, color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    b.circle((2.15, yc), 0.14, color="ink", width=style.CTRL, fill="white")
    b.path([(0.3, yc - 0.06), (1.88, yc - 0.06), (1.88, yc + 0.06), (0.3, yc + 0.06)], color="ink",
           width=style.CTRL, closed=True, fill="muted!40")
    b.path([(0.0, yc - 0.09), (0.3, yc - 0.06), (0.3, yc + 0.06), (0.0, yc + 0.09)], color="ink",
           width=style.CTRL, closed=True, fill="muted!40")
    b.circle((0.06, yc + 0.17), 0.05, color="ink", width=style.CTRL, fill="white")
    b.path([(0.06, yc), (0.06, yc + 0.12)], color="ink", width=style.CTRL)
    b.path([(2.58, yc - 0.12), (2.65, yc - 0.12), (2.65, yc + 0.12), (2.58, yc + 0.12)], color="ink",
           width=style.CTRL, closed=True, fill="ink!60")
    b.path([(0.06, yc), (2.58, yc)], color="ink", width=style.CTRL)
    for xf in np.linspace(0.5, 1.75, 6):
        b.path([(xf, yc - 0.06), (xf, yc + 0.06)], color="muted", width=style.CONSTR)
    b.text((0.06, yc + 0.22), "peg", pos="above", gap=2)
    b.path([(2.64, yc + 0.13), (2.97, yc + 0.58)], color="muted", width=style.CONSTR)
    b.text((2.97, yc + 0.58), "bridge", pos="right", gap=2)

    ys = 0.12
    x0, x1 = 0.06, 2.62
    b.path([(x0, ys), (x1, ys)], color="ink", width=style.VECTOR)
    F = 0.3
    ph.force(b, (x0, ys), (-F, 0.0), kind="tension")
    ph.force(b, (x1, ys), (F, 0.0), kind="tension")
    b.text((x0 - F, ys + 0.04), "pull of the peg", pos="above right", gap=2, color="series4")
    b.text((x1 + F, ys + 0.04), "pull of the bridge", pos="above left", gap=2, color="series4")
    b.text((0.5 * (x0 + x1), ys), "on the string", pos="below", gap=4)
    b.view(-0.35, 3.5, -0.15, 1.75)
