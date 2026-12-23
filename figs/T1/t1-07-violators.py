"""T1, Chapter 7, fig:sdl-violators. The two machines that the second law forbids, as energy diagrams.

(a) A machine K against the Kelvin statement: it takes the heat Q from a single reservoir and gives it all out as
the work W_out = Q, so its two arrows are as wide as each other. (b) A machine C against the Clausius statement: it
takes the heat Q from the cold reservoir and gives the same Q to the hot one, with no work. The arrows are as wide
as their energies, with Q = 100 J for the drawing. Asserted: the first law for each machine.
"""

from _t1_07 import COLDR, HOTR, RM, S, flow, machine, reservoir

from phb.figlib import FULL, figure

Q = 100.0
W = Q
assert W == Q                       # (a): all of the heat becomes work
assert Q - Q == 0                   # (b): what C takes in, it gives out, and no work

Y = 1.0                             # the height of the machines

ALT = ("Two energy diagrams. (a) A long box at the top is a single reservoir. A circle K below it takes a broad arrow Q "
       "from the reservoir and sends an arrow of the same width to the right, the work W out equal to Q. There is no "
       "second reservoir. (b) A hot reservoir at the top and a cold one at the bottom, with a circle C between them. "
       "An arrow Q goes up from the cold reservoir into C, and an arrow Q of the same width goes up from C into the "
       "hot reservoir. No work goes in or out.")


@figure("t1-07-violators", size=(FULL, 2.2), panels=2, alt=ALT)
def violators(a, b):
    reservoir(a, -1.5, 1.5, 2.0, 2.4, HOTR, "reservoir")
    flow(a, (0, 2.0), (0, Y + RM - 0.02), Q, "hot", "Q")
    flow(a, (RM - 0.02, Y), (1.6, Y), W, "work", r"W_\mathrm{out} = Q")
    machine(a, 0, Y, "K")
    a.path([(-1.5, -0.4), (-1.5, -0.4)])          # the same height as (b), for one scale
    a.caption = "against Kelvin"
    reservoir(b, -1.5, 1.5, 2.0, 2.4, HOTR, "hot")
    reservoir(b, -1.5, 1.5, -0.4, 0.0, COLDR, "cold")
    flow(b, (0, 0.0), (0, Y - RM + 0.02), Q, "cold", "Q", side="right")
    flow(b, (0, Y + RM - 0.02), (0, 2.0), Q, "hot", "Q", side="right")
    machine(b, 0, Y, "C")
    b.caption = "against Clausius"
    assert S * Q < 2 * RM           # the arrows fit the circles
