"""T1, Chapter 10, fig:fre-water. The available work and the energy of a kilogram of water in a room at 20 °C.

(a) W_av = C[(T - T0) - T0 ln(T/T0)]: 2.99 kJ at 0 °C, 0 at 20 °C, 2.73 kJ at 40 °C, 22.7 kJ at 80 °C, 38.8 kJ at
100 °C. (b) C (T - T0): -83.7, 0, 83.7, 251 and 335 kJ. The scale of (b) is ten times coarser. Asserted.
"""

from _t1_10 import C_WATER, available

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def energy(t):
    return C_WATER * (t - 20) / 1000


assert [round(energy(t), 1) for t in (0, 20, 40, 80, 100)] == [-83.7, 0.0, 83.7, 251.2, 334.9]
assert round(available(80) / available(40)) == 8 and energy(80) == 3 * energy(40)

ALT = ("Two graphs against the temperature of the water, from 0 to 100 degrees Celsius. (a) The available work, from "
       "minus 10 to 40 kilojoules. The curve starts at 3.0 at 0 degrees, falls to 0 at 20 degrees, and rises ever "
       "steeper through 2.7 at 40 degrees and 23 at 80 degrees to 39 at 100 degrees. (b) The energy above that at 20 "
       "degrees, from minus 100 to 400 kilojoules. A straight line rises from minus 84 at 0 degrees through 0 at 20 "
       "degrees and 251 at 80 degrees to 335 at 100 degrees.")


@figure("t1-10-water", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def water(a, b):
    f = ph.Frame(a, (0, 100), (-10, 40), box=(0, 0, 1.75, 1.75))
    f.axes(r"\theta", r"W_\mathrm{av}", r"^\circ\mathrm{C}", "kJ", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[-10, 0, 10, 20, 30, 40], grid=True, over=0.1)
    f.curve(available, 0, 100, color="accent", width=style.CURVE)
    g = ph.Frame(b, (0, 100), (-100, 400), box=(0, 0, 1.75, 1.75))
    g.axes(r"\theta", r"U - U_0", r"^\circ\mathrm{C}", "kJ", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[-100, 0, 100, 200, 300, 400], grid=True, over=0.1)
    g.curve(energy, 0, 100, color="accent", width=style.CURVE)
    for t in (20, 40, 80):
        f.point(t, available(t), r=1.9, color="accent")
        g.point(t, energy(t), r=1.9, color="accent")
    a.label(f(40, 2.73), r"2.7\,\mathrm{kJ}", pos="above", gap=7, size="footnotesize")
    a.label(f(80, 22.7), r"23\,\mathrm{kJ}", pos="above left", gap=2, size="footnotesize")
    b.label(g(40, 83.7), r"84\,\mathrm{kJ}", pos="below right", gap=2, size="footnotesize")
    b.label(g(80, 251), r"251\,\mathrm{kJ}", pos="above left", gap=2, size="footnotesize")
    a.caption = "available work"
    b.caption = "energy"
