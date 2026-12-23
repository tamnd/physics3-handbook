"""F4, Chapter 8, fig:stl-exr-node (exr:stl-lab-node). The nodes of modes 2 and 3 of the hanging chain.

The height u = x/L up the page. Mode 2, S(lam2 x) (dashed), with its node at lam1/lam2 = 0.1898, and mode 3,
S(lam3 x) (accent), with its nodes at lam1/lam3 = 0.0772 and lam2/lam3 = 0.4069 (asserted); dots mark the nodes, and
the ticks of the height axis give them.
"""

import numpy as np
from _f4_08 import S, Z

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

U = np.linspace(0.0, 1.0, 241)
N2 = Z[0] / Z[1]
N3 = (Z[0] / Z[2], Z[1] / Z[2])
assert [round(q, 4) for q in (N2, *N3)] == [0.1898, 0.0772, 0.4069]

ALT = ("The height on the chain up the page, from 0 at the lower end to 1 at the hook, and the sideways swing "
       "across. The dashed second mode starts at 1, crosses the chain once at 0.1898 and comes back to 0 at the "
       "hook. The highlighted third mode starts at 1, crosses at 0.0772 and again at 0.4069, and comes back to 0 at "
       "the hook. Dots mark the three crossings.")


@figure("f4-08-exr-node", size=(WIDE, 2.2), alt=ALT)
def exr_node(c):
    f = ph.Frame(c, (-0.6, 1.1), (0, 1), box=(0, 0, 2.6, 1.9))
    f.axes("Y", "x/L", "", "", xticks=[-0.5, 0, 0.5, 1], yticks=[0, N3[0], N2, N3[1], 1],
           yticklabels=["", f"{N3[0]:.4f}", f"{N2:.4f}", f"{N3[1]:.4f}", "1"], grid=False)
    c.path([f(0, 0), f(0, 1)], color="muted", width=style.CTRL)
    f.curve((S(Z[1] * U), U), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((S(Z[2] * U), U), color="accent", width=style.CURVE)
    for q in (N2, *N3):
        c.path([f(-0.6, q), f(0, q)], color="light", width=style.GRID)
        f.point(0.0, q, r=1.8)
