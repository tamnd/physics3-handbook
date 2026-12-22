"""F3, Chapter 10, fig:mtx-truss. A truss of three bars and the balance of forces at its top joint.

(a) A on a pin at (0, 0), B on a roller at (4, 0) m, and C at (1.0, 1.5) m with a load of 10 kN. The 6 by 6 system
of the joints gives T_AC = -9.01 kN and T_BC = -5.59 kN (compression, accent) and T_AB = +5.00 kN (tension, ink),
with the reactions 7.5 kN at A and 2.5 kN at B (asserted). (b) At C, the load and the pushes of the two bars, drawn
tip to tail, close: they add to zero.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PA, PB, PC = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([1.0, 1.5])
LOAD = 10.0
u_ac = (PC - PA) / np.linalg.norm(PC - PA)
u_bc = (PC - PB) / np.linalg.norm(PC - PB)
u_ab = (PB - PA) / np.linalg.norm(PB - PA)
# unknowns T_AC, T_BC, T_AB (tension positive), Ax, Ay, By; two rows of balance at each joint
K = np.zeros((6, 6))
K[0:2, 0], K[0:2, 2], K[0, 3], K[1, 4] = u_ac, u_ab, 1, 1
K[2:4, 1], K[2:4, 2], K[3, 5] = u_bc, -u_ab, 1
K[4:6, 0], K[4:6, 1] = -u_ac, -u_bc
T_AC, T_BC, T_AB, AX, AY, BY = np.linalg.solve(K, [0, 0, 0, 0, 0, LOAD])
assert np.allclose((T_AC, T_BC, T_AB, AX, AY, BY), (-9.014, -5.590, 5.0, 0, 7.5, 2.5), atol=5e-4)
PUSH_AC, PUSH_BC = -T_AC * u_ac, -T_BC * u_bc       # the forces of the bars on C
assert np.allclose(PUSH_AC + PUSH_BC + (0, -LOAD), 0)

ALT = ("Two panels. (a) A triangle of three bars. The joint A at the lower left sits on a pin and the joint B at "
       "the lower right, 4.0 metres away, sits on a roller. The joint C is above, 1.0 metre to the right of A and "
       "1.5 metres up, and a load of 10 kilonewtons hangs from it. The bars AC and BC are in the accent colour, "
       "and the bar AB along the bottom is in ink. Arrows up at A and B show the supports, 7.5 and 2.5 "
       "kilonewtons. (b) Three force arrows tip to tail: the load of 10 kilonewtons down, the push of AC, 9.01 "
       "kilonewtons, up and to the right, and the push of BC, 5.59 kilonewtons, up and to the left, back to the "
       "start. The triangle of forces closes.")


@figure("f3-10-truss", size=(5.2, 2.3), panels=2, ratios=(1.6, 1.0), share=False, alt=ALT)
def truss(a, b):
    a.path([PA, PC], color="accent", width=style.CURVE + 1.4)
    a.path([PB, PC], color="accent", width=style.CURVE + 1.4)
    a.path([PA, PB], color="ink", width=style.CURVE + 1.4)
    for p in (PA, PB, PC):
        a.circle(p, 0.06, color="ink", fill="white", width=style.VECTOR)
    a.path([PA, PA + (-0.2, -0.3), PA + (0.2, -0.3)], color="ink", width=style.VECTOR, closed=True)
    ph.ground(a, -0.35, 0.35, -0.3)
    a.path([PB, PB + (-0.2, -0.22), PB + (0.2, -0.22)], color="ink", width=style.VECTOR, closed=True)
    for dx in (-0.12, 0.12):
        a.circle(PB + (dx, -0.27), 0.05, color="ink", width=style.CTRL)
    ph.ground(a, 3.65, 4.35, -0.32)
    a.label(PA, "A", pos="above left", gap=5)
    a.label(PB, "B", pos="above right", gap=5)
    a.label(PC, "C", pos="above left", gap=5)
    ph.force(a, PC + (0, -0.06), (0, -0.8), r"10\,\mathrm{kN}", color="ink", pos="right")
    ph.force(a, PA + (-0.55, -0.75), (0, 0.6), r"7.5\,\mathrm{kN}", color="ink")
    ph.force(a, PB + (0.55, -0.45), (0, 0.2), r"2.5\,\mathrm{kN}", color="ink")
    ph.dimension(a, PA + (0, -0.75), PB + (0, -0.75), r"4.0\,\mathrm{m}", offset=0, ext=False)
    a.path([PC, (PC[0], 0)], color="muted", width=style.CONSTR, dash="dashed")
    a.label((PC[0], 0.25), r"1.5\,\mathrm{m}", pos="right")
    a.caption = "the truss"

    k = 0.12                                   # units of the drawing per kN
    p0 = np.array([0.0, 0.0])
    p1 = p0 + k * np.array([0, -LOAD])
    p2 = p1 + k * PUSH_AC
    b.arrow(p0, p1, color="ink", width=style.CURVE, label=r"10\,\mathrm{kN}", at=0.5, pos="left")
    b.arrow(p1, p2, color="accent", width=style.CURVE, label=r"9.01\,\mathrm{kN}", at=0.5, pos="right")
    b.arrow(p2, p0, color="accent", width=style.CURVE, label=r"5.59\,\mathrm{kN}", at=0.5, pos="above right")
    b.caption = "the forces at C"
