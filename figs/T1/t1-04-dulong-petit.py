"""T1, Chapter 4, fig:cal-dulong-petit. The table of Petit and Dulong (1819), page 403, as molar heat capacities.

The data are data/T1/petit-dulong-1819: the specific heat with water = 1 and the relative weight of the atom with
oxygen = 1. Their printed product times 16 (oxygen) and 4.186 J/(g K) (water) is the heat capacity of their atom in
today's units, J/(mol K); the figure divides it by 3R = 24.94 J/(mol K). The error bars are 1 percent, the size of
the spread of the products about their mean. For platinum the printed product 0.3740 is not the product of the
printed columns, 0.0314 x 11.16 = 0.3504; the hollow dot is that product. Asserted: the mean of the 13 printed
products 0.3753, which is 25.14 J/(mol K) or 1.008 times 3R; a spread of 1.3 percent; the highest bismuth at 1.028
and the lowest tellurium at 0.987; and the platinum product 0.941 times 3R.
"""

import csv
import os
import statistics

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data", "T1", "petit-dulong-1819", "extract", "table.csv"), newline="") as fh:
    ROWS = list(csv.DictReader(fh))

R3 = 3 * 8.314
TO_SI = 16 * 4.186
SYM = [r["symbol"] for r in ROWS]
Y = [float(r["product"]) * TO_SI / R3 for r in ROWS]
PROD = [float(r["product"]) for r in ROWS]
MEAN = statistics.mean(PROD)
assert len(ROWS) == 13 and round(MEAN, 4) == 0.3753
assert round(MEAN * TO_SI, 2) == 25.14 and round(MEAN * TO_SI / R3, 3) == 1.008
assert round(statistics.stdev(PROD) / MEAN * 100, 1) == 1.3
assert (SYM[Y.index(max(Y))], round(max(Y), 3), SYM[Y.index(min(Y))], round(min(Y), 3)) == ("Bi", 1.028, "Te", 0.987)
PT = SYM.index("Pt")
PT_CALC = float(ROWS[PT]["c_water1"]) * float(ROWS[PT]["weight_O1"]) * TO_SI / R3
assert round(PT_CALC, 3) == 0.941

ALT = ("A graph of the heat capacity of an atom, in units of 3 R, for the 13 elements of the table of Petit and "
       "Dulong, from bismuth on the left to sulfur on the right, in the order of the table. A horizontal line marks "
       "1, which is 3 R. All 13 points lie between 0.987 for tellurium and 1.028 for bismuth, each with an error bar "
       "of 1 percent. A hollow dot for platinum at 0.941 is the product of the two printed columns, which differs from "
       "the printed product.")


@figure("t1-04-dulong-petit", size=(WIDE, 2.3), alt=ALT)
def dulong_petit(c):
    f = ph.Frame(c, (-0.7, 12.7), (0.92, 1.06), box=(0, 0, 3.6, 1.9))
    f.axes("", r"C_\mathrm{m}/3R", "", "", xticks=list(range(13)), yticks=[0.92, 0.96, 1.0, 1.04],
           xticklabels=[rf"\mathrm{{{s}}}" for s in SYM], over=0.12)
    f.curve(lambda x: 1.0, -0.7, 12.7, color="ink", width=style.CTRL, dash="dashed")
    c.label(f(12.7, 1.0), "3R", pos="right", gap=3)
    f.errorbars(list(range(13)), Y, yerr=[0.01 * y for y in Y], color="accent")
    f.point(PT, PT_CALC, color="accent", hollow=True, r=1.8)
    c.text(f(PT, PT_CALC), "as multiplied", pos="right", gap=4)
