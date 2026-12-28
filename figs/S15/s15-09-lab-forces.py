"""S15, Chapter 9, fig:trq-lab-forces (sec:trq-ladder-lab). The ruler of the lab with the coins high (27.0 cm from
the foot end), at the mean slip angle of that set in the simulated readings (57.8 degrees, ANG of _s15_09e.py), on
a table against the smooth face of a box. Its four forces, by kind: the normal force F_N and the static friction
F_{f,s} of the table at the foot, the push F_W of the box at the top, and the weight F_g at the centre of gravity
(f = 0.623 of the length from the foot). The axis mark sits at the foot. The lever arms about the foot are marked:
f d for the weight and h for the push of the box. The lengths of the arrows follow F_N = F_g and
F_{f,s} = F_W = 0.40 F_g. Drawn in decimetres.
"""

import math

from _s15_09e import A_HIGH, ANG, DM, F_PRINT, L, axis_mark, ruler

from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = ANG["high"]
F = float(F_PRINT["high"])
LD = L * DM
D = LD * math.cos(math.radians(TH))                     # the foot is at (0, 0), the face of the box at x = D
H = LD * math.sin(math.radians(TH))
G_LEN = 1.0                                             # the arrow of F_g (and of F_N)
W_LEN = 0.40 * G_LEN                                    # the arrow of F_W (and of F_{f,s})
assert f"{TH:.1f}" == "57.8" and F == 0.623 and f"{F * D / H:.2f}" == "0.39"

ALT = ("A ruler leans up to the right from a table to the flat face of a box on the right, at a steep angle. Near "
       "its top, a small block of coins sits on its upper face. At the foot, a small circle with a dot marks the "
       "axis. An arrow marked F sub N points up from the foot, and a short arrow marked F sub f s points from the "
       "foot along the table toward the box. A short arrow marked F sub W points from the top of the ruler away "
       "from the box, and a dashed line carries its line on to the left. An arrow marked F sub g points down from "
       "a point on the ruler a little above its middle, and a dashed line carries it down through the table. A "
       "length marked h runs up from the table to the dashed line of F sub W, and a length marked f d runs along "
       "below the table from the foot to the dashed line of F sub g.")


@figure("s15-09-lab-forces", size=(3.1, 3.2), alt=ALT)
def lab_forces(c):
    ph.ground(c, -1.15, D + 0.75, 0.0, depth=0.08, gap=0.09)
    ph.wall(c, D, 0.0, H + 0.45, side="right", depth=0.08, gap=0.09)
    c.text((D + 0.4, H + 0.3), "box")
    c.text((-0.95, 0.1), "table", pos="above")
    u, n = ruler(c, (0.0, 0.0), TH, coins=A_HIGH * DM)
    cg = F * LD * u
    # the weight and its line down to the lever arm
    ph.force(c, tuple(cg), (0.0, -G_LEN), r"F_g", kind="weight", pos="right")
    c.segment((cg[0], cg[1] - G_LEN), (cg[0], -0.42), color="muted", width=style.CONSTR, dash="dashed")
    ph.cm_mark(c, tuple(cg), r=0.06)
    # the push of the box and its line out to the lever arm
    ph.force(c, (D, H), (-W_LEN, 0.0), r"F_W", kind="normal", pos="above")
    c.segment((D - W_LEN, H), (-0.62, H), color="muted", width=style.CONSTR, dash="dashed")
    # the forces of the table at the foot
    ph.force(c, (0.0, 0.0), (0.0, G_LEN), r"F_N", kind="normal", pos="left")
    ph.force(c, (0.0, 0.0), (W_LEN, 0.0), r"F_{f,s}", kind="friction", pos="above right")
    axis_mark(c, (0.0, 0.0))
    # the lever arms about the foot
    c.segment((0.0, 0.0), (0.0, -0.42), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (0.0, -0.34), (cg[0], -0.34), r"f d", offset=-0.001, ext=False)
    ph.dimension(c, (-0.55, 0.0), (-0.55, H), r"h", offset=0.001, ext=False)
