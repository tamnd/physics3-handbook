"""F2, Chapter 9, fig:lsq-exr-design (exr:lsq-design). Two designs of six lengths on one axis from 0.3 m to 1.5 m.

Above: the six lengths of the lab, PE_L of _f2_09, spread evenly. Below: three dots stacked at the shortest length
and three at the longest. The asserts check that the lengths run from 0.3 m to 1.5 m in even steps.
"""

from _f2_09 import PE_L

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert len(PE_L) == 6 and (PE_L[0], PE_L[-1]) == (0.300, 1.500)
assert all(abs(b - a - 0.240) < 1e-12 for a, b in zip(PE_L, PE_L[1:]))
ENDS = (PE_L[0], PE_L[-1])
YTOP, YLOW = 2.3, (0.45, 0.85, 1.25)
XT = (0.3, 0.6, 0.9, 1.2, 1.5)

ALT = ("An axis of length L in m from 0.3 to 1.5, with ticks at 0.3, 0.6, 0.9, 1.2 and 1.5. Above it two rows of "
       "dots. The upper row, labelled six lengths spread evenly, has six dots at 0.30, 0.54, 0.78, 1.02, 1.26 and "
       "1.50 m. The lower row, labelled three at each end, has three dots stacked one above another at 0.3 m and "
       "three at 1.5 m, and nothing between.")


@figure("f2-09-exr-design", size=(WIDE, 1.9), alt=ALT)
def exr_design(c):
    f = ph.Frame(c, (0.2, 1.6), (0, 3.0), box=(0, 0, 3.6, 1.5))
    c.path([f(0.2, 0), f(1.6, 0) + (0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in XT:
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(1.6, 0) + (0.12, 0), ph.quantity("L", "m"), pos="right", gap=3)
    for x in PE_L:
        f.point(x, YTOP, color="accent", r=2.2)
    c.label(f(0.9, YTOP), r"\text{six lengths spread evenly}", pos="above", gap=6)
    for x in ENDS:
        for y in YLOW:
            f.point(x, y, color="accent", r=2.2)
    c.label(f(0.9, YLOW[1]), r"\text{three at each end}", pos="center", gap=0)
