"""F2, Chapter 7, fig:cov-shared-input. The shared and the independent part of a standard uncertainty (_f2_07).

Each input is a right triangle: the horizontal leg is the shared part, the vertical leg the independent part, and the
long side the standard uncertainty. (a) The two lengths on one tape, in mm: L_1 = 1.200 m has the shared part
L_1 u(k) = 1.386 mm and L_2 = 0.800 m has 0.924 mm, each with the reading part 0.3 mm. (b) The diameter and the
thickness of a coin on one caliper: each has the shared part u_0 = 0.0115 mm and the reading part 0.0029 mm, so the two
triangles are the same. The asserts check the printed numbers and that each long side is the standard uncertainty.
"""

import math

from _f2_07 import L1, L2, U_0, U_DC, U_HC, U_K, U_L1, U_L2, U_R0, U_READ

from phb.figlib import FULL, figure, style

S1, S2, IR = 1000 * L1 * U_K, 1000 * L2 * U_K, 1000 * U_READ
C0, CR = 100 * U_0, 100 * U_R0          # (b) in units of 0.01 mm
assert (f"{S1:.3f}", f"{S2:.3f}", f"{IR:g}") == ("1.386", "0.924", "0.3")
assert (f"{U_0:.4f}", f"{U_R0:.4f}") == ("0.0115", "0.0029")
assert abs(math.hypot(S1, IR) - 1000 * U_L1) < 1e-9 and abs(math.hypot(S2, IR) - 1000 * U_L2) < 1e-9
assert abs(math.hypot(U_0, U_R0) - U_DC) < 1e-15 and U_DC == U_HC

ALT = ("Two panels of right triangles, each with a horizontal leg in the accent colour labelled as the shared part, "
       "a vertical leg in grey labelled as the independent part, and a long side labelled u. A key at the top reads "
       "shared and independent. (a) In mm: L 1 with the legs 1.386 and 0.3 and the long side u(L 1); below it L 2 "
       "with the legs 0.924 and 0.3 and the long side u(L 2). (b) In mm: D with the legs 0.0115 and 0.0029 and the "
       "long side u(D); below it H, the same triangle, with the long side u(H).")


def tri(c, y, shared, indep, name, lab_s, lab_i, lab_u):
    c.segment((0, y), (shared, y), color="accent", width=style.CURVE)
    c.segment((shared, y), (shared, y + indep), color="muted", width=style.CURVE)
    c.segment((0, y), (shared, y + indep), color="ink", width=style.VECTOR)
    c.right_angle((shared, y), (0, y), (shared, y + indep))
    c.label((0, y), name, pos="left", gap=5)
    c.label((shared / 2, y), lab_s, pos="below", gap=3)
    c.label((shared, y + indep / 2), lab_i, pos="right", gap=3)
    c.label((shared * 0.45, y + indep * 0.45), lab_u, pos="above left", gap=2)


def key(c, x, y, d):
    c.segment((x, y), (x + d, y), color="accent", width=style.CURVE)
    c.label((x + d, y), r"\text{shared}", pos="right", gap=3)
    c.segment((x + 4.2 * d, y), (x + 5.2 * d, y), color="muted", width=style.CURVE)
    c.label((x + 5.2 * d, y), r"\text{independent}", pos="right", gap=3)


@figure("f2-07-shared-input", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def shared_input(a, b):
    key(a, 0, 1.15, 0.2)
    tri(a, 0.45, S1, IR, "L_1", f"{S1:.3f}", f"{IR:g}", r"u(L_1)")
    tri(a, -0.55, S2, IR, "L_2", f"{S2:.3f}", f"{IR:g}", r"u(L_2)")
    a.caption = "one tape, in mm"
    k = S1 / C0                          # the same drawing length for the longest leg of each panel
    key(b, 0, 1.15, 0.2)
    tri(b, 0.45, k * C0, k * CR, "D", f"{U_0:.4f}", f"{U_R0:.4f}", r"u(D)")
    tri(b, -0.55, k * C0, k * CR, "H", f"{U_0:.4f}", f"{U_R0:.4f}", r"u(H)")
    b.caption = "one caliper, in mm"
