"""F7, Chapter 2, fig:nas-residuals, Section 2 (The vicarious hypothesis). Kepler's test of his vicarious hypothesis on
the twelve oppositions of Mars, chapter 18 (Frisch, Opera omnia III, 1860, pp. 253 to 255): computed minus observed
longitude, in minutes of arc, against the date of each opposition (Julian calendar, as a decimal year). The shaded
band is the uncertainty of about 2 minutes that Kepler gives for Tycho's observations (p. 254)."""

import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import OPP, RES  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402


def year(s):
    d = datetime.date.fromisoformat(s)
    return d.year + (d.timetuple().tm_yday - 0.5) / 365.25


T = [year(r["date_julian"]) for r in OPP]
TOP = max(range(12), key=lambda k: RES[k])
assert OPP[TOP]["date_julian"].startswith("1589") and round(RES[TOP] * 60) == 132
assert -2 < min(RES) and max(RES) < 2.25

ALT = ("A graph of computed minus observed longitude in minutes of arc, from minus 3 to plus 3, against the year from "
       "1578 to 1606. Twelve hollow marks lie between minus 2 and plus 2.2 minutes; the highest, at 1589, is labelled "
       "2 minutes 12 seconds. A shaded band runs from minus 2 to plus 2 minutes and is labelled Tycho's sextants, "
       "about 2 minutes.")


@figure("f7-02-residuals", size=(4.25, 2.4), aspect="auto", alt=ALT)
def residuals(c):
    ph.plot_frame(c, 1578, 1606, -3, 3, x=r"\text{year}", y=r"\text{computed} - \text{observed}", yunit="arcmin",
                  xticks=[1580, 1585, 1590, 1595, 1600, 1605],
                  xticklabels=["1580", "1585", "1590", "1595", "1600", "1605"],
                  yticks=[-3, -2, -1, 0, 1, 2, 3], yticklabels=["-3", "-2", "-1", "0", "1", "2", "3"], grid=False)
    c.region([(1578, -2), (1606, -2), (1606, 2), (1578, 2)], color="muted", k=0.8)
    c.segment((1578, 0), (1606, 0), color="muted", width=0.4)
    c.text((1597, -2), "Tycho's sextants, about 2′", pos="below", gap=2)
    for t, r in zip(T, RES):
        c.point((t, r), hollow=True, r=2.4)
    c.text((T[TOP], RES[TOP]), "2′12″", pos="right", gap=4)
