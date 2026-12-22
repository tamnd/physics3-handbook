"""S14, Chapter 1, fig:msr-length-ladder. Lengths from 1 micrometre to the diameter of the Earth on a log scale.

The marks, as round values: a bacterium, 1 um; the thickness of a sheet of paper, 0.1 mm; a fingernail, 1 cm across;
a phone, 15 cm; a person, 1.7 m; the 100 m track; a marathon, 42 195 m; the diameter of the Earth, 12 742 km (twice
the mean radius R_E_mean of constants.yaml).
"""

from _s14_01 import log_axis

from phb.figlib import FULL, figure, style

THINGS = [(1e-6, "bacterium", 1), (1e-4, "sheet of paper", 1), (1e-2, "fingernail", 1), (0.15, "phone", 2),
          (1.7, "person", 1), (100.0, "100 m track", 2), (42195.0, "marathon", 1), (1.2742e7, "Earth", 1)]
TIER = {1: 0.55, 2: 1.05}

ALT = ("A horizontal axis of length on a log scale from 10 to the minus 6 metres to 10 to the 7 metres, with a tick "
       "at each power of ten. Eight dots on the axis, from left to right: bacterium, sheet of paper, fingernail, "
       "phone, person, 100 m track, marathon and Earth.")


@figure("s14-01-length-ladder", size=(FULL, 1.7), alt=ALT)
def ladder(c):
    X = log_axis(c, -6, 7, unit=0.42)
    c.label((7 * 0.42 + 0.2, 0), r"\mathrm{m}", pos="right", gap=4)
    for v, words, tier in THINGS:
        x = X(v)
        c.path([(x, 0), (x, TIER[tier] * 0.42)], color="muted", width=style.CONSTR)
        c.point((x, 0), color="accent", r=2.2)
        c.text((x, TIER[tier] * 0.42), words, pos="above")
