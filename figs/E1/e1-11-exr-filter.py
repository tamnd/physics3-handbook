"""E1, Chapter 11, fig:lac-exr-filter. A filter of a resistor R and a capacitor C for exr:lac-filter: the input
V_in drives R and C in series, and the output V_out is the voltage across C, with nothing joined to the output."""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ALT = ("A circuit with two input terminals on the left, marked V in, and two output terminals on the right, marked V "
       "out. A resistor R runs along the top from the upper input terminal to the upper output terminal. A capacitor "
       "C joins the top wire to the bottom wire just before the output, so the output is the voltage across the "
       "capacitor.")


@figure("e1-11-exr-filter", size=(HALF + 0.6, 1.5), alt=ALT)
def exr_filter(c):
    y = 1.0
    for x in (0, 2.6):
        c.point((x, y), color="ink", r=2.0, hollow=True)
        c.point((x, 0), color="ink", r=2.0, hollow=True)
    ph.resistor(c, (0, y), (1.4, y), "R", size=0.7)
    ph.wire(c, [(1.4, y), (2.6, y)])
    ph.wire(c, [(0, 0), (2.6, 0)])
    ph.capacitor(c, (1.9, y), (1.9, 0), "C", side=-1)
    ph.junction(c, (1.9, y))
    ph.junction(c, (1.9, 0))
    c.arrow((-0.15, 0.1), (-0.15, y - 0.1), color="ink", width=style.CTRL)
    c.label((-0.15, y / 2), r"V_\mathrm{in}", pos="left")
    c.arrow((2.75, 0.1), (2.75, y - 0.1), color="ink", width=style.CTRL)
    c.label((2.75, y / 2), r"V_\mathrm{out}", pos="right")
