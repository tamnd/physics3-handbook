"""F6, Chapter 3, fig:nlf-nist-digits. The digits that the fits share with the certified values of NIST.

For each problem and each start, the least number of digits over the parameters, -log10 |b - c|/|c|, for LM (filled
dots) and Gauss-Newton (hollow dots), from sims/F6/mlfit/out/nist.csv, the output of the simulation mlfit. A row
with a cross is a Gauss-Newton run that did not converge; the run on MGH09 from the second start converged to the
false minimum, with 0 digits. NIST prints 11 digits. LM reaches 7.3 to 9.6 from every start.
"""
import csv
import os

from _f6_03 import HERE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(HERE, "..", "..", "sims", "F6", "mlfit", "out", "nist.csv")
with open(OUT, encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
RUNS = {(r["problem"], r["method"], r["start"]): r for r in ROWS}
ORDER = [("Misra1a", "1"), ("Misra1a", "2"), ("Thurber", "1"), ("Thurber", "2"), ("MGH09", "1"), ("MGH09", "2")]
assert len(RUNS) == 12 and RUNS[("MGH09", "GN", "2")]["converged"] == "true"

ALT = ("A chart with six rows, from the top: Misra1a from starts 1 and 2, Thurber from starts 1 and 2, MGH09 from "
       "starts 1 and 2. Across, the number of digits from 0 to 11. In every row a filled dot for LM sits between "
       "7 and 10 digits. Hollow dots for Gauss-Newton sit at 10.5 and 11 for Misra1a and at 8.5 for Thurber from "
       "start 2. Crosses at 0 mark Thurber from start 1 and MGH09 from start 1, where Gauss-Newton failed, and a "
       "hollow dot at 0 marks MGH09 from start 2, labelled false minimum.")


@figure("f6-03-nist-digits", size=(FULL, 2.0), alt=ALT)
def digits(c):
    f = ph.Frame(c, (0, 11), (0.4, 6.6), box=(1.3, 0, 4.4, 1.7))
    f.axes("\\text{digits}", "", "", "", xticks=list(range(12)), yticks=[], grid=False, over=0.1)
    for i, (name, start) in enumerate(ORDER):
        y = 6 - i
        c.segment(f(0, y), f(11, y), color="light", width=style.GRID)
        c.text(f(0, y) - (0.15, 0), f"{name}, start {start}", pos="left")
        lm, gn = RUNS[(name, "LM", start)], RUNS[(name, "GN", start)]
        if gn["converged"] == "true":
            f.point(float(gn["digits"]), y, r=1.8, color="ink", hollow=True)
        else:
            p = f(0, y)
            c.segment(p + (-0.05, -0.05), p + (0.05, 0.05), color="ink", width=style.VECTOR)
            c.segment(p + (-0.05, 0.05), p + (0.05, -0.05), color="ink", width=style.VECTOR)
        f.point(float(lm["digits"]), y, r=1.8, color="accent")
    c.text(f(0, 1) + (0.1, 0), "false minimum", pos="right")
