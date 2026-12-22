"""S14, Chapter 6, fig:inr-lab-vt. The velocity of the coasting cart of lab:inr-coasting-cart against the time, for the
first run on each surface (SIMULATED readings, simulate_lab of _s14_06b: true accelerations -0.80, -0.25 and -0.10
m/s^2, a normal scatter of 0.02 m/s on each reading, default_rng(606)). Dots with error bars of 0.02 m/s every 0.1 s,
and the straight line fitted to each run: v = 0.968 - 0.820 t (carpet, to 0.8 s), 0.786 - 0.249 t (wooden floor) and
0.648 - 0.094 t (smooth table), to 1.5 s.
"""

from _s14_06b import LAB_RUNS, LAB_SHOW, LAB_SIGMA, LAB_SURFACES

from phb.figlib import figure, style
from phb.figlib import physics as ph

COLORS = ["series1", "series2", "series3"]
RUNS = [runs[LAB_SHOW] for runs in LAB_RUNS]
assert [f"{-r[2]:.3f}" for r in RUNS] == ["0.820", "0.249", "0.094"]

ALT = ("A graph of the velocity v in m/s, from 0 to 1.1, against the time t in s, from 0 to 1.6. Three sets of dots "
       "with short error bars, each with a straight line fitted through it. The carpet line falls steeply from near "
       "0.97 at 0 s to near 0.31 at 0.8 s. The wooden floor line falls from near 0.79 to near 0.41 at 1.5 s. The "
       "smooth table line falls least, from near 0.65 to near 0.51 at 1.5 s. Each line is marked with the name of "
       "its surface at its right end.")


@figure("s14-06-lab-vt", size=(5.1, 2.5), aspect="auto", alt=ALT)
def lab_vt(c):
    f = ph.Frame(c, (0, 1.6), (0, 1.1), box=(0.0, 0.0, 3.7, 2.1))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], over=(0.08, 0.06))
    for (ts, vs, slope, icpt), name, col in zip(RUNS, LAB_SURFACES, COLORS, strict=True):
        f.errorbars(ts, vs, yerr=LAB_SIGMA, color=col, r=1.5, cap=2.0)
        t1 = ts[-1]
        c.path([f(0, icpt), f(t1, icpt + slope * t1)], color=col, width=style.CURVE)
        c.text(f(t1, icpt + slope * t1), name, pos="right", gap=6, color=col)
