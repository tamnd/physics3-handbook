"""Q2, Chapter 2, fig:sst-opening. The absorption peaks of layers of gallium arsenide 400, 21 and 14 nm thick at 2 K,
from data/Q2/dingle1974/extract/peaks.csv (read from a redrawn copy of the curves, to about 2 meV).
"""

import csv
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/Q2/dingle1974/extract/peaks.csv")) as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
PEAKS = {t: [float(r["energy_eV"]) for r in ROWS if r["thickness_nm"] == t] for t in ("400", "21", "14")}
assert [len(v) for v in PEAKS.values()] == [1, 4, 3]
ALT = ("Three rows over an axis of the photon energy from 1.50 to 1.70 electronvolts. The row of the layer of 400 "
       "nanometres has one line at 1.513, and everything to the right of it is grey. The row of 21 nanometres has "
       "four lines, at 1.517, 1.546, 1.592 and 1.651. The row of 14 nanometres has three lines, at 1.529, 1.588 and "
       "1.679, farther apart.")


@figure("q2-02-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    g = ph.Frame(c, (1.50, 1.70), (0, 3), box=(0, 0, 9.6, 3.6))
    e = PEAKS["400"][0]
    c.region([g(e, 2.15), g(1.70, 2.15), g(1.70, 2.8), g(e, 2.8)], color="muted", k=0.75)
    g.axes("E", "", "eV", "", xticks=[1.50, 1.55, 1.60, 1.65, 1.70], yticks=[], over=(0.04, 0.02))
    for k, t in enumerate(PEAKS):
        y = 2.15 - k
        c.segment(g(1.50, y), g(1.70, y), color="muted", width=style.GRID)
        for x in PEAKS[t]:
            c.segment(g(x, y), g(x, y + 0.65), color="accent", width=2.2)
        c.label(g(1.50, y + 0.3), t + r"\,\mathrm{nm}", pos="left", gap=8)
