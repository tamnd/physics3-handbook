"""S14, Chapter 10, fig:frc-exr-skid (exr:frc-skid, made up). A level road seen from above, drawn to scale in metres:
a lane 4.6 m wide between two edge lines. Two dark tyre marks, one under each side of the car, start where the wheels
locked and run 32 m (SK_X of _s14_10c) to the front wheels of the car, which stands at their end, facing right. A
dimension line under the road gives the 32 m from the start of the marks to their end.
"""

from _s14_10c import SK_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert SK_X == 32.0

X0, X1 = -3.0, 37.0            # the ends of the road drawn
YR = 2.3                       # half the width of the lane
TR = 0.8                       # half the track of the car: the marks lie at y = +TR and y = -TR
CW, CL, OVER = 1.9, 4.3, 0.9   # the width and the length of the car, and its length in front of the front wheels

ALT = ("A level road seen from above, running from left to right between two edge lines. Two dark straight marks run "
       "side by side along the road, marked skid marks. They end under a car, seen from above, that faces right and "
       "stands at their end. A double arrow under the road, from the start of the marks to their end, is marked 32 m. "
       "Above the road is written seen from above.")


@figure("s14-10-exr-skid", size=(5.0, 1.1), alt=ALT)
def skid(c):
    c.path([(X0, -YR), (X1, -YR), (X1, YR), (X0, YR)], color=None, closed=True, fill="muted!12")
    for yy in (-YR, YR):
        c.path([(X0, yy), (X1, yy)], color="ink", width=style.VECTOR)
    for yy in (-TR, TR):
        c.path([(0.0, yy), (SK_X, yy)], color="ink!80", width=3.0)
    c.text((SK_X * 0.4, 0.0), "skid marks", pos="center")
    # the car: the front wheels at x = SK_X
    xb, xf = SK_X + OVER - CL, SK_X + OVER
    c.rounded_rect(xb, -CW / 2, xf, CW / 2, 0.45, color="ink", width=style.VECTOR, fill="muted!35")
    c.path([(xf - 1.25, -0.75), (xf - 0.95, 0.0), (xf - 1.25, 0.75)], color="ink", width=style.CTRL)
    c.path([(xb + 0.7, -0.75), (xb + 0.55, 0.0), (xb + 0.7, 0.75)], color="ink", width=style.CTRL)
    ph.dimension(c, (0.0, -TR), (SK_X, -TR), None, offset=-(YR - TR) - 0.9)
    c.text((SK_X / 2, -YR - 0.9), "32 m", pos="below", gap=3)
    c.text((X0, YR), "seen from above", pos="above right", gap=3)
