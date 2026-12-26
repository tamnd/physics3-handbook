"""S15, Chapter 4, fig:cen-ex-slide (ex:cen-slide). Left: a smooth slide 3.0 m high (SL_H of _s15_04a.py), drawn
to scale at S units of the drawing for each metre, its curve half a cosine wave between a level top and a level
run-out on the ground, which is the level of zero. The child sits at the top, drawn dashed, and on the run-out, with
the open arrow of the velocity v_2. Right: the bars of K, U_g and E_th at the top and at the bottom, with U_1 =
K_2 = 735.75 J (SL_U), drawn so that the bar of U_g at the top is as high as the slide.
"""

import math

import numpy as np

from _s15_03a import open_arrow
from _s15_04a import SL_H, SL_U, sitter, stage_bars

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.5           # drawing units for each metre
RUN = 3.6         # m, the run of the curved part

ALT = ("Left: a playground slide seen from the side, with a level top, a curve down and a level run-out on hatched "
       "ground marked level of zero. A double arrow beside it, from the ground to the top, is marked 3.0 m. A child "
       "drawn in grey dashes sits at the top. A child drawn solid sits on the run-out, with an open arrow in front, "
       "marked v 2. Right: two groups of three bars, K, U g and E th, headed top and bottom. At the top only U g has "
       "a bar, marked 735.75 J, as high as the slide. At the bottom only K has a bar, also marked 735.75 J. E th has "
       "no bar in either group.")


def slide_y(x):
    """The height (m) of the slide at x (m) from the start of the curve."""
    if x <= 0:
        return SL_H
    if x >= RUN:
        return 0.0
    return SL_H * (1 + math.cos(math.pi * x / RUN)) / 2


@figure("s15-04-ex-slide", size=(5.2, 2.4), alt=ALT)
def ex_slide(c):
    xs = np.linspace(-1.2, RUN + 1.2, 120)
    pts = [(S * x, S * slide_y(x) + 0.04) for x in xs]
    c.path(pts + [(S * xs[-1], 0.0), (S * xs[0], 0.0)], color=None, closed=True, fill="muted!20", layer=1)
    c.path(pts, color="ink", width=style.CURVE)
    ph.ground(c, -0.8, S * (RUN + 1.6), 0.0)
    ph.dimension(c, (-0.75, 0.0), (-0.75, S * SL_H + 0.04), r"3.0\,\mathrm{m}", offset=0.0)
    c.text((-0.8, -0.22), "level of zero", pos="right")
    sitter(c, S * -0.8, S * SL_H + 0.04, s=0.45, dashed=True)
    xb = S * (RUN + 0.4)
    sitter(c, xb, 0.08, s=0.45)
    open_arrow(c, (xb + 0.3, 0.17), (xb + 0.7, 0.17), w=0.03, head=0.1)
    c.label((xb + 0.7, 0.17), r"v_2", pos="right", gap=3)
    k = S * SL_H / SL_U
    xs_b = [3.65, 4.75]
    lab = rf"{SL_U:.2f}\,\mathrm{{J}}"
    stage_bars(c, xs_b, 0.0, [{"Ug": SL_U}, {"K": SL_U}], scale=k, values=[{"Ug": lab}, {"K": lab}],
               heads=("top", "bottom"), head_y=-0.32)
