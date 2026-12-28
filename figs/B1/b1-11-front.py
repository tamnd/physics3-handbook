"""B1, Chapter 11, fig:wth-front, Section 5 (fronts and storms). The cold front of 19 March 2024 at Noi Bai, from 16 to
20 March, local time (_b1_11.REPORTS, every 30 min): (a) the temperature and the dew point; (b) the pressure QNH,
with an arrow every 6 h along the top that points where the wind blows to (none when the wind is calm or its
direction varies). The dashed line marks the front at 6:00 on 19 March, when the wind swung to the north-east (50°)
and rose from 1.5 to 8.2 m/s. The arrows are drawn in the units of the plot, scaled by the size of the panel, so
that their angles are close to true on the page."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span

START = "2024-03-16T00:00"
RUN = local_span(START, "2024-03-21T00:00")
D = [16 + h / 24 for h in hours(RUN, START)]
AT = {r["local"].strftime("%d %H:%M"): r for r in RUN}
assert (AT["19 05:30"]["T"], AT["19 05:30"]["Td"], AT["19 05:30"]["p"], AT["19 05:30"]["wind"]) == (23, 22, 1016, 1.5)
assert (AT["19 06:00"]["T"], AT["19 06:00"]["dir"], AT["19 06:00"]["wind"]) == (20, 50, 8.2)
assert AT["19 10:00"]["T"] == 18 and AT["19 10:00"]["p"] == 1022 and AT["20 10:00"]["p"] == 1025
FRONT = 19.25

ALT = ("Two graphs against the day of March 2024, from the 16th to the 21st, with a dashed upright line at 6 hours"
       " on the 19th. Top: the temperature and the dew point in degrees Celsius, from 8 to 28. Before the line both"
       " stay between 22 and 25, close together; after it the temperature drops to 17 to 20 and the dew point to "
       "about 17, then 11 to 15 on the 20th. Bottom: the pressure in hectopascals, from 1008 to 1031, swings by a"
       " few hectopascals each day around 1013 before the line and climbs to about 1025 after it. A row of small"
       " arrows runs along the top of it. Before the line the arrows point to the north-west. After it the first"
       " two point to the south-west, and the later ones to the west, the south-east and the west.")

TICKS = [16, 17, 18, 19, 20, 21]
KX, KY = 0.92, 1.0 / 23         # inches per day and per hPa in panel (b), roughly
ROW = 1029.0                    # the height of the row of arrows, hPa


def front_line(c, y0, y1):
    c.segment((FRONT, y0), (FRONT, y1), color="ink", width=0.6, dash="dashed")


@figure("b1-11-front", size=(5.2, 3.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def front(a, b):
    ph.plot_frame(a, 16, 21, 8, 28, x="", y="T", yunit="°C", xticks=TICKS, yticks=[10, 15, 20, 25], grid=False)
    front_line(a, 8, 28)
    a.curve([(d, r["T"]) for d, r in zip(D, RUN) if r["T"] is not None], color="accent", width=0.9)
    a.curve([(d, r["Td"]) for d, r in zip(D, RUN) if r["Td"] is not None], color="ink", width=0.9, dash="dashed")
    a.label((20.15, 20.5), "T", pos="above")
    a.label((20.3, 13.5), r"T_\mathrm{d}", pos="below left")
    a.caption = "temperature and dew point"
    ph.plot_frame(b, 16, 21, 1008, 1031, x="", y="p", yunit="hPa", xticks=TICKS, yticks=[1010, 1015, 1020, 1025],
                  grid=False)
    front_line(b, 1008, 1027)
    b.curve([(d, r["p"]) for d, r in zip(D, RUN) if r["p"] is not None], color="ink", width=0.9)
    for d, r in zip(D, RUN):
        if d < 16.1 or r["local"].hour % 6 or r["local"].minute or r["dir"] is None or r["wind"] < 1.5:
            continue
        to = math.radians(r["dir"] + 180)
        dx, dy = 0.07 * math.sin(to) / KX, 0.07 * math.cos(to) / KY
        b.arrow((d - dx, ROW - dy), (d + dx, ROW + dy), color="accent", width=0.8)
    b.caption = "pressure, with arrows to where the wind blows"
