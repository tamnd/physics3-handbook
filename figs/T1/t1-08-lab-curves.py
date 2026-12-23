"""T1, Chapter 8, fig:ent-lab-curves. The simulated readings of lab:ent-ice-fusion, from _t1_08_lab.

(a) The temperature in the flask in the run with 99 g of ice, every tenth second, rounded to the step of the probe. (b) The
heat that melted the ice against its mass for the five runs, with the least-squares line, slope 323 kJ/kg.
"""

from _t1_08_lab import CURVE, CUT, QS, ROWS, SLOPE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Simulated readings in two graphs. (a) The temperature in the flask against the time, from 0 to 7 minutes. It starts "
       "at 36.8 degrees Celsius, falls to 17 degrees in the first minute, and flattens to 8.8 degrees after six "
       "minutes. (b) The heat that melted the ice, from 0 to 40 kilojoules, against the mass of the ice, from 0 to "
       "140 grams. The five points lie on a straight line through zero.")


@figure("t1-08-lab-curves", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def curves(a, b):
    f = ph.Frame(a, (0, 7), (0, 40), box=(0, 0, 2.05, 1.75))
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=range(0, 8), yticks=range(0, 41, 10), over=0.15)
    for t, temp in CURVE[::10]:
        f.point(t / 60, round(temp / 0.0625) * 0.0625, color="accent", r=1.1)
    a.caption = "one run"
    g = ph.Frame(b, (0, 140), (0, 45), box=(0, 0, 2.05, 1.75))
    g.axes("m", r"Q_\mathrm{melt}", "g", "kJ", xticks=range(0, 141, 40), yticks=range(0, 41, 10), over=0.15)
    g.curve(lambda m: CUT + SLOPE * m, 0, 135, color="ink", width=style.VECTOR)
    for r, q in zip(ROWS, QS):
        g.point(r[0], q, color="accent", r=1.9)
    b.caption = "five runs"
