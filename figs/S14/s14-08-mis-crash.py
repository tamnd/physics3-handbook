"""S14, Chapter 8, fig:trd-mis-crash (mis:trd-bigger-pushes, a MODEL, not a measurement). Cart A of 1.0 kg at
0.50 m/s runs into cart B of 0.25 kg at rest, with a light spring bumper and no losses (CR_* of _s14_08b). (a) The push
of A on B (series1, up) and the push of B on A (series2, down) against the time in ms: two half sines of 0.050 s, the
largest 6.3 N, mirror images, each with the area 0.20 N s. (b) The velocities: A from 0.50 to 0.30 m/s, B from 0 to
0.80 m/s.
"""

import numpy as np
from _s14_08b import CR_DVA, CR_DVB, CR_MA, CR_MB, CR_T, CR_T0, CR_V0, crash_area, crash_force

from phb.figlib import figure, style
from phb.figlib import physics as ph

T1 = 0.075                                      # s, the end of the graphs
TS = np.linspace(0.0, T1, 301)
assert f"{CR_V0 + CR_DVA:.2f} {CR_DVB:.2f}" == "0.30 0.80" and CR_T0 + CR_T < T1

ALT = ("Two graphs against the time in milliseconds, from 0 to 75. (a) The force in newtons, from minus 9 to 9. A "
       "hump above the axis and a dip below it start at 10 and "
       "end at 60 milliseconds. Above the hump is the mark push of A on B, and below the dip the mark push of B on A. The dip is the mirror image of the hump. (b) The velocity in metres per second, from "
       "0 to 0.9. The line of cart A starts at 0.5 and falls smoothly to 0.3. The line of cart B starts at 0 and "
       "rises smoothly to 0.8. Both change only between 10 and 60 milliseconds.")


@figure("s14-08-mis-crash", panels=2, size=(5.3, 2.3), share=False, alt=ALT)
def mis_crash(a, b):
    ms = TS * 1000
    f = ph.Frame(a, (0, 75), (-9, 9), box=(0.0, 0.0, 2.0, 1.6))
    f.axes("t", "F", "ms", "N", xticks=[0, 20, 40, 60], yticks=[-6, -3, 0, 3, 6], over=(0.06, 0.08))
    a.path([f(0, 0), f(75, 0)], color="ink", width=style.AXIS)          # the line F = 0
    on_b = [crash_force(t) for t in TS]
    f.curve((ms, on_b), color="series1")
    f.curve((ms, [-x for x in on_b]), color="series2")
    a.text(f(35, 7.8), "push of A on B", pos="center", color="series1")
    a.text(f(35, -7.8), "push of B on A", pos="center", color="series2")
    g = ph.Frame(b, (0, 75), (0, 0.9), box=(0.0, 0.0, 2.0, 1.6))
    g.axes("t", "v", "ms", "m/s", xticks=[0, 20, 40, 60], yticks=[0, 0.2, 0.4, 0.6, 0.8],
           yticklabels=["0", "0.2", "0.4", "0.6", "0.8"], over=(0.06, 0.08))
    g.curve((ms, [CR_V0 - crash_area(t) / CR_MA for t in TS]), color="series2")
    g.curve((ms, [crash_area(t) / CR_MB for t in TS]), color="series1")
    b.text(g(70, CR_V0 + CR_DVA), "cart A", pos="below", gap=4, color="series2")
    b.text(g(70, CR_DVB), "cart B", pos="below", gap=4, color="series1")
