"""T1, Chapter 7, fig:sdl-theorem. Carnot's theorem: an engine that beat a reversible one would break Clausius.

The reservoirs are at 400 K and 300 K, where a reversible engine R has eta_R = 1 - 300/400 = 0.25. (a) An engine X
claims eta_X = 0.30: it takes 100 J, gives out 30 J of work and 70 J of heat to the cold reservoir. Its 30 J of
work runs R backward, as a fridge: R then takes 30/0.25 - 30 = 90 J from the cold reservoir and gives 120 J to the
hot one. (b) The pair X + R, taken as one machine: it takes 90 - 70 = 20 J from the cold reservoir and gives
120 - 100 = 20 J to the hot one, with no work, against Clausius. Asserted: eta_R, the energies of R backward, and
the net 20 J.
"""

from _t1_07 import COLDR, HOTR, RM, flow, machine, reservoir

from phb.figlib import FULL, figure

TH, TC = 400.0, 300.0
ETA_R, ETA_X = 1 - TC / TH, 0.30
QX = 100.0
WX = ETA_X * QX
QXC = QX - WX
RH = WX / ETA_R                     # the heat that R backward gives to the hot reservoir
RC = RH - WX                        # the heat that R backward takes from the cold one
NET = RC - QXC
assert ETA_R == 0.25 and round(WX, 9) == 30 and round(QXC, 9) == 70
assert round(RH, 9) == 120 and round(RC, 9) == 90 and round(NET, 9) == 20 and round(RH - QX, 9) == round(NET, 9)

Y, X = 1.0, 0.8

ALT = ("Two energy diagrams between a hot reservoir at 400 kelvins and a cold one at 300 kelvins. (a) The circle X on "
       "the left takes 100 joules from the hot reservoir, sends 30 joules of work to the right and 70 joules down to "
       "the cold reservoir. The 30 joules of work go into the circle R on the right, which takes 90 joules up from "
       "the cold reservoir and gives 120 joules to the hot one. (b) The two circles drawn as one, X plus R. It takes "
       "20 joules up from the cold reservoir and gives 20 joules to the hot one, with no work in or out.")


@figure("t1-07-theorem", size=(FULL, 2.3), panels=2, ratios=(3, 2), alt=ALT)
def theorem(a, b):
    reservoir(a, -1.6, 1.6, 2.0, 2.4, HOTR, "hot", r"400\,\mathrm{K}")
    reservoir(a, -1.6, 1.6, -0.4, 0.0, COLDR, "cold", r"300\,\mathrm{K}")
    flow(a, (-X, 2.0), (-X, Y + RM - 0.02), QX, "hot")
    flow(a, (-X, Y - RM + 0.02), (-X, 0.0), QXC, "cold")
    flow(a, (-X + RM - 0.02, Y), (X - RM + 0.02, Y), WX, "work")
    flow(a, (X, 0.0), (X, Y - RM + 0.02), RC, "cold", side="right")
    flow(a, (X, Y + RM - 0.02), (X, 2.0), RH, "hot", side="right")
    machine(a, -X, Y, "X")
    machine(a, X, Y, "R")
    a.caption = "X drives R backward"
    reservoir(b, -1.0, 1.0, 2.0, 2.4, HOTR, None, r"400\,\mathrm{K}")
    reservoir(b, -1.0, 1.0, -0.4, 0.0, COLDR, None, r"300\,\mathrm{K}")
    flow(b, (0, 0.0), (0, Y - RM + 0.02), NET, "cold", side="right")
    flow(b, (0, Y + RM - 0.02), (0, 2.0), NET, "hot", side="right")
    machine(b, 0, Y, "X + R", r=0.36)
    b.caption = "the pair"
