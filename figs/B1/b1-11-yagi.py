"""B1, Chapter 11, fig:wth-yagi, Section 1 (air pressure). Typhoon Yagi at Noi Bai, 6-9 September 2024 (local time),
from the METAR reports (_b1_11): (a) the pressure QNH, and the pressure with the daily tide of September taken away
(p minus tide(9) of the local hour); (b) the mean wind and the gusts. The pressure falls to 985 hPa at
18:00-18:30 on 7 September; the mean wind peaks at 15.4 m/s at 18:30 (and again at 21:30), and the strongest gusts,
24.7 m/s, come at 17:30 and 19:00."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span, tide

RUN = local_span("2024-09-06T00:00", "2024-09-09T00:00")
D = [6 + h / 24 for h in hours(RUN, "2024-09-06T00:00")]
SEP = tide(9)
P = [(d, r["p"]) for d, r in zip(D, RUN) if r["p"] is not None]
Q = [(d, r["p"] - SEP[r["local"].hour]) for d, r in zip(D, RUN) if r["p"] is not None]
LOW = [r for r in RUN if r["p"] == min(q for _, q in P)]
assert [r["local"].strftime("%d %H:%M") for r in LOW] == ["07 18:00", "07 18:30"] and LOW[0]["p"] == 985
WMAX = max(r["wind"] for r in RUN if r["wind"] is not None)
GMAX = max(r["gust"] for r in RUN if r["gust"] is not None)
assert round(WMAX, 1) == 15.4 and round(GMAX, 1) == 24.7
assert [r["local"].strftime("%d %H:%M") for r in RUN if r["wind"] == WMAX] == ["07 18:30", "07 21:30"]
assert [r["local"].strftime("%d %H:%M") for r in RUN if r["gust"] == GMAX] == ["07 17:30", "07 19:00"]
NINE = [r for r in RUN if r["local"].strftime("%d %H:%M") == "07 09:00"][0]
assert NINE["p"] == 997 and round(SEP[9], 1) == 1.9 and round(SEP[18], 1) == -1.9

ALT = ("Two graphs against the day of September 2024, from the 6th to the 9th. Top: the pressure in hectopascals,"
       " from 980 to 1006. A solid curve wobbles between about 997 and 1002 on the 6th, then falls steeply on the"
       " afternoon of the 7th to a low of 985 near 18 hours, marked with a dot labelled 985 hPa, and climbs back "
       "to about 1003 by the night of the 8th. A second, smoother curve, labelled tide taken away, follows it "
       "with the daily wobble removed. Bottom: the wind in metres per second, from 0 to 26. A line labelled "
       "mean wind stays below about 5, apart from a burst to about 9 on the afternoon of the 6th and a peak of "
       "about 15 on the evening of the 7th; dots labelled gusts reach about 25 at the same time.")

TICKS = [6, 6.5, 7, 7.5, 8, 8.5, 9]
LABELS = ["6", "", "7", "", "8", "", "9"]


@figure("b1-11-yagi", size=(5.2, 3.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def yagi(a, b):
    ph.plot_frame(a, 6, 9, 980, 1006, x="", y="p", yunit="hPa", xticks=TICKS, xticklabels=LABELS,
                  yticks=[985, 990, 995, 1000, 1005], grid=False)
    a.curve(P, color="ink", width=0.9)
    a.curve(Q, color="accent", width=0.9, dash="dashed")
    a.text((7.8, 983.3), "985 hPa", pos="right", halo=True)
    a.point((7.75, 985.0), r=1.5)
    a.text((8.52, 997.0), "tide taken away", pos="below", halo=True)
    a.caption = "the pressure"
    ph.plot_frame(b, 6, 9, 0, 26, x="", y="v", yunit="m/s", xticks=TICKS, xticklabels=LABELS,
                  yticks=[0, 5, 10, 15, 20, 25], grid=False)
    b.curve([(d, r["wind"]) for d, r in zip(D, RUN) if r["wind"] is not None], color="ink", width=0.9)
    for d, r in zip(D, RUN):
        if r["gust"] is not None:
            b.point((d, r["gust"]), r=1.3, color="accent")
    b.text((7.97, 22.5), "gusts", pos="right", halo=True)
    b.text((6.05, 12.5), "mean wind", pos="right", halo=True)
    b.caption = "the wind, 6 to 9 September 2024"
