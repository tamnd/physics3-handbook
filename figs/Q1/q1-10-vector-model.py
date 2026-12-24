"""Q1, Chapter 10, fig:stg-vector-model. The vector model of space quantization in units of hbar: the angular momentum
L has the length sqrt(l(l+1)) and the component m_l along z (eq:stg-lz). (a) l = 1: a circle of radius sqrt(2) and
three arrows; (b) l = 2: a circle of radius sqrt(6) and five arrows. Each arrow tip carries a dashed ellipse, the
cone of all directions with the same m_l seen from the side, flattened to 0.18 of its radius. The program checks the
angles between L and the axis: 45, 90 and 135 degrees for l = 1; 35.26, 65.91, 90, 114.09 and 144.74 for l = 2.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels with a vertical axis labelled z and horizontal dashed lines at whole multiples of hbar. Panel a, "
       "l = 1: a circle of radius 1.41 hbar and three arrows from the origin to the circle, ending on the lines m l = "
       "1, 0 and minus 1. Panel b, l = 2: a circle of radius 2.45 hbar and five arrows ending on the lines m l = 2, 1, "
       "0, minus 1 and minus 2. Each arrow tip has a short dashed ellipse around the axis showing the cone on which the "
       "arrow can lie.")


def angles(l):
    return [math.degrees(math.acos(m / math.sqrt(l * (l + 1)))) for m in range(l, -l - 1, -1)]


assert [round(x, 2) for x in angles(1)] == [45.0, 90.0, 135.0]
assert [round(x, 2) for x in angles(2)] == [35.26, 65.91, 90.0, 114.09, 144.74]


def model(c, l):
    r = math.sqrt(l * (l + 1))
    c.circle((0, 0), r, color="muted", width=style.CTRL)
    c.arrow((0, -r - 0.5), (0, r + 0.6), color="ink", width=style.AXIS, label="z", pos="right")
    for m in range(-l, l + 1):
        x = math.sqrt(r * r - m * m)
        c.segment((-r - 0.3, m), (r + 0.3, m), color="muted", width=style.CONSTR, dash="dashed")
        ph.ellipse(c, (0, m), x, 0.18 * x, color="muted", width=style.CONSTR, dash="dashed")
        c.arrow((0, 0), (x, m), color="accent", width=style.VECTOR)
        sign = "-" if m < 0 else ""
        c.label((r + 0.3, m), rf"m_l = {sign}{abs(m)}", pos="right", size="footnotesize", gap=3)
        c.label((-r - 0.3, m), rf"{m}\hbar" if abs(m) > 1 else {1: r"\hbar", 0: "0", -1: r"-\hbar"}[m], pos="left",
                size="footnotesize", gap=3)
    c.point((0, 0), color="ink", r=1.3)
    c.label((0.55 * r, -r - 0.35), rf"|\mathbf{{L}}| = \sqrt{{{l * (l + 1)}}}\,\hbar", pos="right", size="footnotesize")


@figure("q1-10-vector-model", size=(FULL, 2.9), panels=2, ratios=(1, 1.4), share=True, alt=ALT)
def vector_model(a, b):
    model(a, 1)
    a.caption = "$l = 1$"
    model(b, 2)
    b.caption = "$l = 2$"
