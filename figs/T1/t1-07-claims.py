"""T1, Chapter 7, fig:sdl-claims, for exr:sdl-claims. Three claimed engines between 500 K and 300 K.

Each takes 1000 J from the hot reservoir in one cycle. (a) 300 J of work and 700 J of heat out: the first law holds
and eta = 0.30 is below the Carnot limit 1 - 300/500 = 0.40, so it is allowed. (b) 450 J and 550 J: the first law
holds, but eta = 0.45 beats the limit, against the second law. (c) 400 J and 700 J: 1100 J out for 1000 J in,
against the first law. The arrows are as wide as their energies. Asserted: the three verdicts.
"""

from _t1_07 import COLDR, HOTR, RM, flow, machine, reservoir

from phb.figlib import FULL, figure

TH, TC = 500.0, 300.0
LIMIT = 1 - TC / TH
CLAIMS = [(1000.0, 300.0, 700.0), (1000.0, 450.0, 550.0), (1000.0, 400.0, 700.0)]
first = [q == w + qc for q, w, qc in CLAIMS]
second = [w / q <= LIMIT + 1e-12 for q, w, qc in CLAIMS]
assert round(LIMIT, 9) == 0.4 and first == [True, True, False] and second == [True, False, True]

SW, Y = 0.0005, 1.0                 # the width of an arrow for each joule, and the height of the engines

ALT = ("Three energy diagrams side by side, each between a hot reservoir at 500 kelvins and a cold one at 300 "
       "kelvins. In each an arrow of 1000 joules comes down from the hot reservoir into the engine. (a) 300 joules "
       "of work go out to the right and 700 joules down to the cold reservoir. (b) 450 joules of work and 550 joules "
       "down. (c) 400 joules of work and 700 joules down.")


@figure("t1-07-claims", size=(FULL, 2.1), panels=3, alt=ALT)
def claims(*cs):
    for c, (q, w, qc) in zip(cs, CLAIMS):
        reservoir(c, -0.95, 0.95, 2.0, 2.4, HOTR, None, r"500\,\mathrm{K}")
        reservoir(c, -0.95, 0.95, -0.4, 0.0, COLDR, None, r"300\,\mathrm{K}")
        flow(c, (0, 2.0), (0, Y + RM - 0.02), q, "hot", s=SW)
        flow(c, (0, Y - RM + 0.02), (0, 0.0), qc, "cold", s=SW)
        flow(c, (RM - 0.02, Y), (1.15, Y), w, "work", s=SW)
        machine(c, 0, Y)
