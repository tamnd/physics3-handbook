"""R1, Chapter 7, fig:fvc-components. The displacement A = (5, 4) of the ship, in years and light years, on the
diagram of S, read in two frames.

(a) The axes of S: A is 4 light years along x and then 5 years along ct (the dashed steps).
(b) The axes of S' at 0.6c (accent), with ticks at each unit of S' (the events (0.75 k, 1.25 k) on the ct' axis and
(1.25 k, 0.75 k) on the x' axis, eq:std-axes). A is 3.25 units along ct' to the dot at (2.4375, 4.0625) and then
1.25 units along x' (dashed), a step of (1.5625, 0.9375). Both panels have one scale on both axes.
"""

from _r1_05 import axes_moving, axes_st, ticks_st, unboost
from _r1_07 import AP, A, B_FRAME

from phb.figlib import FULL, figure, style

TOP, OVER = 5.6, 0.25
T_STEP = unboost(B_FRAME, 0.0, AP[1])          # 3.25 units along ct'
assert max(abs(T_STEP[0] - 2.4375), abs(T_STEP[1] - 4.0625)) < 1e-12
END = unboost(B_FRAME, AP[0], AP[1])
assert max(abs(END[0] - A[0]), abs(END[1] - A[1])) < 1e-12

ALT = ("Two copies of one spacetime diagram, in years and light years, each with the arrow A from the origin to x "
       "equal to 4 and c t equal to 5. In the first, dashed steps run 4 light years along the x axis and then 5 "
       "years up to the tip of A. In the second, the tilted axes of a frame that moves at 0.6 c are drawn in colour "
       "with ticks at each of their units. A dot marks 3.25 units up the tilted time axis, and a dashed step runs from "
       "it 1.25 units parallel to the tilted space axis, to the tip of A.")


@figure("r1-07-components", size=(FULL, 3.0), panels=2, alt=ALT)
def components(a, b):
    for c in (a, b):
        c.view(-1.0, 5.6, -1.0, TOP + 0.9)
        axes_st(c, -0.6, 4.8, -0.6, TOP, xname="", yname="", over=OVER)
        c.text((4.8 + OVER, 0.0), "$x$ (light years)", pos="below left", gap=3)
        c.text((0.0, TOP + OVER), "$ct$ (years)", pos="right", gap=4)
    ticks_st(a, xs=(2, 4), ys=(2, 4), xlabels=False)
    a.path([(0.0, 0.0), (A[0], 0.0)], color="accent", width=style.CURVE, dash="dashed")
    a.path([(A[0], 0.0), A], color="accent", width=style.CURVE, dash="dashed")
    a.text((A[0] / 2, 0.0), "4", pos="above", color="accent", gap=3)
    a.text((A[0], A[1] / 2), "5", pos="right", color="accent", gap=3)
    ticks_st(b, xs=(), ys=())
    axes_moving(b, B_FRAME, -0.4, TOP - 0.2, -0.4, 4.8, tmarks=(1, 2, 3, 4), xmarks=(1, 2, 3))
    b.point(T_STEP, color="accent", r=2.2)
    b.path([T_STEP, A], color="accent", width=style.CURVE, dash="dashed")
    b.text((0.5 * T_STEP[0], 0.5 * T_STEP[1]), "3.25", pos="left", color="accent", gap=4)
    b.text((T_STEP[0] + 0.7 * (A[0] - T_STEP[0]), T_STEP[1] + 0.7 * (A[1] - T_STEP[1])), "1.25", pos="above",
           color="accent", gap=4)
    for c in (a, b):
        c.path([(0.0, 0.0), A], color="ink", width=style.VECTOR, arrow="->")
        c.text((0.62 * A[0], 0.62 * A[1]), "$A$", pos="below right", gap=3)
        c.point((0.0, 0.0), color="ink", r=2.2)
    a.caption = "the axes of $S$"
    b.caption = "the axes of $S'$ at $0.6c$"
