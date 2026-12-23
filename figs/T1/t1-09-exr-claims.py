"""T1, Chapter 9, fig:frg-exr-claims, for exr:frg-claims. Three claimed heat pumps between 280 K and 315 K.

Each takes 100 J of work in one cycle. The Carnot limit of eq:frg-hp-limit is 315/35 = 9. (a) 300 J from the air
and 400 J to the house: the first law holds and K_hp = 4 is below 9, so it is allowed. (b) 900 J and 1000 J: the
first law holds, but K_hp = 10 beats the limit, against the second law. (c) 400 J and 450 J: 500 J in for 450 J
out, against the first law. The arrows are as wide as their energies. Asserted: the three verdicts.
"""

from _t1_07 import COLDR, HOTR, RM, flow, machine, reservoir

from phb.figlib import FULL, figure

TC, TH = 280.0, 315.0
LIMIT = TH / (TH - TC)
CLAIMS = [(100.0, 300.0, 400.0), (100.0, 900.0, 1000.0), (100.0, 400.0, 450.0)]
first = [w + qc == qh for w, qc, qh in CLAIMS]
second = [qh / w <= LIMIT + 1e-12 for w, qc, qh in CLAIMS]
assert LIMIT == 9.0 and first == [True, True, False] and second == [True, False, True]

SW, Y = 0.0005, 1.0                 # the width of an arrow for each joule, and the height of the machines

ALT = ("Three energy diagrams side by side, each between the air outside at 280 kelvins below and a house at 315 "
       "kelvins above. In each an arrow of 100 joules of work comes in from the left. (a) 300 joules come up from "
       "the air and 400 joules go up to the house. (b) 900 joules come up and 1000 joules go up. (c) 400 joules "
       "come up and 450 joules go up.")


@figure("t1-09-exr-claims", size=(FULL, 2.1), panels=3, alt=ALT)
def exr_claims(*cs):
    for c, (w, qc, qh) in zip(cs, CLAIMS):
        reservoir(c, -0.95, 0.95, 2.0, 2.4, HOTR, None, r"315\,\mathrm{K}")
        reservoir(c, -0.95, 0.95, -0.4, 0.0, COLDR, None, r"280\,\mathrm{K}")
        flow(c, (0, Y + RM - 0.02), (0, 2.0), qh, "hot", s=SW)
        flow(c, (0, 0.0), (0, Y - RM + 0.02), qc, "cold", s=SW)
        flow(c, (-1.15, Y), (-RM + 0.02, Y), w, "work", s=SW)
        machine(c, 0, Y)
