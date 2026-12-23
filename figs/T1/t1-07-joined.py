"""T1, Chapter 7, fig:sdl-joined. The two halves of the proof that the statements of Kelvin and Clausius are the same.

(a) An ordinary engine E takes 100 J from the hot reservoir, gives out 25 J of work and 75 J of heat to the cold
one. A machine C against Clausius moves the 75 J back up, with no work. The cold reservoir is left as it was, and
the pair turns 25 J from the hot reservoir into work, against Kelvin. (b) A machine K against Kelvin takes 25 J
from the hot reservoir and turns it all into work. The work drives a fridge F that takes 75 J from the cold
reservoir and gives 25 + 75 = 100 J to the hot one. The pair moves 75 J from cold to hot with no work, against
Clausius. The arrows are as wide as their energies. Asserted: the first law for each machine and for each pair.
"""

from _t1_07 import COLDR, HOTR, RM, flow, machine, reservoir

from phb.figlib import FULL, figure

QH, W = 100.0, 25.0
QC = QH - W                         # (a) E gives out 75 J
assert QC == 75 and QH - QC == W    # (a) the pair: the cold reservoir is even, the hot one gave 25 J as work
FH = W + QC                         # (b) F gives the hot reservoir 100 J
assert FH == 100 and FH - W == QC   # (b) the pair: the hot reservoir gains 75 J, the cold one loses 75 J

Y, X = 1.0, 0.8

ALT = ("Two energy diagrams, each with a hot reservoir at the top and a cold one at the bottom, and two circles "
       "between them. (a) The circle E on the left takes 100 joules from the hot reservoir, sends 25 joules of work "
       "out to the left and 75 joules down to the cold reservoir. The circle C on the right takes 75 joules up from "
       "the cold reservoir and gives 75 joules to the hot one. (b) The circle K on the left takes 25 joules from the "
       "hot reservoir and sends it all as work to the circle F on the right. F also takes 75 joules from the cold "
       "reservoir and gives 100 joules to the hot one.")


@figure("t1-07-joined", size=(FULL, 2.3), panels=2, alt=ALT)
def joined(a, b):
    for c in (a, b):
        reservoir(c, -1.6, 1.6, 2.0, 2.4, HOTR, "hot")
        reservoir(c, -1.6, 1.6, -0.4, 0.0, COLDR, "cold")
    # (a) E, and C against Clausius
    flow(a, (-X, 2.0), (-X, Y + RM - 0.02), QH, "hot")
    flow(a, (-X, Y - RM + 0.02), (-X, 0.0), QC, "cold")
    flow(a, (-X - RM + 0.02, Y), (-1.75, Y), W, "work", side="below")
    flow(a, (X, 0.0), (X, Y - RM + 0.02), QC, "cold", side="right")
    flow(a, (X, Y + RM - 0.02), (X, 2.0), QC, "hot", side="right")
    machine(a, -X, Y, "E")
    machine(a, X, Y, "C")
    a.caption = "Clausius fails, so Kelvin fails"
    # (b) K against Kelvin drives the fridge F
    flow(b, (-X, 2.0), (-X, Y + RM - 0.02), W, "hot")
    flow(b, (-X + RM - 0.02, Y), (X - RM + 0.02, Y), W, "work")
    flow(b, (X, 0.0), (X, Y - RM + 0.02), QC, "cold", side="right")
    flow(b, (X, Y + RM - 0.02), (X, 2.0), FH, "hot", side="right")
    machine(b, -X, Y, "K")
    machine(b, X, Y, "F")
    b.path([(-1.75, Y), (-1.75, Y)])             # the same width as (a), for one scale
    b.caption = "Kelvin fails, so Clausius fails"
