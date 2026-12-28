"""E2, Chapter 2, fig:sig-rlc-circuits. One series RLC circuit read in two places: (a) across the resistor, a
band-pass; (b) across the capacitor, a low-pass of the second order.
"""

from _e2_01 import ground, terminal
from _e2_02 import ac_source

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("Two circuits, each a source of a sine V in in series with a coil L, a capacitor C and a resistor R. In the "
       "first, the band-pass, the parts go in the order L, C along the top and R down to ground, and the output V out "
       "is taken across the resistor. In the second, the low-pass, the order is R, L along the top and C down to "
       "ground, and the output is taken across the capacitor.")


def series(c, first, second, down, names):
    ac_source(c, (0, 0), (0, 1.2), r"\hat{V}_\mathrm{in}", side=1)
    ph.wire(c, [(0, 1.2), (0.1, 1.2)])
    first(c, (0.1, 1.2), (0.85, 1.2), names[0])
    second(c, (0.85, 1.2), (1.6, 1.2), names[1])
    ph.wire(c, [(1.6, 1.2), (2.3, 1.2)])
    down(c, (1.8, 1.2), (1.8, 0.0), names[2])
    ph.junction(c, (1.8, 1.2))
    ph.junction(c, (1.8, 0.0))
    ph.wire(c, [(0, 0), (2.3, 0)])
    terminal(c, (2.3, 1.2))
    terminal(c, (2.3, 0.0))
    c.label((2.3, 0.6), r"\hat{V}_\mathrm{out}", pos="right", size="footnotesize")
    ground(c, (0.9, 0.0))


def r_(c, p, q, name, side=1):
    ph.resistor(c, p, q, name, size=0.5, side=side)


def l_(c, p, q, name, side=1):
    ph.inductor(c, p, q, name, size=0.5, loops=4, side=side)


def c_(c, p, q, name, side=1):
    ph.capacitor(c, p, q, name, side=side)


@figure("e2-02-rlc-circuits", size=(WIDE, 1.8), panels=2, alt=ALT)
def rlc_circuits(a, b):
    series(a, l_, c_, lambda cv, p, q, n: r_(cv, p, q, n, side=-1), ("L", "C", "R"))
    a.caption = "band-pass"
    series(b, r_, l_, lambda cv, p, q, n: c_(cv, p, q, n, side=-1), ("R", "L", "C"))
    b.caption = "low-pass"
