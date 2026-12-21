"""F3, Chapter 6, fig:dvc-river. The curl of the current of a straight river, ex:dvc-river.

The river of ex:grd-river: W = 20 m, v = v_max (1 - 4 y^2/W^2) along x with v_max = 1.5 m/s, x downstream, y toward
the left bank. The curl is 8 v_max y/W^2 (z up): 0.30 1/s at the left bank, -0.30 1/s at the right bank and zero in
the middle (asserted against central differences). (a) The current as arrows across the river, and three wheels: in
the middle (no turning), and halfway to each bank, at y = +-5 m, where the curl is +-0.15 1/s (counterclockwise on
the left half, clockwise on the right half). (b) The curl against y, a straight line.
"""

import numpy as np
from _f3_06 import curl2, paddle, turn

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

W, VM = 20.0, 1.5


def v(x, y):
    return np.array([VM * (1 - 4 * y * y / W**2), 0.0])


def curl(y):
    return 8 * VM * y / W**2


assert abs(curl(W / 2) - 0.30) < 1e-12 and abs(curl2(v, 0.0, 6.0) - curl(6.0)) < 1e-6
assert abs(curl(5.0) - 0.15) < 1e-12

ALT = ("Two drawings of a straight river flowing to the right. (a) The river seen from above between two banks. "
       "Arrows across it are longest in the middle and shrink to nothing at the banks. Three small paddle wheels "
       "sit in the river: one in the middle, with no arrow of turning, one halfway to the upper bank, the left bank, "
       "turning counterclockwise, and one halfway to the lower bank turning clockwise. (b) A graph of the curl "
       "against the distance y from the middle, from minus 10 to 10 metres: a straight line from minus 0.30 per "
       "second at the right bank through zero in the middle to 0.30 per second at the left bank.")


@figure("f3-06-river", size=(FULL, 2.2), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def river(a, b):
    a.view(-1.0, 25.0, -12.8, 12.8)
    for yb, side in ((-W / 2, -1), (W / 2, 1)):
        a.path([(-1, yb + side * 2.2), (25, yb + side * 2.2), (25, yb), (-1, yb)], color=None, closed=True,
               fill=tint("ink", 0.8), layer=0)
        a.path([(-1, yb), (25, yb)], color="ink", width=style.CURVE)
    k = 5.0
    for y in np.arange(-8.75, 8.8, 1.75):
        a.arrow((1.0, y), (1.0 + k * v(0, y)[0], y), color="ink", width=style.VECTOR)
    a.path([(1.0 + k * v(0, y)[0], y) for y in np.linspace(-W / 2, W / 2, 81)], color="muted", width=style.CONSTR)
    for y in (-5.0, 0.0, 5.0):
        paddle(a, (17.0, y), 1.5, angle=15.0)
        if y:
            turn(a, (17.0, y), 2.4, 1 if y > 0 else -1, a0=20, span=120)
    a.text((24.5, W / 2 + 1.1), "left bank", pos="left", size="small")
    a.text((24.5, -W / 2 - 1.1), "right bank", pos="left", size="small")
    a.caption = "the current and three wheels"

    f = ph.Frame(b, (-10, 10), (-0.32, 0.32), box=(0, 0, 2.4, 1.6))
    f.axes("y", "(\\nabla\\times\\mathbf{v})_z", "m", "s^{-1}", xticks=[-10, -5, 0, 5, 10],
           yticks=[-0.3, -0.15, 0, 0.15, 0.3], grid=True)
    b.segment(f(-10, 0), f(10, 0), color="muted", width=style.CONSTR)
    f.curve(curl, -10, 10)
    b.caption = "the curl across the river"
