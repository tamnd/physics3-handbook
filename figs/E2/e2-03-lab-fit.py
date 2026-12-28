"""E2, Chapter 3, fig:dio-lab-fit. The simulated record of lab:dio-iv on a log scale, with the fitted lines.

The points are the currents (V_A - V_D)/R of the record of _e2_03 (LAB_1N4148 and LAB_LED), against V_D. The lines are
the least-squares fits of ln I against V_D (_e2_03.lab_fit): the 1N4148 gives n = 2.04 and I_S = 8.2 nA, the red LED
n = 1.89 and I_S = 1.7e-18 A. The record is simulated, not measured.
"""

import math

from _e2_03 import LAB_1N4148, LAB_LED, lab_fit

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FITS = [lab_fit(rows) for rows in (LAB_1N4148, LAB_LED)]
assert abs(FITS[0][5] - 2.04) < 0.005 and abs(FITS[1][5] - 1.89) < 0.005
assert abs(math.exp(FITS[0][2]) - 8.2e-9) < 0.1e-9 and abs(math.exp(FITS[1][2]) - 1.7e-18) < 0.1e-18
NAMES = {-6: r"1\ \mu\mathrm{A}", -5: r"10\ \mu\mathrm{A}", -4: r"0.1\ \mathrm{mA}", -3: r"1\ \mathrm{mA}",
         -2: r"10\ \mathrm{mA}"}

ALT = ("A graph of current on a logarithmic scale, from 1 microampere to 10 milliamperes, against the voltage of the "
       "diode, from 0.2 to 1.8 volts. Seven filled dots for the small silicon diode lie on a straight line from 3 "
       "microamperes at 0.31 volts to 2 milliamperes at 0.65 volts, marked n equals 2.04. Seven open dots for the red "
       "LED lie on a second straight line, nearly parallel to the first, from 3 microamperes at 1.37 volts to 1.5 "
       "milliamperes at 1.68 volts, marked n equals 1.89. The two lines are about 1.05 volts apart.")


@figure("e2-03-lab-fit", size=(WIDE, 2.2), alt=ALT)
def lab_fit_fig(c):
    f = ph.Frame(c, (0.2, 1.8), (-6, -2), box=(0, 0, 3.4, 1.8))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "", xticks=[0.2, 0.6, 1.0, 1.4, 1.8],
           xticklabels=["0.2", "0.6", "1.0", "1.4", "1.8"], yticks=[-6, -5, -4, -3, -2],
           yticklabels=[NAMES[k] for k in range(-6, -1)])
    for k in range(-6, -2):
        for m in range(2, 10):
            c.tick(f(0.2, k + math.log10(m)), (1, 0), length=1.6)
    for (vs, cs, a, b, _, n), hollow, color, name in (
            (FITS[0], False, "ink", "1N4148"), (FITS[1], True, "accent", "red LED")):
        lo, hi = vs[0] - 0.04, vs[-1] + 0.04
        f.curve(lambda v, a=a, b=b: (a + b * v) / math.log(10), lo, hi, color=color, width=style.VECTOR)
        for v, i in zip(vs, cs):
            c.point(f(v, math.log10(i)), r=1.9, color=color, hollow=hollow)

        def on_line(k, a=a, b=b):
            """The voltage where the fitted line reaches the current 10^k A."""
            return (k * math.log(10) - a) / b
        # the name to the left of the line at 1 mA, the slope to the right of it at 25 uA, clear of the points
        c.text(f(on_line(-3.0) - 0.03, -3.0), name, pos="left", size="footnotesize", color=color, halo=True)
        c.label(f(on_line(-4.6) + 0.03, -4.6), rf"n = {n:.2f}", pos="right", size="footnotesize", color=color, halo=True)
