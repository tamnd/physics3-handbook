"""B1, Chapter 11, fig:wth-week, Section 1 (air pressure). A cold surge at Noi Bai, 18-26 January 2024, from the
METAR reports (_b1_11): (a) the pressure QNH; (b) the temperature T and the dew point Td, against the day of January
in local time. Before the front the wind is from the south-east, the air is warm and damp, and the pressure swings
with the daily tide; late on 20 January the wind turns to the north-east and T and Td fall; the pressure climbs from
1011 hPa (19 January, 15:00) to 1032 hPa (24 January, 9:30) as the cold, dry air piles up."""

import statistics as st

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span

WEEK = local_span("2024-01-18T00:00", "2024-01-26T00:00")
D = [18 + h / 24 for h in hours(WEEK, "2024-01-18T00:00")]
P = [(d, r["p"]) for d, r in zip(D, WEEK) if r["p"] is not None]
LO, HI = min(P, key=lambda q: q[1]), max(P, key=lambda q: q[1])
assert LO[1] == 1011 and abs(LO[0] - (19 + 15 / 24)) < 1e-9
assert HI[1] == 1032 and abs(HI[0] - (24 + 9.5 / 24)) < 1e-9
FRONT = 20 + 22.5 / 24
BEFORE = st.median(r["dir"] for d, r in zip(D, WEEK) if d < 20.8 and r["dir"] is not None)
AFTER = st.median(r["dir"] for d, r in zip(D, WEEK) if 21 <= d and r["dir"] is not None)
assert 100 <= BEFORE <= 150 and 20 <= AFTER <= 60

ALT = ("Two graphs against the day of January 2024, from 18 to 26. Top: the pressure in hectopascals, from 1008 "
       "to 1034. It wobbles up and down each day between about 1011 and 1018 until the 20th, then climbs to about"
       " 1028 on the 22nd and 1032 on the 24th. Bottom: the temperature and the dew point in degrees Celsius. "
       "Before the 21st the temperature swings between 20 and 27 and the dew point stays near 19 to 20. A dashed "
       "vertical line through both graphs marks late on the 20th and is labelled front in the top graph. After it"
       " both fall, the temperature to about 9 to 12 and the dew point to about 3 to 5. Labels read wind from the"
       " south-east on the left and wind from the north-east on the right.")

TICKS = list(range(18, 27))
LABELS = [str(d) for d in TICKS]


@figure("b1-11-week", size=(5.2, 3.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def week(a, b):
    ph.plot_frame(a, 18, 26, 1008, 1034, x="", y="p", yunit="hPa", xticks=TICKS, xticklabels=LABELS,
                  yticks=[1010, 1020, 1030], grid=False)
    a.segment((FRONT, 1008), (FRONT, 1034), color="light", width=0.6, dash="dashed")
    a.curve(P, color="ink", width=0.9)
    a.text((FRONT, 1031), "front", pos="left", halo=True)
    a.caption = "the pressure"
    ph.plot_frame(b, 18, 26, 0, 30, x="", y="T", yunit="°C", xticks=TICKS, xticklabels=LABELS,
                  yticks=[0, 10, 20, 30], grid=False)
    b.segment((FRONT, 0), (FRONT, 30), color="light", width=0.6, dash="dashed")
    b.curve([(d, r["T"]) for d, r in zip(D, WEEK) if r["T"] is not None], color="accent", width=0.9)
    b.curve([(d, r["Td"]) for d, r in zip(D, WEEK) if r["Td"] is not None], color="ink", width=0.9)
    b.label((19.6, 27.0), "T", pos="above")
    b.label((19.0, 18.5), r"T_\mathrm{d}", pos="below")
    b.text((19.4, 6.0), "wind from the south-east", pos="center", halo=True)
    b.text((23.5, 18.0), "wind from the north-east", pos="center", halo=True)
    b.caption = "the air, 18 to 26 January 2024"
