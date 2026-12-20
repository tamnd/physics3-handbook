"""M2, Chapter 10, fig:dsp-exr-two-buoys (exercise). Computed, not measured: the swell ridge at two buoys A and B
from one storm, as f = m (t - t0) with t in days from 1 March 00:00 UTC, t0 = 0.5 d, m_A = 0.016 Hz/d and
m_B = 0.008 Hz/d. Only the parts from 0.040 Hz to 0.080 Hz are drawn, with the end points marked:
A from (3.0 d, 0.040 Hz) to (5.5 d, 0.080 Hz), B from (5.5 d, 0.040 Hz) to (10.5 d, 0.080 Hz)."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10c import EXR_M, EXR_T0

ALT = ("The frequency of the swell peak against time at two buoys, A and B, for the same storm. At buoy A the "
       "frequency climbs on a straight line from 0.040 hertz on day 3.0 to 0.080 hertz on day 5.5. At buoy B it "
       "climbs on a less steep line from 0.040 hertz on day 5.5 to 0.080 hertz on day 10.5.")

PTS = {"A": ((3.0, 0.040), (5.5, 0.080)), "B": ((5.5, 0.040), (10.5, 0.080))}
for (name, ((t1, f1), (t2, f2))), m in zip(PTS.items(), EXR_M):
    assert abs((f2 - f1) / (t2 - t1) - m) < 1e-12 and abs(t1 - f1 / m - EXR_T0) < 1e-12


@figure("m2-10-exr-two-buoys", size=(FULL, 2.4), alt=ALT)
def twobuoys(c):
    f = ph.Frame(c, (0, 12), (0, 0.09), box=(0, 0, 8.0, 3.4))
    f.axes("t", "f", "d", "Hz", xticks=range(0, 13), yticks=(0, 0.02, 0.04, 0.06, 0.08), over=0.3)
    for name, ((t1, f1), (t2, f2)) in PTS.items():
        col = "accent" if name == "A" else "ink"
        c.path([f(t1, f1), f(t2, f2)], color=col, width=style.CURVE)
        f.point(t1, f1, color=col)
        f.point(t2, f2, color=col)
        c.label(f(t2, f2), f"\\text{{{name}}}", pos="above", color=col)
