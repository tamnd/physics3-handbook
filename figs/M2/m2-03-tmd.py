"""M2, Chapter 3, fig:rsn-tmd. A tuned mass damper on a structure.

(a) The model: the structure, a mass M on a spring K with a little damping, driven by F0 cos(omega t); the damper, a
mass m_d on a spring k_d and a dashpot b_d, rides on it. (b) The amplitude of the structure in units of F0/K against
u = omega/omega0, for a structure with Q = 50 and a damper of mass ratio m_d/M = 0.02. With no damper (dotted) the
peak is 50. A damper tuned to omega0 with no dashpot (dashed) stops the structure exactly at omega0 and splits the
peak into two, at u = 0.932 and 1.073, of heights 53.7 and 46.6. The damper of Den Hartog [@denhartog1956], tuned to
omega0/(1 + 0.02) with the damping ratio 0.084 (solid), leaves two low peaks of 8.7 and 8.4.
"""

import numpy as np
from _m2_02 import dashpot
from _m2_03b import den_hartog, tmd

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, QS = 0.02, 50.0
FD, ZD = den_hartog(R)
U = np.linspace(0.8, 1.2, 4001)
X_NONE, X_UND, X_OPT = tmd(U, 0.0, QS, 1.0, 0.0), tmd(U, R, QS, 1.0, 0.0), tmd(U, R, QS, FD, ZD)
assert abs(X_NONE.max() - 50) < 0.05 and abs(X_UND.max() - 53.66) < 0.05 and abs(X_OPT.max() - 8.72) < 0.02
assert float(tmd(1.0, R, QS, 1.0, 0.0)) < 1e-9 and round(ZD, 4) == 0.0841

ALT = ("(a) A drawing of a block, the structure, joined to a wall on the left by a spring and a dashpot and "
       "pushed to and fro by a force on a short post. A smaller block, the damper, sits to its right and is "
       "joined to it by its own spring and dashpot. (b) A graph of the amplitude of the structure, from 0 to 60, "
       "against the drive frequency over the natural frequency of the structure, from 0.8 to 1.2. With no damper, "
       "a dotted spike reaches 50 at 1. With a damper that has no dashpot, a dashed curve falls to zero at 1 and "
       "has two tall peaks on either side, near 0.93 and 1.07. With the best damper, a solid curve has two low, "
       "broad humps below 9.")


@figure("m2-03-tmd", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.6), alt=ALT)
def tmd_fig(a, b):
    ph.wall(a, 0, -0.35, 0.85, side="left")
    ph.ground(a, 0, 3.6, -0.35)
    ph.block(a, (1.6, 0.1), 0.8, 0.9, label="M")
    ph.spring(a, (0, 0.45), (1.2, 0.45), coils=6, width=0.16, label="K")
    dashpot(a, (1.2, -0.1), (0, -0.1), width=0.18)
    a.label((0.75, -0.01), "b", pos="above", gap=1)
    ph.block(a, (3.0, 0.05), 0.5, 0.7, label=r"m_\mathrm{d}")
    ph.spring(a, (2.0, 0.3), (2.75, 0.3), coils=4, width=0.13, label=r"k_\mathrm{d}")
    dashpot(a, (2.75, -0.24), (2.0, -0.24), width=0.13)
    a.label((2.38, -0.17), r"b_\mathrm{d}", pos="above", gap=1)
    a.segment((1.6, 0.55), (1.6, 0.85), color="ink", width=ph.PART)
    ph.force(a, (1.6, 0.85), (0.7, 0), r"F_0\cos\omega t", color="ink")
    a.text((1.35, -0.65), "structure", pos="center", size="small")
    a.text((3.2, -0.65), "damper", pos="center", size="small")
    a.view(-0.3, 3.7, -0.8, 1.25)
    a.caption = "the model"
    f = ph.Frame(b, (0.8, 1.2), (0, 60), box=(0, 0, 5.4, 3.0))
    f.axes(r"\omega/\omega_0", r"X/(F_0/K)", xticks=[0.8, 0.9, 1.0, 1.1, 1.2], yticks=[0, 20, 40, 60], over=0.2)
    f.curve((U, X_NONE), color="muted", width=style.CURVE, dash="dotted")
    f.curve((U, X_UND), color="series2", dash="dashed")
    f.curve((U, X_OPT), color="series1")
    b.text(f(1.005, 50), "no damper", pos="right", color="mutedtext", size="small")
    b.text(f(1.08, 40), "no dashpot", pos="right", color="series2", size="small")
    b.text(f(1.06, 10), "best damper", pos="above right", color="series1", size="small")
    b.caption = "the response of the structure"
