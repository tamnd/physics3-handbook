"""B2, Chapter 5, fig:bld-stars, Section 2. Two scales of seasonal cooling factors: the levels of TCVN 7830:2021,
Table 1, for a split machine below 4.5 kW (3.10, 3.40, 3.60, 4.80 and 5.20 for one to five stars, refs/tcvn2021ac),
and the classes of Regulation (EU) No 626/2011, Annex II, Table 1, by SEER (refs/eu2011ac), both from
data/B2/ac-labels through _b2_05.py. The marks are the CSPF of ex:bld-cspf, 3.82, and the coefficient at 35 °C,
3.67."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import EU, ISO, SPLIT, cspf  # noqa: E402

from phb.figlib import figure, style  # noqa: E402

X0, X1 = 2.0, 9.5
CSPF = round(cspf(ISO)[2], 2)
assert CSPF == 3.82 and sum(1 for v in SPLIT if v <= CSPF) == 3

ALT = ("Two horizontal bars over a scale of the seasonal factor from 2 to 9.5. The upper bar, TCVN 7830, is grey "
       "below 3.10, marked not sold, then has bands for one star from 3.10, two from 3.40, three from 3.60, four "
       "from 4.80 and five from 5.20. The lower bar, EU 626/2011, has bands for the classes G, F, E, D, C, B, A, "
       "A+, A++ and A+++, starting at 2.60, 3.10 and so on up to 6.10 for A++ and 8.50 for A+++. Two vertical "
       "marks cross both bars at 3.67 and 3.82, in the band of three stars and of class D.")


def band(c, x0, x1, y0, y1, k, label, at=None):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="series1", k=k, edge="ink", width=0.4)
    c.text(((x0 + x1) / 2 if at is None else at, (y0 + y1) / 2), label, pos="center")


@figure("b2-05-stars", size=(4.55, 1.9), aspect="auto", alt=ALT)
def stars(c):
    c.path([(X0, 0), (X1 + 0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for x in range(2, 10):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text((X1 + 0.3, 0), "CSPF, SEER", pos="above left", gap=3)
    # TCVN 7830:2021, split below 4.5 kW
    y0, y1 = 1.9, 2.6
    c.region([(X0, y0), (SPLIT[0], y0), (SPLIT[0], y1), (X0, y1)], color="muted", k=0.75, edge="ink", width=0.4)
    c.text(((X0 + SPLIT[0]) / 2, (y0 + y1) / 2), "not sold", pos="center")
    edges = SPLIT + [X1]
    for i in range(5):
        band(c, edges[i], edges[i + 1], y0, y1, 0.85 - 0.13 * i, str(i + 1) + (" stars" if i == 4 else ""))
    c.text((X1, y1), "TCVN 7830:2021, split below 4.5 kW", pos="above left")
    # Regulation (EU) No 626/2011, by SEER
    y0, y1 = 0.55, 1.25
    lows = [v for _, v in EU]
    names = [n for n, _ in EU]
    for i, name in enumerate(names):
        hi = X1 if i == 0 else lows[i - 1]
        lo = X0 if lows[i] is None else lows[i]
        # the letter D moves right, clear of the mark at 3.82
        band(c, lo, hi, y0, y1, 0.85 - 0.06 * (len(names) - 1 - i), name, at=3.97 if name == "D" else None)
    c.text((X1, y1), "EU 626/2011", pos="above left")
    for x, pos in ((3.67, "above left"), (3.82, "above right")):
        c.segment((x, 0.35), (x, 2.8), color="series5", width=style.VECTOR)
        c.label((x, 2.8), f"{x:.2f}", pos=pos, color="series5", gap=1.5)
