"""F2, Chapter 9, fig:lsq-exr-ohm (exr:lsq-ohm). The circuit and the simulated readings of Ohm's law.

Left: a supply (a cell), an ammeter and a resistor R in one loop, and a voltmeter across the resistor. Right: the five
simulated readings of _f2_09, OH_V in V against OH_I in mA, with bars of +-OH_UV, drawn to scale: at this scale a bar
of 0.010 V is shorter than the dot is wide. The asserts check the numbers of the exercise and the frame.
"""

from _f2_09 import OH_I, OH_UV, OH_V

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

MA = [1000 * i for i in OH_I]
assert MA == [10.0, 20.0, 30.0, 40.0, 50.0] and OH_UV == 0.010
assert [f"{v:.3f}" for v in OH_V] == ["0.456", "0.960", "1.408", "1.892", "2.350"]
Y1 = 2.6
assert all(0 < v - OH_UV and v + OH_UV < Y1 for v in OH_V)
KY = 1.8 / Y1                                    # inches per volt
assert 2 * OH_UV * KY * 72 < 2 * 1.8             # the whole bar, in pt, is shorter than the dot

ALT = ("Two panels. (a) A circuit of one loop with a cell, an ammeter A on the top wire and a resistor R on the "
       "right side, and a voltmeter V joined across the resistor. (b) A plot of V in V, from 0 to 2.5, against I "
       "in mA, from 0 to 50, with five dots at 10, 20, 30, 40 and 50 mA rising in a straight row from 0.456 to "
       "2.350 V. Their bars of 0.010 V are hidden by the dots. The word simulated stands in the lower right corner.")


def circuit(c):
    h, w, wv = 1.3, 1.1, 1.75
    ph.battery(c, (0, 0), (0, h))
    ph.meter(c, (0, h), (w, h), kind="A")
    ph.resistor(c, (w, h), (w, 0), label="R", size=0.6, side=-1)
    ph.wire(c, [(w, 0), (0, 0)])
    ph.wire(c, [(w, h), (wv, h)])
    ph.meter(c, (wv, h), (wv, 0), kind="V")
    ph.wire(c, [(wv, 0), (w, 0)])
    ph.junction(c, (w, h))
    ph.junction(c, (w, 0))


def readings(c):
    f = ph.Frame(c, (0, 55), (0, Y1), box=(0, 0, 2.0, 1.8))
    f.axes("I", "V", "mA", "V", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 0.5, 1.0, 1.5, 2.0, 2.5),
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"], grid=False, over=0.12)
    f.errorbars(MA, OH_V, yerr=OH_UV, color="accent", r=1.8, cap=3.0)
    c.label(f(55, 0.1), r"\text{simulated}", pos="above left", gap=2, color="muted")


@figure("f2-09-exr-ohm", size=(WIDE, 2.4), panels=2, share=False, ratios=(0.85, 1.15), alt=ALT)
def exr_ohm(a, b):
    circuit(a)
    readings(b)
