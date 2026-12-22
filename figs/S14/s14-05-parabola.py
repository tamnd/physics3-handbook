"""S14, Chapter 5, fig:tdm-parabola (moving figure tdm-launch). The path of the ball of ex:tdm-table-ball, drawn to
scale (3.1 in per metre): it leaves a table 0.80 m high horizontally at 1.5 m/s, with no air, and lands on a level
floor 0.606 m from the point below the edge after 0.4039 s (LAUNCH of _s14_05b).

The path is the parabola y = -g x^2 / (2 v^2) of the centre of the ball, from the edge of the table to the floor. The
dots are the places every 0.05 s, from 0 to 0.40 s, and the landing point. Short ticks on the dashed line through the
launch point mark the place across at each dot, equally spaced; short ticks on the dashed line below the edge mark the
place down, farther apart at each step.
"""

from _s14_05b import FLASH_TS, LAUNCH_H, LAUNCH_R, LAUNCH_T, launch_x, launch_y, table

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 3.1               # in per metre
TOP = K * LAUNCH_H
XR = K * LAUNCH_R

ALT = ("A side view of a table on the left, 0.80 m high. From its right edge a curve starts horizontally and "
       "bends down to the floor, which it meets 0.61 m to the right of the point below the edge. Ten dots lie on "
       "the curve: equally spaced across, and farther apart down at each step. The dots at 0.1 s, 0.2 s, 0.3 s "
       "and 0.4 s are marked. A dashed line runs across from the edge and another runs down below the edge, each "
       "with a short tick at the place of each dot. Dimensions mark the height 0.80 m and the range 0.61 m.")


@figure("s14-05-parabola", size=(4.2, 3.3), alt=ALT)
def parabola(c):
    ph.ground(c, -1.0, XR + 0.9, y=0.0)
    table(c, 0.0, TOP, -0.9, leg=0.2)
    c.path([(0.0, TOP), (XR + 0.45, TOP)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0.0, TOP), (0.0, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
    xs = [K * launch_x(t) for t in [LAUNCH_T * k / 80 for k in range(81)]]
    ys = [K * launch_y(t) for t in [LAUNCH_T * k / 80 for k in range(81)]]
    c.path(list(zip(xs, ys)), color="accent", width=style.CURVE)
    for t in FLASH_TS + [LAUNCH_T]:
        x, y = K * launch_x(t), K * launch_y(t)
        c.point((x, y), r=2.2)
        if t > 0:
            c.tick((x, TOP), (0, 1), length=4.0)
            c.tick((0.0, y), (1, 0), length=4.0)
        if t in (0.1, 0.2, 0.3, 0.4):
            c.label((x, y), rf"{t:g}\,\mathrm{{s}}", pos="above right", gap=3)
    ph.dimension(c, (XR + 0.35, 0.0), (XR + 0.35, TOP), label=r"0.80\,\mathrm{m}", offset=0.0, color="ink")
    ph.dimension(c, (XR, -0.35), (0.0, -0.35), label=r"0.61\,\mathrm{m}", offset=0.0, color="ink")
    c.path([(XR, 0.0), (XR, -0.42)], color="muted", width=style.CONSTR)
    c.path([(0.0, 0.0), (0.0, -0.42)], color="muted", width=style.CONSTR)
