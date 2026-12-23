"""F4, Chapter 9, fig:lgd-radial. The radial factors of eq:lgd-axial, scaled to 1 on the sphere r = a.

Against r/a from 0 to 3: inside, (r/a)^l; outside, (a/r)^(l + 1), for l = 0, 1, 2, 3; l = 1 in accent, the others
thin. The sphere is the dashed line r/a = 1. Each curve is labelled outside the sphere: l = 0 above it at
r/a = 2.4; l = 1 and l = 2 centred in the gap below the next curve up, at (2.5, 0.28) and (1.8, 0.24); l = 3 below
it at r/a = 1.5. At r/a = 2 the
outer factors are 1/2, 1/4, 1/8 and 1/16 (asserted).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LS = (0, 1, 2, 3)
RIN = np.linspace(0, 1, 201)
ROUT = np.linspace(1, 3, 401)
assert [float(2.0 ** -(l + 1)) for l in LS] == [0.5, 0.25, 0.125, 0.0625]
AT = {0: (2.4, None, "above right"), 1: (2.5, 0.28, "center"), 2: (1.8, 0.24, "center"), 3: (1.5, None, "below left")}

ALT = ("The radial factors against r over a from 0 to 3, with a dashed line at the sphere r = a, where all of them "
       "equal 1. Inside, the powers (r/a) to the l rise from the centre: the flat line l = 0 at 1, the highlighted "
       "straight line l = 1, and the curves l = 2 and 3, which stay low and rise steeply near the sphere. Outside, "
       "the powers (a/r) to the l + 1 fall from 1: slowly for l = 0, as 1/r, faster for the highlighted l = 1 and "
       "faster still for l = 2 and 3.")


@figure("f4-09-radial", size=(WIDE, 2.5), alt=ALT)
def radial(c):
    f = ph.Frame(c, (0, 3), (0, 1.1), box=(0, 0, 3.0, 2.1))
    f.axes("r/a", "R", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    c.path([f(1, 0), f(1, 1.1)], color="ink", width=style.CTRL, dash="dashed")
    for l in LS:
        acc = l == 1
        kw = dict(color="accent" if acc else "ink", width=style.CURVE if acc else style.VECTOR)
        f.curve((RIN, RIN ** l), **kw)
        f.curve((ROUT, ROUT ** -(l + 1)), **kw)
        x, y, pos = AT[l]
        c.label(f(x, x ** -(l + 1) if y is None else y), f"\\ell = {l}", pos=pos, size="small", gap=1.5,
                color="accent" if acc else "ink")
