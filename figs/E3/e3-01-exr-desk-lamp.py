"""E3, Chapter 1, fig:lit-exr-desk-lamp (exr:lit-desk-lamp). A small lamp above a desk.

(a) The geometry: the lamp at the height h, a point at x along the desk, the distance r = sqrt(h^2 + x^2) and the
angle theta from the vertical. (b) E_v = I_v h / (h^2 + x^2)^(3/2) for I_v = 100 cd and h = 0.50 m, from x = -1 to
1 m: 400 lx under the lamp and 141 lx at x = 0.50 m (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

IV, H = 100.0, 0.50


def ev(x, h=H):
    return IV * h / (h * h + np.asarray(x, float) ** 2) ** 1.5


assert round(float(ev(0.0))) == 400 and round(float(ev(0.5))) == 141

ALT = ("(a) A lamp hangs at the height h above a desk. A line of length r runs from the lamp to a point on the desk "
       "at the distance x from the point under the lamp, at the angle theta from the vertical. (b) A graph of the "
       "illuminance on the desk in lux against x from minus 1 to 1 metre: a bell-shaped curve with its peak of 400 "
       "lux under the lamp, falling to about 30 lux at 1 metre.")


@figure("e3-01-exr-desk-lamp", size=(FULL * 0.9, 1.9), panels=2, share=False, alt=ALT)
def desk_lamp(a, b):
    a.view(-0.6, 2.4, -0.5, 1.9)
    ph.ground(a, -0.5, 2.3, 0.0)
    lamp, pt = (0.0, 1.5), (1.4, 0.0)
    a.point(lamp, None, r=2.6, color="accent")
    a.segment(lamp, (0.0, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    a.segment(lamp, pt, color="accent", width=style.VECTOR)
    a.point(pt, None, r=1.8, color="ink")
    a.label((0.0, 0.75), "h", pos="left")
    a.label((0.7, 0.0), "x", pos="above")
    a.label((0.7, 0.75), "r", pos="above right")
    a.angle(lamp, (0.0, 0.0), pt, r"\theta", r=18.0)
    a.text(lamp, "lamp", pos="above")
    a.caption = "the geometry"

    f = ph.Frame(b, (-1.0, 1.0), (0.0, 450.0), box=(0.0, 0.0, 3.6, 2.4))
    f.axes("x", r"E_\mathrm{v}", "m", "lx", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 100, 200, 300, 400])
    f.curve(lambda x: float(ev(x)), -1.0, 1.0)
    b.caption = "the illuminance"
