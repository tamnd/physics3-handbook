"""F4, Chapter 8, fig:stl-lab-node. The node of the second mode of the chain of 80 cm, against the sample reading.

The height x up the page from the lower end, 0 to 80 cm. The second mode S(lam2 x) (accent), zero at
x = 80 lam1/lam2 = 15.18 cm (asserted), and the first mode S(lam1 x) (dashed), with no zero below the hook. The still
point read from the sample video, 15.5 cm (good to 0.5 cm, less than the dot), is a dot to the left of the chain,
labelled below it, clear of the curves; the node is the tick 15.18 on the height axis, with a light line across to
the chain.
"""

import numpy as np
from _f4_08 import L_CH, S, Z

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LCM = 100 * L_CH
NODE = LCM * Z[0] / Z[1]
assert round(NODE, 2) == 15.18
READ = 15.5                 # the sample reading, good to 0.5 cm
XS = np.linspace(0.0, LCM, 241)

ALT = ("The height on the chain up the page, from 0 at the lower end to 80 centimetres at the hook, and the "
       "sideways swing across. The dashed first mode starts at 1 at the bottom and leans steadily to 0 at the hook. "
       "The highlighted second mode starts at 1, crosses the chain at 15.18 centimetres, swings to the other side "
       "and comes back to 0 at the hook. To the left a dot marks the reading 15.5 centimetres.")


@figure("f4-08-lab-node", size=(WIDE, 2.2), alt=ALT)
def lab_node(c):
    f = ph.Frame(c, (-0.6, 1.1), (0, LCM), box=(0, 0, 2.6, 1.9))
    f.axes("Y", "x", "", "\\mathrm{cm}", xticks=[-0.5, 0, 0.5, 1], yticks=[0, NODE, 40, 60, 80],
           yticklabels=["0", "15.18", "40", "60", "80"], grid=False)
    c.path([f(-0.6, NODE), f(0, NODE)], color="light", width=style.GRID)
    c.path([f(0, 0), f(0, LCM)], color="muted", width=style.CTRL)
    f.curve((S(Z[0] * XS / LCM), XS), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((S(Z[1] * XS / LCM), XS), color="accent", width=style.CURVE)
    f.point(0.0, NODE, r=1.8)
    f.point(-0.42, READ, r=1.8)
    c.label(f(-0.42, READ), "15.5", pos="below", size="small", gap=4)
