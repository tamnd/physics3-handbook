"""Q2, Chapter 2, fig:sst-dingle-model. The lines of the layers of 14 and 21 nm, counted from the first line of each
layer: measured (dots, data/Q2/dingle1974) and computed with eq:sst-photon (bars). The numbers are those of
tbl:sst-dingle (asserted).
"""

import csv
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import photons  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/Q2/dingle1974/extract/peaks.csv")) as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
SEEN = {t: [1000 * float(r["energy_eV"]) for r in ROWS if r["thickness_nm"] == str(t)] for t in (14, 21)}
MEAS = {t: [e - v[0] for e in v] for t, v in SEEN.items()}
CALC = {t: [e - photons(t)[0] for e in photons(t)] for t in (14, 21)}
assert [f"{e:.0f}" for t in (14, 21) for e in CALC[t] + MEAS[t]] == [
    "0", "62", "152", "0", "59", "150", "0", "32", "85", "152", "0", "29", "75", "134"]
ALT = ("Two rows over an axis from 0 to 160 millielectronvolts. In the row of 14 nanometres three dots at 0, 59 "
       "and 150 lie close to three bars at 0, 62 and 152. In the row of 21 nanometres four dots lie at 0, 29, 75 "
       "and 134, and the bars at 0, 32, 85 and 152. The gap between dot and bar grows from line to line.")


@figure("q2-02-dingle-model", size=(FULL, 1.8), alt=ALT)
def dingle_model(c):
    g = ph.Frame(c, (0, 160), (0, 2), box=(0, 0, 9.0, 2.5))
    g.axes("E - E(1)", "", "meV", "", xticks=[0, 20, 40, 60, 80, 100, 120, 140, 160], yticks=[], over=(0.2, 0.05))
    for t, y in ((14, 1.5), (21, 0.55)):
        c.segment(g(0, y), g(160, y), color="muted", width=style.GRID)
        for e in CALC[t]:
            c.segment(g(e, y - 0.28), g(e, y + 0.28), color="ink", width=style.CURVE)
        for e in MEAS[t]:
            c.point(g(e, y), color="accent", r=2.6)
        c.label(g(0, y), rf"{t}\,\mathrm{{nm}}", pos="left", gap=8)
