"""S15, Chapter 8, fig:cmo-exr-hammer (exr:cmo-hammer). A hammer lies along the x axis: a uniform handle of 0.25 kg
from the origin O at its free end to x = 30 cm, and a steel head of 0.45 kg across the handle at its end, with the
centre of the head at x = 30 cm and the head 3 cm thick along the handle (HM_* of _s15_08d.py). The centre of mass is
left for the reader, so it is not drawn.
"""

from _s15_08d import HM_HALF, HM_LH, HM_MH, HM_MK

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (HM_MH, HM_LH, HM_MK, HM_HALF) == (0.25, 30.0, 0.45, 1.5)

ALT = ("A hammer seen from the side, lying along an x axis that starts at O, the free end of the handle. The handle "
       "is a long thin bar marked 0.25 kg. At its right end a block, the head, crosses it, marked 0.45 kg. A "
       "dimension line from O to the middle of the head is marked 30 cm, and the head is marked 3 cm thick.")

HW = 1.4                       # the half width of the handle, cm
HH = 5.0                       # the half length of the head across the handle, cm


@figure("s15-08-exr-hammer", size=(3.7, 1.75), alt=ALT)
def hammer(c):
    c.polygon([(0, -HW), (HM_LH, -HW), (HM_LH, HW), (0, HW)], fill="light", color="ink", width=style.VECTOR)
    x0, x1 = HM_LH - HM_HALF, HM_LH + HM_HALF
    c.polygon([(x0, -HH), (x1, -HH), (x1, HH), (x0, HH)], fill="muted!60", color="ink", width=style.VECTOR)
    c.path([(0, 0), (38.0, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((38.0, 0), "x", pos="right")
    c.label((0, -HW), "O", pos="below left", math=False, gap=3)
    c.label((HM_LH / 2, HW), r"0.25\,\mathrm{kg}", pos="above", gap=3)
    c.label((x1, -HH + 1.0), r"0.45\,\mathrm{kg}", pos="right", gap=4)
    ph.dimension(c, (0, -HW), (HM_LH, -HW), r"30\,\mathrm{cm}", offset=-4.6)
    ph.dimension(c, (x0, HH), (x1, HH), r"3\,\mathrm{cm}", offset=1.6)
    c.view(-3.0, 42.0, -9.5, 9.5)
