"""E4, Chapter 1, fig:bnd-power-line. The RMS field at the ground under a 400 kV line.

From _e4_01: three phases of 400/sqrt(3) kV at the height 12 m and 8 m apart, equivalent radius 0.21 m, with their
images in the ground; the charges come from the coefficients of potential (eq:bnd-wire-ground and the mutual terms).
Dashed: one phase at 231 kV by itself. Ink: the three phases. Thin: the reference level 5 kV/m [icnirp2010].
Asserted: 8.1 kV/m under one phase, 2.73 kV/m in the middle, 5.47 kV/m at 10.2 m (the peak), 1.18 kV/m at 30 m.
"""

from _e4_01 import X_PHASE, power_line, power_line_one
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = [i * 0.001 for i in range(0, 30001)]
PEAK = max(XS, key=power_line)
assert abs(power_line_one(0) / 1e3 - 8.1) < 0.05
assert abs(power_line(0) / 1e3 - 2.73) < 0.005
assert round(PEAK, 1) == 10.2 and abs(power_line(PEAK) / 1e3 - 5.47) < 0.005
assert abs(power_line(30) / 1e3 - 1.18) < 0.005
assert abs(power_line(-PEAK) - power_line(PEAK)) < 1e-6

ALT = ("The field at the ground in kilovolts per metre against the distance from the middle of the line, from "
       "minus 30 to 30 metres. A dashed bell for one phase peaks at 8.1 under the line. The ink curve for three "
       "phases has a dip to 2.7 in the middle and two peaks of 5.5 at about 10 metres to each side, marked by dots, "
       "then falls faster than the dashed curve. A thin horizontal line marks 5 kilovolts per metre. Three small "
       "marks at the top show where the phases hang, at minus 8, 0 and 8 metres.")


@figure("e4-01-power-line", size=(FULL * 0.8, 2.2), alt=ALT)
def power(c):
    f = ph.Frame(c, (-30.0, 30.0), (0.0, 9.0), box=(0, 0, 5.6, 2.8))
    f.axes("x", "E", "m", "kV/m", xticks=[-30, -20, -10, 0, 10, 20, 30], yticks=[0, 2, 4, 6, 8], grid=False,
           yat=-30.0)
    c.segment(f(-30, 5.0), f(30, 5.0), color="muted", width=style.GRID)
    c.label(f(30, 5.0), "5", pos="right", color="muted", size="footnotesize")
    f.curve(lambda x: power_line_one(x) / 1e3, color="ink", dash="dashed", n=400)
    f.curve(lambda x: power_line(x) / 1e3, color="ink", n=600)
    for s in (1, -1):
        f.point(s * PEAK, power_line(PEAK) / 1e3, color="accent")
    for x in X_PHASE:
        c.segment(f(x, 8.7), f(x, 9.0), color="ink", width=style.CURVE)
