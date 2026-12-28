"""S15, Chapter 6, fig:imp-exr-lab (exr:imp-lab-strips): SIMULATED readings. The ten readings LS_R of _s15_06d.py
of phyphox "Acceleration with g", z up, one every 5 ms through the stop of a phone dropped 0.30 m onto a pillow.
Each bar is one strip, 5 ms wide. The dashed lines mark g and 8g.
"""

from _s15_06d import DTS, G, G8, LS_R

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert len(LS_R) == 10 and DTS == 0.005

ALT = ("A bar chart of ten simulated readings of a phone in metres per second squared, "
       "from 0 to 120, against the time t in "
       "milliseconds, from 0 to 50. Each bar is 5 milliseconds wide. The bars rise from 12 to a top of 110 at "
       "20 to 25 milliseconds and fall back to 20. Dashed lines across the chart at about 10 and about 78 are "
       "marked g and 8g.")


@figure("s15-06-exr-lab", size=(3.9, 1.9), alt=ALT)
def exr_lab(c):
    f = ph.Frame(c, (0, 55), (0, 125), box=(0.0, 0.0, 3.1, 1.5))
    f.axes("t", r"\text{reading}", "ms", "m/s^2", xticks=range(0, 51, 10), yticks=[0, 40, 80, 120], grid=False,
           over=(0.2, 0.12))
    for k, r in enumerate(LS_R):
        x0, x1 = 5 * k, 5 * (k + 1)
        c.path([tuple(f(x0, 0)), tuple(f(x1, 0)), tuple(f(x1, r)), tuple(f(x0, r))], color="ink",
               width=style.CTRL, closed=True, fill="muted!35")
    for y, name in ((G, "g"), (G8, "8g")):
        c.path([tuple(f(0, y)), tuple(f(55, y))], color="accent", width=style.CONSTR, dash="dashed")
        c.label(f(55, y), name, pos="right")
