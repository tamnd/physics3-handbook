"""F2, Chapter 9, fig:lsq-exr-phone (exr:lsq-phone-size). The phone as a plate hanging below the pivot, to scale.

The plate is PH_A by PH_B of _f2_09 (0.160 m by 0.075 m), its long side vertical, held by two threads from the pivot
to its upper corners. The pivot is PE_L[0] = 0.300 m above the top of the plate, so the centre lies PH_ELL = 0.380 m
below the pivot, the shortest length of the lab. A dashed line runs from the pivot to the centre and is labelled l.
The asserts check the numbers and that the label of l fits between the dashed line and a thread.
"""

from _f2_09 import PE_C, PE_L, PH_A, PH_B, PH_ELL

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (PH_A, PH_B) == (0.160, 0.075) and abs(PE_C - PH_A / 2) < 1e-12
assert abs(PH_ELL - (PE_L[0] + PH_A / 2)) < 1e-12 and f"{PH_ELL:.3f}" == "0.380"
S = 6.5                                          # inches per metre
TOP = -PE_L[0] * S                               # the top edge of the plate, the pivot at (0, 0)
CEN = (0.0, -PH_ELL * S)
HW = PH_B / 2 * S
STEM = 0.12                                     # inches from the ceiling down to the pivot
YL = -0.25 * S                                   # the height of the label of l
assert HW * (YL / TOP) * 72 > 12                 # pt from the dashed line to a thread at the label

ALT = ("A rectangle, taller than it is wide, hangs by two threads that run from a pivot, just under a hatched ceiling, "
       "to its upper corners. Dimension lines give its height, 0.160 m, on the left, and its width, 0.075 m, below. A "
       "dashed line runs straight down from the pivot to a dot at the centre of the rectangle, labelled l.")


@figure("f2-09-exr-phone", size=(3.5, 3.6), alt=ALT)
def exr_phone(c):
    ph.ceiling(c, -0.4, 0.4, STEM)
    c.segment((0, 0), (0, STEM), color="ink", width=style.VECTOR)
    for s in (-1, 1):
        c.segment((0, 0), (s * HW, TOP), color="ink", width=style.CONSTR)
    c.polygon([(-HW, TOP), (HW, TOP), (HW, TOP - PH_A * S), (-HW, TOP - PH_A * S)], color="ink", width=style.CURVE,
              fill="light")
    c.segment((0, 0), CEN, color="accent", width=style.VECTOR, dash="dashed")
    c.point((0, 0), color="ink", r=2.0)
    c.point(CEN, color="accent", r=1.8)
    c.label((0, YL), r"\ell", pos="right", gap=2.5, color="accent")
    c.label((0, 0), r"\text{pivot}", pos="right", gap=4)
    ph.dimension(c, (-HW, TOP - PH_A * S), (-HW, TOP), label=rf"{PH_A:.3f}\;\mathrm{{m}}", offset=0.3)
    ph.dimension(c, (-HW, TOP - PH_A * S), (HW, TOP - PH_A * S), label=rf"{PH_B:.3f}\;\mathrm{{m}}", offset=-0.25)
