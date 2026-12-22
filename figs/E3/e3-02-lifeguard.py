"""E3, Chapter 2, fig:rfr-lifeguard (ex:rfr-lifeguard). The lifeguard L, 20 m from the waterline, and the swimmer S,
10 m out and 30 m farther along the shore, drawn to scale in metres. The straight line (dashed) and the quickest path
(solid), which enters the water at x = 27.9 m with the angles 54.4 and 11.7 degrees (asserted in _e3_02).
"""

import numpy as np

from _e3_02 import LG_A, LG_B, LG_D, TH1_LG, TH2_LG, X_BEST, W, mark, water
from phb.figlib import figure, style

L = np.array([0.0, LG_A])
S = np.array([LG_D, -LG_B])
X = np.array([X_BEST, 0.0])

ALT = ("A beach seen from above, with the sand at the top and the sea, shaded, at the bottom. The lifeguard L stands "
       "on the sand 20 metres from the waterline. The swimmer S is 10 metres out in the water and 30 metres farther "
       "along the shore. A dashed straight line joins them. The quickest path, drawn solid, runs a long way across the "
       "sand and enters the water close to the point opposite the swimmer, at 27.9 metres, then goes nearly straight "
       "out. The angles of the two parts from the normal to the waterline, 54.4 and 11.7 degrees, are marked.")


@figure("e3-02-lifeguard", size=(W(0.7), 3.4), alt=ALT)
def lifeguard(c):
    c.view(-6.0, 36.0, -14.5, 25.0)
    water(c, -5.0, 35.0, -13.0, 0.0)
    c.segment((-5.0, 0.0), (35.0, 0.0), color="ink", width=style.VECTOR)
    c.segment(L, S, color="muted", width=style.VECTOR, dash="dashed")
    c.polyline([L, X, S], color="accent", width=style.CURVE)
    c.segment(X + (0, 9.0), X - (0, 9.0), color="muted", width=style.CTRL, dash="dashed")
    mark(c, X, X + (0, 1), L, f"{TH1_LG:.1f}^\\circ", r=22)
    mark(c, X, X - (0, 1), S, None, r=20)
    c.label(X - (0.0, 3.4), f"{TH2_LG:.1f}^\\circ", pos="left")
    c.point(L, "L", pos="above")
    c.point(S, "S", pos="below left")
    c.segment((0.0, 0.0), L, color="muted", width=style.CONSTR, dash="dotted")
    c.label((0.0, LG_A / 2), f"{LG_A:.0f}\\ \\mathrm{{m}}", pos="left")
    c.label((LG_D, -LG_B / 2), f"{LG_B:.0f}\\ \\mathrm{{m}}", pos="right")
    c.segment((LG_D, 0.0), S, color="muted", width=style.CONSTR, dash="dotted")
    c.label((X_BEST / 2, 0.0), f"x = {X_BEST:.1f}\\ \\mathrm{{m}}", pos="below")
    c.text((-5.0, 0.0), "sand", pos="above right")
    c.text((-5.0, 0.0), "water", pos="below right")
