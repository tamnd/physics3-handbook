"""Q1, Chapter 3, fig:bbr-tungsten-resistance. The resistance of tungsten over its value at 295 K against temperature:
Forsythe and Worthing (1925), the table of the lab (data/Q1/forsythe-worthing1925), and the resistivity of Desai and
others (1984) from data/E1/resistivity-nist, each divided by its own value at 295 K. The band marks the range of the
lab, 1500 to 2250 K.

The program checks the text: the two sources agree within 1.5 percent from 300 to 3000 K.
"""

import csv
import os

from _q1_03b import RATIO, TW, interp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data", "E1", "resistivity-nist", "extract", "tungsten.csv")) as fh:
    DES = [(float(r["T_K"]), float(r["rho_1e-8_ohm_m"])) for r in csv.DictReader(fh)]
D295 = interp([t for t, _ in DES], [r for _, r in DES], 295.0)
DQ = [(t, r / D295) for t, r in DES if t >= 295]
TS = [t for t, _, _ in TW]
DIFF = [interp(TS, RATIO, t) / q - 1 for t, q in DQ if t <= 3000]
assert max(abs(d) for d in DIFF) < 0.015 and f"{RATIO[-1]:.1f}" == "22.1"
assert f"{interp(TS, RATIO, 1500):.1f}" == "7.6" and f"{interp(TS, RATIO, 2250):.1f}" == "12.3"

ALT = ("A plot of the resistance over its value at 295 K, from 0 to 25, against temperature from 0 to 3600 K. A "
       "shaded band covers 1500 to 2250 K. Small dots, named in a legend as Forsythe and Worthing 1925, run from "
       "1 at 300 K on a line that bends a little upward to 22.1 at 3655 K. Open circles, named in the legend as "
       "Desai and others 1984, lie on the same line from 300 to 3600 K, a little above it at the right end. In "
       "the band the ratio runs from 7.6 to 12.3.")


@figure("q1-03-tungsten-resistance", size=(FULL, 2.4), alt=ALT)
def tungsten_resistance(c):
    g = ph.Frame(c, (0, 3700), (0, 25), box=(0, 0, 9.0, 3.3))
    g.axes("T", r"R_\mathrm{f}/R_{295}", "K", "", xticks=[0, 1000, 2000, 3000], yticks=[0, 5, 10, 15, 20, 25])
    c.region([g(1500, 0), g(2250, 0), g(2250, 25), g(1500, 25)], color="series3", k=0.85)
    c.text(g(1875, 23.5), "lab", pos="center", size="footnotesize")
    for t, q in DQ:
        g.point(t, q, color="series2", r=2.4, hollow=True)
    for t, q in zip(TS, RATIO):
        g.point(t, q, color="series1", r=1.4)
    c.point(g(2400, 6.0), color="series1", r=1.4)
    c.text(g(2520, 6.0), "Forsythe and Worthing 1925", pos="right", size="footnotesize")
    c.point(g(2400, 3.0), color="series2", r=2.4, hollow=True)
    c.text(g(2520, 3.0), "Desai and others 1984", pos="right", size="footnotesize")
