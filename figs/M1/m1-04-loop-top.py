"""M1, Chapter 4, fig:loop-top. A cart at the top of a vertical loop, on the inside of the track, and its free-body
diagram.

At the top both the weight and the normal force of the track point down, toward the centre of the loop:
F_N + m g = m v^2 / r. The arrows are drawn for r = 5.0 m and v = 10 m/s, where F_N = m (v^2/r - g) = 1.04 m g.
"""

import math

from _m1_04 import BODY, G, NORMAL, WEIGHT, body_dot, force, polar

from phb.figlib import FULL, figure, style

R_LOOP, V = 5.0, 10.0
FN = V ** 2 / R_LOOP / G - 1
assert abs(FN - 1.04) < 0.005

ALT = ("Left: a vertical loop of track, a circle with its centre marked, and a cart on the inside of the track at the "
       "top, upside down. Right: the free-body diagram of the cart at the top: the weight and the normal force of the "
       "track, both pointing down toward the centre of the loop.")


@figure("m1-04-loop-top", size=(FULL, 2.4), panels=2, ratios=(1.0, 0.8), share=False, alt=ALT)
def loop_top(a, b):
    R = 1.6
    a.circle((0, 0), R, color="ink", width=style.VECTOR)
    a.circle((0, 0), R + 0.08, color="ink", width=style.CTRL)
    a.segment((-2.4, -R - 0.08), (2.4, -R - 0.08), color="ink", width=style.VECTOR)
    a.point((0, 0), "\\text{centre}", pos="below", size="footnotesize")
    a.polygon([(-0.32, R - 0.02), (0.32, R - 0.02), (0.28, R - 0.36), (-0.28, R - 0.36)], fill=BODY, color="ink",
              width=style.VECTOR)
    for x in (-0.2, 0.2):
        a.circle((x, R - 0.06), 0.06, fill="ink", color="ink", width=style.CTRL)
    a.segment((0, 0), polar(R, -35), color="muted", width=style.CTRL)
    a.label(polar(R * 0.55, -35), "r", pos="above right", size="footnotesize")
    a.arrow((0.5, R + 0.3), (1.3, R + 0.3), color="ink", width=style.CTRL, label="\\mathbf{v}", pos="right")

    W = 1.4
    body_dot(b, (0, 0))
    force(b, (-0.12, 0), (0, -W), "\\mathbf{F}_g", color=WEIGHT, pos="left")
    force(b, (0.12, 0), (0, -W * FN), "\\mathbf{F}_N", color=NORMAL, pos="right")
    b.arrow((1.1, 0.3), (1.1, -0.9), color="muted", width=style.CTRL)
    b.text((1.2, -0.3), "to the centre", pos="right", size="footnotesize", color="muted")
    b.segment((-0.6, 0.35), (0.6, 0.35), color="muted", width=style.CTRL, dash="dashed")
    b.text((0, 0.35), "track", pos="above", size="footnotesize", color="muted")
