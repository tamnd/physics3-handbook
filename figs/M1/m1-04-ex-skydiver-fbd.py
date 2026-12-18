"""M1, Chapter 4, fig:ex-skydiver-fbd. The worked example of the skydiver and the raindrop at their terminal speeds.

Not to the same scale. (a) The skydiver of 80 kg falls flat: her weight 80 x 9.81 = 785 N down, and an equal drag up.
(b) The raindrop of 2 mm, of mass 998 pi (2e-3)^3/6 = 4.18e-6 kg: its weight 4.1e-5 N down, and an equal drag up.
A short ink arrow beside each body shows its velocity, down.
"""

import math

from _m1_04 import BODY, DRAG, G, WEIGHT, body_dot, force

from phb.figlib import WIDE, figure, style, tint

W1 = 80 * G
W2 = 998 * math.pi * (2.0e-3) ** 3 / 6 * G
assert round(W1) == 785 and abs(W2 - 4.10e-5) < 0.01e-5
L = 1.3

ALT = ("Two free-body diagrams. Left: a skydiver seen from the side, lying flat with arms and legs spread, with an arrow "
       "down for her weight, 785 newtons, and an arrow of the same length up for the drag. Right: a small round "
       "raindrop with an arrow down for its weight, 4.1 times 10 to the minus 5 newtons, and an arrow of the same "
       "length up for the drag. A short arrow beside each body shows that it moves down.")


@figure("m1-04-ex-skydiver-fbd", size=(WIDE, 2.6), panels=2, alt=ALT)
def skydiver(a, b):
    # (a) a flat body: a torso, a head, arms and legs spread
    skin = tint("series3", 0.75)
    a.rounded_rect(-0.55, -0.13, 0.35, 0.13, 0.1, fill=skin, color="ink", width=style.CTRL)
    a.circle((0.55, 0.0), 0.15, fill=skin, color="ink", width=style.CTRL)
    for p, q in (((0.25, 0.08), (0.65, 0.42)), ((-0.45, 0.06), (-0.95, 0.32))):
        a.segment(p, q, color="ink", width=style.VECTOR)
    o = (0, 0)
    body_dot(a, o, r=0.05)
    force(a, (0, 0.13), (0, L), "\\mathbf{F}_D", color=DRAG, pos="right")
    force(a, (0, -0.13), (0, -L), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    a.label((0, -0.13 - L / 2), "785\\,\\mathrm{N}", pos="left", size="footnotesize", color=WEIGHT)
    a.arrow((-1.2, -0.4), (-1.2, -1.1), color="ink", width=style.VECTOR, label="\\mathbf{v}", pos="left")

    # (b) a raindrop, drawn as a small sphere
    b.circle((0, 0), 0.13, fill=tint("series3", 0.6), color="ink", width=style.CTRL)
    body_dot(b, (0, 0), r=0.04)
    force(b, (0, 0.13), (0, L), "\\mathbf{F}_D", color=DRAG, pos="right")
    force(b, (0, -0.13), (0, -L), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    b.label((0, -0.13 - L / 2), "4.1\\times10^{-5}\\,\\mathrm{N}", pos="left", size="footnotesize", color=WEIGHT)
    b.arrow((0.75, -0.4), (0.75, -1.1), color="ink", width=style.VECTOR, label="\\mathbf{v}", pos="right")
