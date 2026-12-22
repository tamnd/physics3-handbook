"""F2, Chapter 1, fig:msr-traceability-ladder. A traceability chain for a mass of 100 g, drawn as a ladder.

Each rung is a step of the chain with the typical standard uncertainty, for 100 g, that its own comparison adds: the
SI with h exact (no uncertainty), a Kibble balance at a national laboratory 1 ug, the national steel standards 5 ug,
a weight of a calibration laboratory 50 ug, the balance of a mint 1 mg, twenty coins 0.5 g and a kitchen scale 0.6
g. The scale is of powers of ten, from 0.1 ug to 1 g. The program checks that the uncertainty never falls down the
ladder and that it grows by more than five orders of magnitude from the Kibble balance to the kitchen scale.
"""

import math

from phb.figlib import FULL, figure, style

RUNGS = [(r"\text{SI, with }h\text{ exact}", 0.0, ""),
         ("Kibble balance, national laboratory", 1e-6, r"1\ \mu\mathrm{g}"),
         ("national steel standards", 5e-6, r"5\ \mu\mathrm{g}"),
         ("weight of a calibration laboratory", 50e-6, r"50\ \mu\mathrm{g}"),
         ("balance of a mint", 1e-3, r"1\ \mathrm{mg}"), ("twenty coins", 0.5, r"0.5\ \mathrm{g}"),
         ("kitchen scale", 0.6, r"0.6\ \mathrm{g}")]
US = [u for _, u, _ in RUNGS]
assert all(a <= b for a, b in zip(US, US[1:]))
assert math.log10(US[-1] / US[1]) > 5

E0, E1, K = -7, 0, 0.45              # powers of ten of the axis, in grams; inches per decade
DY = 0.3
TICKS = [(-7, r"0.1\ \mu\mathrm{g}"), (-6, r"1\ \mu\mathrm{g}"), (-5, r"10\ \mu\mathrm{g}"),
         (-4, r"100\ \mu\mathrm{g}"), (-3, r"1\ \mathrm{mg}"), 
         (-2, r"10\ \mathrm{mg}"), (-1, r"100\ \mathrm{mg}"), (0, r"1\ \mathrm{g}")]

ALT = ("A ladder of seven rungs from top to bottom, each a horizontal bar on a scale of powers of ten, from 0.1 "
       "micrograms to 1 g, for the typical standard uncertainty, for 100 g, that the comparison of that rung adds. "
       "The top rung, the SI with h exact, has no bar and is marked exact. Below it the bars end at 1 microgram for "
       "a Kibble balance at a national laboratory, 5 micrograms for the national steel standards, 50 micrograms for "
       "a weight of a calibration laboratory, 1 mg for the balance of a mint, 0.5 g for twenty coins and 0.6 g for a"
       " kitchen scale.")


def X(u):
    return (math.log10(u) - E0) * K


@figure("f2-01-traceability-ladder", size=(FULL, 2.85), alt=ALT)
def traceability_ladder(c):
    n = len(RUNGS)
    for k, (name, u, lab) in enumerate(RUNGS):
        y = (n - k) * DY
        c.label((-0.1, y), name, pos="left", math=name.startswith("\\text"))
        c.segment((0, y), (X(10 ** E1), y), color="light", width=style.GRID)
        if u == 0:
            c.point((0, y), color="ink", hollow=True, r=2.2)
            c.text((0.1, y), "exact", pos="right")
            continue
        c.segment((0, y), (X(u), y), color="accent", width=4.0)
        c.label((X(u) + 0.05, y), lab, pos="right", gap=1.5, halo=True)
        if k > 1:
            c.arrow((-0.05, y + DY - 0.07), (-0.05, y + 0.07), color="muted", width=style.CTRL)
    c.arrow((-0.05, n * DY - 0.07), (-0.05, (n - 1) * DY + 0.07), color="muted", width=style.CTRL)
    c.path([(0, 0.0), (X(10 ** E1) + 0.12, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for e, lab in TICKS:
        c.tick((X(10.0 ** e), 0.0), (0, 1))
        c.label((X(10.0 ** e), 0.0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(10 ** E1) + 0.12, 0.0), "u", pos="right", gap=3)
