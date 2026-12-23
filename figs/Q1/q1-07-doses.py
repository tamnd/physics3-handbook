"""Q1, Chapter 7, fig:dcy-doses. Doses of daily life on a logarithmic axis of millisieverts: world averages of the
natural sources for a year (UNSCEAR 2008, Annex B, Table 12, and the potassium-40 of ex:dcy-body-potassium),
typical effective doses of medical scans (Mettler and others 2008), a measured flight from Paris to Washington
(Bottollier-Depois and others 2000), the yearly average limit for workers (ICRP 103), and apart, in another colour,
the absorbed dose to the whole body that kills about half of the people without treatment (ICRP 118), about 4 Gy,
drawn at 4000 on the same axis for gamma rays (w_R = 1)."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A horizontal bar chart on a logarithmic axis of effective dose in millisieverts from 0.01 to 10 000. From the "
       "top: chest X-ray 0.02; flight across the Atlantic 0.045; potassium-40 in the body for a year 0.17; radon and "
       "thoron for a year 1.26; head CT 2; all natural sources for a year 2.4; chest CT 7; limit for workers for a "
       "year 20. A separate bar at the bottom, in another colour, marks about 4 Gy to the whole body, which kills half "
       "of the people without treatment.")

DOSES = [("chest X-ray", 0.02), ("flight across the Atlantic", 0.045), ("potassium-40 in the body, a year", 0.17),
         ("radon and thoron, a year", 1.26), ("head CT", 2.0), ("all natural sources, a year", 2.4),
         ("chest CT", 7.0), ("limit for workers, a year", 20.0)]
LETHAL = ("about 4 Gy to the whole body", 4000.0)
assert abs(0.29 + 0.39 + 0.48 + 1.26 - 2.4) < 0.03     # UNSCEAR 2008, Table 12: the parts and the total
assert [d for _, d in DOSES] == sorted(d for _, d in DOSES)


def num(d):
    """The printed value, with a thin space in thousands."""
    return f"{d:g}" if d < 1000 else f"{d:,.0f}".replace(",", " ")


@figure("q1-07-doses", size=(FULL, 2.7), alt=ALT)
def doses(c):
    n = len(DOSES)
    g = ph.Frame(c, (-2, 4), (-1.4, n - 0.4), box=(3.4, 0, 8.6, 3.0))
    g.axes("", "", xticks=[-2, -1, 0, 1, 2, 3, 4], yticks=[],
           xticklabels=["0.01", "0.1", "1", "10", "100", r"1\,000", r"10\,000"])
    c.text(g(4, -1.4) + (0.2, -0.42), "effective dose (mSv)", pos="left")
    for i, (name, d) in enumerate(DOSES + [LETHAL]):
        y = n - 1 - i if i < n else -1
        col = "series1" if i < n else "series2"
        x = math.log10(d)
        c.region([g(-2, y - 0.32), g(x, y - 0.32), g(x, y + 0.32), g(-2, y + 0.32)], color=col, k=0.35, edge=col,
                 width=style.CTRL)
        c.text(g(-2, y) + (-0.1, 0), name, pos="left", color="ink" if i < n else col)
        if i < n:
            c.text(g(x, y) + (0.08, 0), num(d), pos="right")
        else:
            c.text(g(x, y) + (-0.08, 0), num(d), pos="left")
    c.segment(g(-2, -0.45), g(4, -0.45), color="muted", width=style.GRID, dash="dashed")
