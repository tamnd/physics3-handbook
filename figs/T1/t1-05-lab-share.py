"""T1, Chapter 5, fig:htr-lab-share. How fast the open mug cools against its temperature.

The dots are least-squares slopes over ten minutes of the simulated readings of the open mug; the dashed line is the mug
with the lid, (T - 21)/75.7 min. The shares of evaporation at 67.5, 51.6 and 35.5 degrees C are 41, 32 and 28 percent
(asserted in _t1_05_lab).
"""

from _t1_05_lab import RATES, TA, TAU

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
ALT = ("A graph of the rate of cooling, in kelvins per minute from 0 to 1.2, against the temperature of the mug "
       "from 20 to 75 degrees Celsius. Nine dots for the open mug rise from 0.19 at 31 degrees to 1.05 at 67.5 "
       "degrees and bend upward. A dashed straight line for the mug with the lid rises from zero at 21 degrees "
       "to 0.61 at 67.5 degrees. A double arrow at 67.5 degrees marks the gap between them as evaporation.")


@figure("t1-05-lab-share", size=(WIDE, 2.5), alt=ALT)
def share(c):
    f = ph.Frame(c, (20, 75), (0, 1.2), box=(0, 0, 3.2, 1.85))
    f.axes("T", "", r"^\circ\mathrm{C}", "", xticks=range(20, 71, 10), yticks=[0, 0.4, 0.8, 1.2], over=0.15)
    c.text((0, 2.0), "cooling (K/min)", pos="above right", gap=3, size="small")
    f.curve(lambda t: (t - TA) / TAU, TA, 73, color="series1", dash="dashed")
    for t, r in RATES:
        f.point(t, r, color="series2", r=2.2)
    t, r = RATES[0]
    c.arrow(f(t, (t - TA) / TAU + 0.02), f(t, r - 0.04), color="ink", width=style.CTRL, both=True)
    c.text(f(t, 0.86), "evaporation", pos="left", gap=4, size="small")
    c.text(f(47, 0.55), "open", pos="above left", gap=3, color="series2", size="small")
    c.text(f(55, (55 - TA) / TAU), "with the lid", pos="below right", gap=4, color="series1", size="small")
