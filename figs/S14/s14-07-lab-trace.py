"""S14, Chapter 7, fig:snd-lab-trace. The reading of the phone along the path in the first run with the lightest
load of lab:snd-band-cart (SIMULATED, LAB_TRACES[0][0] of _s14_07b: 50 readings each second with a normal scatter of
0.06 m/s^2). Zero before the pull at 0.30 s, a rise in 0.10 s, a level part, the dip of the cushion at 1.40 s. The
strip from 0.6 to 1.2 s gives the mean, 1.48 m/s^2 (dashed, accent).
"""

from _s14_07b import LAB_READ, LAB_SHOW, LAB_T, LAB_TRACES, LAB_W0, LAB_W1

from phb.figlib import figure, style
from phb.figlib import physics as ph

TR = LAB_TRACES[LAB_SHOW[0]][LAB_SHOW[1]]
MEAN = LAB_READ[LAB_SHOW[0]][LAB_SHOW[1]]
assert f"{MEAN:.2f}" == "1.48" and min(TR) > -4.5 and max(TR) < 2.0

ALT = ("A graph of the acceleration a in metres per second squared, from -4.5 to 2.5, against the time t in seconds, "
       "from 0 to 2. A wiggly line stays near 0 until 0.3 s, rises quickly to about 1.5, and stays near 1.5 until "
       "1.4 s. There it dips steeply to about -4 and comes back to near 0 by 1.5 s. A shaded strip from 0.6 to "
       "1.2 s covers the level part, and a dashed line across the strip at 1.48 is marked mean. The dip is marked "
       "cushion.")


@figure("s14-07-lab-trace", size=(4.6, 2.2), aspect="auto", alt=ALT)
def lab_trace(c):
    f = ph.Frame(c, (0, 2.0), (-4.5, 2.5), box=(0.0, 0.0, 3.6, 1.8))
    f.axes("t", "a", "s", "m/s^2", xticks=[0, 0.5, 1.0, 1.5, 2.0], xticklabels=["0", "0.5", "1.0", "1.5", "2.0"],
           yticks=[-4, -2, 0, 2], over=(0.08, 0.2))
    c.region([f(LAB_W0, -4.5), f(LAB_W1, -4.5), f(LAB_W1, 2.5), f(LAB_W0, 2.5)], color="muted", k=0.8)
    f.curve((list(LAB_T), list(TR)), color="ink", width=style.CTRL)
    c.path([f(LAB_W0, MEAN), f(LAB_W1, MEAN)], color="accent", width=style.CURVE, dash="dashed")
    c.label(f(LAB_W1, MEAN), r"\text{mean } 1.48\,\mathrm{m/s^2}", pos="above right", gap=3, color="accent")
    c.text(f(1.5, -3.5), "cushion", pos="right", gap=3)
