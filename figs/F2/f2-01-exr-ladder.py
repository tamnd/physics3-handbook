"""F2, Chapter 1, fig:msr-exr-ladder. A chain of four calibrations for 1 kg, as bars on a scale of powers of ten.

The standard uncertainties of the comparisons are those of the exercise: the national laboratory 10 ug, a second
national standard 30 ug, a calibration laboratory 0.5 mg and the balance of a factory 20 mg. The scale runs from 1 ug to
100 mg; each bar starts at 1 ug. The program checks that every bar ends inside the scale.
"""

import math

from phb.figlib import figure, style

STEPS = [("national laboratory", 10e-6, r"10\ \mu\mathrm{g}"),
         ("second national standard", 30e-6, r"30\ \mu\mathrm{g}"),
         ("calibration laboratory", 0.5e-3, r"0.5\ \mathrm{mg}"), ("factory balance", 20e-3, r"20\ \mathrm{mg}")]
E0, E1 = -6, -1                          # 1 ug to 100 mg, in grams
assert all(10.0 ** E0 < u < 10.0 ** E1 for _, u, _ in STEPS)
TICKS = [(-6, r"1\ \mu\mathrm{g}"), (-5, r"10\ \mu\mathrm{g}"), (-4, r"100\ \mu\mathrm{g}"), (-3, r"1\ \mathrm{mg}"),
         (-2, r"10\ \mathrm{mg}"), (-1, r"100\ \mathrm{mg}")]
K, DY = 0.5, 0.3

ALT = ("Four horizontal bars, one per row, on a scale of powers of ten from 1 microgram to 100 mg, each starting at "
       "1 microgram. The national laboratory ends at 10 micrograms, the second national standard at 30 micrograms, the "
       "calibration laboratory at 0.5 mg and the factory balance at 20 mg.")


def X(u):
    return (math.log10(u) - E0) * K


@figure("f2-01-exr-ladder", size=(4.45, 1.75), alt=ALT)
def exr_ladder(c):
    n = len(STEPS)
    for k, (name, u, lab) in enumerate(STEPS):
        y = (n - k) * DY
        c.text((-0.1, y), name, pos="left")
        c.segment((0, y), (X(10.0 ** E1), y), color="light", width=style.GRID)
        c.segment((0, y), (X(u), y), color="accent", width=4.0)
        c.label((X(u) + 0.05, y), lab, pos="right", gap=1.5, halo=True)
    c.path([(0, 0.0), (X(10.0 ** E1) + 0.12, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for e, lab in TICKS:
        c.tick((X(10.0 ** e), 0.0), (0, 1))
        c.label((X(10.0 ** e), 0.0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(10.0 ** E1) + 0.12, 0.0), "u", pos="right", gap=3)
