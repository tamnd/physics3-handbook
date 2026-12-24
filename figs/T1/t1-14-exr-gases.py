"""T1, Chapter 14, fig:stt-exr-gases, for exr:stt-name-the-gas. The speeds of four noble gases at 300 K.

A is xenon, B argon, C neon and D helium, with their most likely speeds 195, 353, 497 and 1116 m/s, asserted here. The
picture does not name them.
"""

from _t1_14 import mb, vp

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

GASES = [("A", 131.29, "series5", "solid"), ("B", 39.948, "series1", "dash dot"), ("C", 20.180, "series2", "solid"),
         ("D", 4.0026, "series3", "dashed")]
assert [round(vp(300, m)) for _, m, _, _ in GASES] == [195, 353, 497, 1116]

ALT = ("Four hills against the speed from 0 to 2500 metres per second, marked A to D. A is the tallest, 4.3 high, "
       "with its top near 195. B is 2.3 high with its top near 350. C is 1.7 high with its top near 500. D is wide "
       "and 0.7 high with its top near 1120.")


@figure("t1-14-exr-gases", size=(WIDE, 2.8), alt=ALT)
def gases(c):
    g = ph.Frame(c, (0, 2500), (0, 4.5), box=(0, 0, 3.6, 2.2))
    g.axes("v", "f", "m/s", r"10^{-3}\,\mathrm{s/m}", xticks=[250 * k for k in range(11)],
           xticklabels=["0", "", "500", "", "1000", "", "1500", "", "2000", "", "2500"], yticks=[0, 1, 2, 3, 4],
           over=0.13)
    for name, m, col, dash in GASES:
        p = vp(300, m)
        g.curve(lambda v, p=p: 1000 * mb(v / p) / p, 0, 2500, color=col, dash=dash, n=300)
        q = {"A": 1.25, "B": 1.25, "C": 1.3, "D": 1.2}[name] * p
        c.label(g(q, 1000 * mb(q / p) / p), name, pos="above right", gap=2, color=col)
