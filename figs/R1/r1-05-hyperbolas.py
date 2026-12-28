"""R1, Chapter 5, fig:std-hyperbolas, eq:std-hyperbola and der:std-tangent. The hyperbolas that calibrate the axes, on
the diagram of S with x and ct in metres.

The upper branch c^2t^2 - x^2 = 1 and the two side branches x^2 - c^2t^2 = 1, with the two rays of light (dashed) as
asymptotes. The axes of S (ink), of a frame at 0.6c (accent) and of a frame at -0.6c (thin ink). Dots at the first
metre of each axis: (0, 1) and (1, 0) for S, (0.75, 1.25) and (1.25, 0.75) at 0.6c, (-0.75, 1.25) and (1.25, -0.75)
at -0.6c. The tangent at (0.75, 1.25), ct - 0.6 x = 0.8, runs parallel to the x' axis (the line ct' = 1).
"""

from _r1_05 import axes_st, hyperbola_side, hyperbola_up, light, ticks_st, unboost

from phb.figlib import FULL, figure, style

B = 0.6
UT = unboost(B, 0.0, 1.0)     # (0.75, 1.25)
UX = unboost(B, 1.0, 0.0)     # (1.25, 0.75)
assert max(abs(UT[0] - 0.75), abs(UT[1] - 1.25), abs(UX[0] - 1.25), abs(UX[1] - 0.75)) < 1e-12
assert abs((UT[1] - B * UT[0]) - 0.8) < 1e-12

ALT = ("A spacetime diagram with x across and c t up in metres. Two grey dashed rays of light cross at the origin. "
       "An upper hyperbola bends around the origin above it, through c t equal to 1 on the time axis, and nears "
       "both rays. Two side hyperbolas bend around it to the right and to the left, through x equal to 1 and "
       "minus 1. The axes of a frame at 0.6 c, in colour, and of a frame at minus 0.6 c, thin, pass the origin. "
       "Dots mark where each time axis meets the upper hyperbola and each space axis meets a side hyperbola. At "
       "the dot on the time axis of the frame at 0.6 c a short line touches the upper hyperbola, parallel to the "
       "space axis of that frame.")


@figure("r1-05-hyperbolas", size=(FULL, 2.9), alt=ALT)
def hyperbolas(c):
    c.view(-3.0, 3.4, -1.45, 2.95)
    light(c, (-1.3, -1.3), (2.6, 2.6))
    light(c, (1.3, -1.3), (-2.6, 2.6))
    axes_st(c, -2.7, 2.7, -1.3, 2.5)
    ticks_st(c, xs=(-2, 2), ys=(-1, 2))
    hc = dict(color="ink", width=style.CURVE)
    hyperbola_up(c, -2.3, 2.3, **hc)
    hyperbola_side(c, -1.3, 2.3, sign=1.0, **hc)
    hyperbola_side(c, -1.3, 2.3, sign=-1.0, **hc)
    for beta, color, w in ((B, "accent", style.CURVE), (-B, "ink", style.VECTOR)):
        c.path([(beta * -1.3, -1.3), (beta * 2.6, 2.6)], color=color, width=w)
        x0, x1 = (-1.3 / B, 2.7) if beta > 0 else (-2.7, 1.3 / B)
        c.path([(x0, beta * x0), (x1, beta * x1)], color=color, width=w)
    c.label((B * 2.6, 2.6), "0.6c", pos="above", color="accent", gap=3)
    c.label((-B * 2.6, 2.6), "-0.6c", pos="above", gap=3)
    c.path([(0.0, 0.8), (1.7, 0.8 + B * 1.7)], color="accent", width=style.CTRL, dash="dashed")
    for p, color in (((0.0, 1.0), "ink"), ((1.0, 0.0), "ink"), (UT, "accent"), (UX, "accent"),
                     ((-UT[0], UT[1]), "ink"), ((UX[0], -UX[1]), "ink")):
        c.point(p, color=color, r=2.2)
