"""M2, Chapter 4, fig:cpl-config-space. The path of (x1, x2) for the blocks of ex:cpl-modes (omega1 = 10.0 rad/s,
omega2 = 11.83 rad/s) from x1 = 2 cm, x2 = 0 at rest: x1 = 1 cm (cos omega1 t + cos omega2 t), x2 = 1 cm (cos
omega1 t - cos omega2 t). (a) The first 1.7 s, about half a beat period. (b) The first 20 s. The dashed square is
|q1| <= 2 cm, |q2| <= 2 cm, with its corners on the axes."""

import numpy as np

from _m2_04 import modes, motion
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two square plots of x 2 against x 1, in centimetres, each with a dashed square turned by 45 degrees whose "
       "corners are at 2 centimetres on the axes. Left: a path that starts at the corner on the x 1 axis, goes "
       "round in about three loops that turn from the x 1 axis toward the x 2 axis, and ends on the x 2 axis. "
       "Right: after 20 seconds the path fills the dashed square.")

W1, W2 = modes(50.0, 10.0, 0.5)


def panel(c, x0, t1, title, n):
    f = ph.Frame(c, (-2.5, 2.5), (-2.5, 2.5), box=(x0, 0.4, x0 + 4.2, 4.6))
    f.axes("x_1", "x_2", "cm", "cm", xticks=[-2, 0, 2], yticks=[-2, 0, 2], xat=0, yat=0, grid=False,
           xticklabels=["-2", "", "2"], yticklabels=["-2", "", "2"])
    c.path([f(2, 0), f(0, 2), f(-2, 0), f(0, -2)], color="muted", width=0.5, dash="dashed", closed=True)
    t = np.linspace(0, t1, n)
    x1, x2 = motion(t, 2.0, 0.0, W1, W2)
    c.path(f.pts(x1, x2), color="ink", width=0.5 if t1 > 5 else 0.8)
    f.point(2.0, 0.0, r=2.2, color="accent")
    c.text((x0 + 0.1, 5.0), title, pos="right")


@figure("m2-04-config-space", size=(FULL, 2.6), alt=ALT)
def config_space(c):
    c.view(0, 10.6, 0, 5.2)
    panel(c, 0.6, 1.7, "(a)", 600)
    panel(c, 6.0, 20.0, "(b)", 7000)
