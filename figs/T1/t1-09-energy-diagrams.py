"""T1, Chapter 9, fig:frg-energy-diagrams. A fridge and a heat pump as engines run backward.

The energy diagrams of _t1_07, with the arrows as wide as their energies, for one cycle. (a) A fridge takes in
100 J of work and 150 J of heat from its cold box, and gives 250 J to the kitchen: K_fr = 1.5. (b) A heat pump takes
in 100 J of work and 290 J from the air outside, and gives 390 J to the house: K_hp = 3.9. Asserted: the first law
for both, and the two coefficients.
"""

from _t1_07 import COLDR, HOTR, RM, flow, machine, reservoir

from phb.figlib import FULL, figure

CASES = [(100.0, 150.0, 250.0, "kitchen", "box"), (100.0, 290.0, 390.0, "house", "air outside")]
assert all(w + qc == qh for w, qc, qh, *_ in CASES)
assert [qc / w for w, qc, *_ in CASES] == [1.5, 2.9] and [qh / w for w, _, qh, *_ in CASES] == [2.5, 3.9]

SW, Y = 0.00125, 1.0                # the width of an arrow for each joule, and the height of the machines

ALT = ("Two energy diagrams side by side, each with a hot reservoir above, a cold one below and a circle, the "
       "machine, between them. Every arrow points upward or into the machine. (a) A fridge: 100 joules of work "
       "come in from the left, 150 joules of heat come up from the box below, and 250 joules go up to the kitchen "
       "above. (b) A heat pump: 100 joules of work come in from the left, 290 joules come up from the air outside, "
       "and 390 joules go up to the house.")


@figure("t1-09-energy-diagrams", size=(FULL, 2.2), panels=2, alt=ALT)
def energy_diagrams(a, b):
    for c, (w, qc, qh, hot, cold), title in zip((a, b), CASES, ("a fridge", "a heat pump")):
        reservoir(c, -1.0, 1.0, 2.0, 2.4, HOTR, hot)
        reservoir(c, -1.0, 1.0, -0.4, 0.0, COLDR, cold)
        flow(c, (0, Y + RM - 0.02), (0, 2.0), qh, "hot", s=SW, side="right")
        flow(c, (0, 0.0), (0, Y - RM + 0.02), qc, "cold", s=SW, side="right")
        flow(c, (-1.2, Y), (-RM + 0.02, Y), w, "work", s=SW)
        machine(c, 0, Y)
        c.caption = title
