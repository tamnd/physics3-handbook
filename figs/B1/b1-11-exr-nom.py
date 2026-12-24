"""B1, Chapter 11, fig:wth-exr-nom, Exercises (the damp days of nồm). The temperature T and the dew point Td at
Noi Bai from 23 January to 3 February 2024 (local time), from the METAR reports (_b1_11). After a cold week (T
8-14 °C, Td 3-9 °C), warm damp air comes in from the sea: the daily mean dew point climbs from 10 °C on 29 January
to 20 °C on 2 February, and fog (FG) is reported on 31 January, 1 and 2 February. Walls and floors that are still
near the cold of the past week sit below the new dew point."""

import statistics as st

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span

RUN = local_span("2024-01-23T00:00", "2024-02-03T00:00")
D = [23 + h / 24 for h in hours(RUN, "2024-01-23T00:00")]


def mean_td(day):
    return st.mean(r["Td"] for d, r in zip(D, RUN) if day <= d < day + 1 and r["Td"] is not None)


assert round(mean_td(29)) == 10 and round(mean_td(33)) == 20
FOG = sorted({int(d) for d, r in zip(D, RUN) if "FG" in r["wx"].split() or "BCFG" in r["wx"].split()})
assert {31, 32, 33} <= set(FOG)
COLD = [r for d, r in zip(D, RUN) if 24 <= d < 28 and r["T"] is not None]
assert max(r["T"] for r in COLD) == 14 and max(r["Td"] for r in COLD) == 9

ALT = ("A graph of temperature in degrees Celsius, from 0 to 25, against the date from 23 January to 3 February "
       "2024. Until the 28th the temperature swings between about 8 and 14 and the dew point stays near 3 to 9. "
       "From the 29th both climb: the dew point rises day by day to about 20 and joins the temperature line. A "
       "short bar labelled fog, below the curves, spans the 31st to the 2nd.")

TICKS = [23, 25, 27, 29, 31, 33, 34]
LABELS = ["23", "25", "27", "29", "31", "2", ""]


@figure("b1-11-exr-nom", size=(5.0, 2.6), aspect="auto", alt=ALT)
def nom(c):
    ph.plot_frame(c, 23, 34, 0, 26, x="", y="T", yunit="°C", xticks=TICKS, xticklabels=LABELS,
                  yticks=[0, 5, 10, 15, 20, 25], grid=False)
    c.curve([(d, r["T"]) for d, r in zip(D, RUN) if r["T"] is not None], color="accent", width=0.9)
    c.curve([(d, r["Td"]) for d, r in zip(D, RUN) if r["Td"] is not None], color="ink", width=0.9)
    c.label((24.3, 13.5), "T", pos="above")
    c.label((24.3, 3.0), r"T_\mathrm{d}", pos="below")
    c.segment((31.0, 9.0), (34.0, 9.0), color="muted", width=0.8)
    c.text((32.5, 9.0), "fog", pos="below")
