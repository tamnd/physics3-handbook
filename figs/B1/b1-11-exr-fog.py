"""B1, Chapter 11, fig:wth-exr-fog, exercise exr:wth-fog-night. A night of fog at Noi Bai, from 18:00 on 1 February to
12:00 on 2 February 2024, local time, from the reports on the hour (_b1_11.REPORTS): (a) the temperature and the dew
point; (b) the reported height of the lowest cloud, or with fog the vertical visibility (VV, 30 m). The band marks
the reports with fog (FG), from 2:00 to 9:00. The wind was 2.1 m/s or less."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span

START = "2024-02-01T18:00"
RUN = [r for r in local_span(START, "2024-02-02T12:00") if r["local"].minute == 0]
X = hours(RUN, START)
assert len(RUN) == 19 and max(r["wind"] for r in RUN) == 2.1
FG = [x for x, r in zip(X, RUN) if "FG" in r["wx"]]
assert FG == [float(h) for h in range(8, 16)]
assert (RUN[0]["T"], RUN[0]["Td"], RUN[0]["base"]) == (21, 18, 427)
assert (RUN[-1]["T"], RUN[-1]["Td"], RUN[-1]["base"]) == (23, 20, 305)
assert all(r["base"] == 30 for r in RUN if r["cover"] == "VV")

ALT = ("Two graphs against the local time, from 18 hours on 1 February to 12 hours on 2 February. A grey band covers "
       "2 to 9 hours in both. Top: the temperature in degrees Celsius, from 16 to 24, starts at 21 and stays at "
       "20 through the night, and the dew point rises from 18 to meet it at 19 to 20; after 10 hours the "
       "temperature climbs to 23. Bottom: the height of the cloud in metres, from 0 to 450, falls from 427 at 18 "
       "hours through about 150 near midnight to 30 in the band, and climbs to 305 by 12 hours.")

TICKS = [0, 3, 6, 9, 12, 15, 18]
LABELS = ["18", "21", "0", "3", "6", "9", "12"]


def band(c, y0, y1):
    c.region([(FG[0] - 0.5, y0), (FG[-1] + 0.5, y0), (FG[-1] + 0.5, y1), (FG[0] - 0.5, y1)], color="muted", k=0.85)


@figure("b1-11-exr-fog", size=(5.0, 3.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def exr_fog(a, b):
    ph.plot_frame(a, 0, 18, 16, 24, x="t", xunit="h", y="T", yunit="°C", xticks=TICKS, xticklabels=LABELS,
                  yticks=[16, 18, 20, 22, 24], grid=False)
    band(a, 16, 24)
    a.curve([(x, r["T"]) for x, r in zip(X, RUN)], color="accent", width=1.0)
    a.curve([(x, r["Td"]) for x, r in zip(X, RUN)], color="ink", width=1.0, dash="dashed")
    a.label((1.0, 21.3), "T", pos="above")
    a.label((1.0, 18.0), r"T_\mathrm{d}", pos="below")
    a.caption = "temperature and dew point"
    ph.plot_frame(b, 0, 18, 0, 450, x="t", xunit="h", y="z", yunit="m", xticks=TICKS, xticklabels=LABELS,
                  yticks=[0, 100, 200, 300, 400], grid=False)
    band(b, 0, 450)
    b.curve([(x, r["base"]) for x, r in zip(X, RUN)], color="ink", width=1.0)
    for x, r in zip(X, RUN):
        b.point((x, r["base"]), r=1.3)
    b.text((11.5, 300), "fog", pos="center")
    b.caption = "height of the lowest cloud"
