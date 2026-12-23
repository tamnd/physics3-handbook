"""F4, Chapter 8, fig:stl-exr-trials (exr:stl-trials). Trial shapes for the hanging chain, the height up the page.

The first mode chain(1, u) of _f4_08 (accent), (1 - u)^2 (dashed), 1 - u^2 (dotted) and 1 - sqrt(u) (thin), each 1 at
the lower end and 0 at the hook (asserted). Their quotients are 5/3, 15/8 and 3/2 (in the solutions).
"""

import numpy as np
from _f4_08 import chain

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

U = np.linspace(0, 1, 801)
TRIALS = [((1 - U) ** 2, style.VECTOR, "dashed"), (1 - U ** 2, style.VECTOR, "dotted"),
          (1 - np.sqrt(U), style.CTRL, "solid")]
assert all(abs(y[0] - 1) < 1e-12 and abs(y[-1]) < 1e-12 for y, _, _ in TRIALS)
assert abs(float(chain(1, 1.0))) < 1e-9

ALT = ("Four curves up a hanging chain, each 1 at the lower end and 0 at the hook, with the height up the page. The "
       "highlighted first mode leans in from the bottom and meets the hook gently. The dashed curve falls faster at "
       "first and lies inside it. The dotted curve stays far out near the bottom and falls steeply near the hook. "
       "The thin curve starts with a horizontal tangent at the bottom, falling at once, and then runs in slowly to "
       "the hook.")


@figure("f4-08-exr-trials", size=(WIDE, 2.0), alt=ALT)
def exr_trials(c):
    f = ph.Frame(c, (0, 1.1), (0, 1), box=(0, 0, 2.2, 1.7))
    f.axes("Y", "x/L", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    for y, width, dash in TRIALS:
        f.curve((y, U), color="ink", width=width, dash=dash)
    f.curve((chain(1, U), U), color="accent", width=style.CURVE)
