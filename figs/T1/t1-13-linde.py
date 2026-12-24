"""T1, Chapter 13, fig:rgs-linde. Linde's machine with a counterflow heat exchanger, for nitrogen from 200 bar.

A drawing of the idea, not to scale. The temperatures come from nitrogen-isobars.csv and nitrogen-boiling.csv of
data/T1/nist-webbook-real-gases [@lemmon2026]. In steady running a share y turns to liquid, and the gas that goes back
starts as saturated vapour at 77 K. So the gas enters the valve with H = y H_l + (1 - y) H_v, which on the isobar of
200 bar is 165 K. Asserted: 165 K and y = 0.074.
"""

from _t1_13 import FLUID, GLASS, NIST, STEEL, Isobars, rect, rows

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph  # noqa: F401  the physics marks are registered on import

N = Isobars()
BOIL = min(rows(NIST, "nitrogen-boiling"), key=lambda r: abs(r["p_MPa"] - 0.101325))
Y = (N.h(0.1, 300) - N.h(20.0, 300)) / (N.h(0.1, 300) - BOIL["H_l"])
assert round(Y, 3) == 0.074 and round(BOIL["T_K"]) == 77
assert round(N.t_of(20.0, Y * BOIL["H_l"] + (1 - Y) * BOIL["H_v"])) in (164, 165)

ALT = ("A loop of tubes. At the left a compressor sends gas at 200 bar through a cooler. It enters the inner tube of a "
       "long double tube at 300 kelvin and flows to the right. It leaves at 165 kelvin, passes a valve and drops to 1 "
       "bar and 77 kelvin in a vessel, with liquid at the bottom. The rest of the gas goes back to the left through "
       "the outer tube, warms to 300 kelvin and returns to the compressor.")


@figure("t1-13-linde", size=(WIDE, 2.7), alt=ALT)
def linde(c):
    w = style.VECTOR
    rect(c, 1.05, 1.15, 3.15, 1.65, GLASS, width=w)
    rect(c, 0.5, 1.33, 3.6, 1.47, tint("series2", 0.55), width=style.CTRL)
    rect(c, 0.0, 1.22, 0.5, 1.58, tint("series1", 0.75), width=w)
    c.text((0.25, 1.58), "cooler", pos="above", gap=4)
    c.path([(-0.55, 0.62), (-0.55, 1.4), (0.0, 1.4)], color="ink", width=w, arrow="->")
    rect(c, -0.85, 0.12, -0.25, 0.62, STEEL, width=w)
    c.text((-0.55, 0.12), "compressor", pos="below", gap=4)
    c.path([(1.25, 1.15), (1.25, 0.37), (-0.25, 0.37)], color="series1", width=w, arrow="->")
    c.polygon([(3.6, 1.28), (3.6, 1.52), (3.74, 1.4)], fill=STEEL, color="ink", width=style.CTRL)
    c.polygon([(3.88, 1.28), (3.88, 1.52), (3.74, 1.4)], fill=STEEL, color="ink", width=style.CTRL)
    c.text((3.74, 1.52), "valve", pos="above", gap=4)
    c.path([(3.88, 1.4), (4.1, 1.4), (4.1, 0.85)], color="ink", width=w, arrow="->")
    rect(c, 3.55, 0.0, 4.65, 0.9, None, width=w)
    rect(c, 3.56, 0.01, 4.64, 0.3, FLUID, color=None)
    c.text((4.1, 0.15), "liquid", pos="center")
    c.path([(3.55, 0.6), (2.95, 0.6), (2.95, 1.15)], color="series1", width=w, arrow="->")
    c.path([(1.5, 1.4), (2.0, 1.4)], color="ink", width=style.CTRL, arrow="->")
    c.path([(2.7, 1.23), (2.2, 1.23)], color="series1", width=style.CTRL, arrow="->")
    c.label((0.98, 1.68), r"300\ \mathrm{K}", pos="above", gap=2, size="footnotesize")
    c.label((3.25, 1.68), r"165\ \mathrm{K}", pos="above", gap=2, size="footnotesize")
    c.label((3.25, 0.6), r"77\ \mathrm{K}", pos="below", gap=3, color="series1", size="footnotesize")
    c.label((1.25, 0.72), r"300\ \mathrm{K}", pos="right", gap=3, color="series1", size="footnotesize")
    c.label((2.1, 1.65), r"200\ \mathrm{bar}", pos="above", gap=3, size="footnotesize")
    c.label((0.5, 0.37), r"1\ \mathrm{bar}", pos="below", gap=3, color="series1", size="footnotesize")
