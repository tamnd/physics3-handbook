"""A1, Chapter 9, fig:die-sn1987a. The neutrinos of supernova SN 1987A: the energy of each event against its time, for
Kamiokande II (hirata1987, hirata1988) and IMB (bionta1987, bratton1988), from data/A1/sn1987a-neutrinos (the tables
as printed by fiorillo2023 and checked against loredo2002).

Each detector has its own zero of time, its first event: the clock of Kamiokande II was uncertain by about a minute,
so the two lists cannot be lined up better from the clocks (the first IMB event was at 7:35:41.374 UT, the first
Kamiokande II event at 7:35:35 UT within a minute). The energy is that of the positron or electron seen in the water,
with its error bar. Kamiokande II event 6, below the threshold of the analysis and counted as background, and the
late events 13 to 16, also background, are left out: 11 events of Kamiokande II and 8 of IMB are drawn. The IMB
circles are drawn larger and first, so that Kamiokande II event 7 (1.541 s, 35.4 MeV) stays visible on IMB event 5 (1.562 s, 36 MeV).
"""

import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import DATA, rows

EV = rows(os.path.join(DATA, "sn1987a-neutrinos", "extract", "sn1987a-neutrinos.csv"))
KII = [e for e in EV if e["detector"] == "Kamiokande II" and e["background"] == 0]
IMB = [e for e in EV if e["detector"] == "IMB" and e["background"] == 0]
assert len(KII) == 11 and len(IMB) == 8
assert max(e["t_s"] for e in KII) < 12.5 and max(e["t_s"] for e in IMB) < 5.6

ALT = ("A plot of the energy of each neutrino event of supernova 1987A, from 0 to 50 MeV, against the time after the "
       "first event of each detector, from 0 to 13 seconds. Eleven filled blue points with error bars are the "
       "Kamiokande II events: eight within the first 2 seconds, from 7.5 to 35 MeV, then three late ones at 9.2, "
       "10.4 and 12.4 seconds with 9 to 13 MeV. Eight hollow orange points are the IMB events, all within 5.6 "
       "seconds and higher in energy, from 19 to 39 MeV. Most events come in the first 2 seconds.")


@figure("a1-09-sn1987a", size=(FULL, 2.6), aspect="auto", alt=ALT)
def sn1987a(c):
    f = ph.Frame(c, (-0.5, 13), (0, 50), box=(0, 0, 8.6, 3.6))
    f.axes("t", "E", r"\mathrm{s}", r"\mathrm{MeV}", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 10, 20, 30, 40, 50],
           grid=False)
    f.errorbars([e["t_s"] for e in IMB], [e["energy_mev"] for e in IMB], yerr=[e["energy_err"] for e in IMB],
                color="series2", r=2.4, cap=2.0, hollow=True)
    f.errorbars([e["t_s"] for e in KII], [e["energy_mev"] for e in KII], yerr=[e["energy_err"] for e in KII],
                color="series1", r=1.8, cap=2.0)
    c.point(f(7.6, 44), color="series1", r=1.8)
    c.text(f(7.6, 44), "Kamiokande II, 11 events", pos="right", gap=4)
    c.point(f(7.6, 37), color="series2", r=2.4, hollow=True)
    c.text(f(7.6, 37), "IMB, 8 events", pos="right", gap=4)
    c.text(f(13, 2), "time from the first event of each detector", pos="above left", gap=2, color="muted")
