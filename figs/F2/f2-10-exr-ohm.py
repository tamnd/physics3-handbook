"""F2, Chapter 10, fig:gof-exr-ohm. The five simulated readings of the resistor and their residuals (exr:gof-ohm).

(a) The voltages OH_V against the currents OH_I of _f2_10, the simulated readings of Chapter 9, with the weighted
line OH_FIT (u = 0.010 V for each voltage, a bar hidden by its dot at this scale). (b) The normalized residuals
OH_FIT.nres against the current, with a grey band from -1 to +1. The asserts check the numbers of the caption.
"""

from _f2_10 import OH_FIT, OH_I, OH_V

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert OH_I == [10.0, 20.0, 30.0, 40.0, 50.0] and len(OH_V) == 5
assert [f"{v:+.2f}" for v in OH_FIT.nres] == ["-1.32", "+1.88", "-0.52", "+0.68", "-0.72"]
assert 0 < min(OH_V) and max(OH_V) < 2.5 and abs(OH_FIT.at(0)) < 0.05
assert max(abs(v) for v in OH_FIT.nres) < 2.5 and (f"{OH_V[0]:.2f}", f"{OH_V[-1]:.2f}") == ("0.46", "2.35")

ALT = ("Two panels. (a) A plot of the voltage V in V, from 0 to 2.5, against the current I in mA, from 0 to 55: "
       "five dots at 10, 20, 30, 40 and 50 mA, from about 0.46 V to about 2.35 V, close to a straight line that "
       "starts near the origin. The word simulated stands in the upper left. (b) The normalized residuals d/u, "
       "from -3 to 3, against I, with a grey band from -1 to +1: five dots at -1.32, +1.88, -0.52, +0.68 and -0.72, "
       "the second above the band, the first a little below it, the other three inside it.")


def data(c):
    f = ph.Frame(c, (0, 55), (0, 2.5), box=(0, 0, 1.75, 1.8))
    f.axes("I", "V", "mA", "V", xticks=(0, 10, 20, 30, 40, 50), xticklabels=("0", "", "20", "", "40", ""),
           yticks=(0, 1, 2), grid=False, over=0.12)
    f.curve(OH_FIT.at, 0, 55, color="accent", width=style.VECTOR)
    for x, y in zip(OH_I, OH_V):
        f.point(x, y, color="ink", r=1.8)
    c.label(f(3, 2.5), r"\text{simulated}", pos="below right", gap=2, color="muted")


def residuals(c):
    f = ph.Frame(c, (0, 55), (-3, 3), box=(0, 0, 1.75, 1.8))
    f.axes("I", "d/u", "mA", "", xticks=(0, 10, 20, 30, 40, 50), xticklabels=("0", "", "20", "", "40", ""),
           yticks=(-3, -2, -1, 0, 1, 2, 3), grid=False, over=0.12)
    c.polygon([f(0, -1), f(55, -1), f(55, 1), f(0, 1)], color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(55, 0), color="muted", width=style.CONSTR)
    for x, v in zip(OH_I, OH_FIT.nres):
        f.point(x, v, color="accent", r=2.0)


@figure("f2-10-exr-ohm", size=(4.2, 2.2), panels=2, share=False, ratios=(1, 1), alt=ALT)
def exr_ohm(a, b):
    data(a)
    residuals(b)
