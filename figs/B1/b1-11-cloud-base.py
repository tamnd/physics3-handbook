"""B1, Chapter 11, fig:wth-cloud-base, Section 3 (rising air). The rule eq:wth-cloud-base against a year of reports: the
base of the lowest cloud against T - Td for the 1007 METAR reports of Noi Bai in 2024 at 13-15 h local with a few or
scattered clouds and no rain (_b1_11.cloud_points), as small dots spread a little sideways so that they can be seen
(those with T - Td up to 13.5 K); the mean and the standard deviation for each whole kelvin of T - Td with at least 10
reports; and the line 125 m/K. The best line through 0 has the slope 125 m/K and r = 0.81. A METAR names no cloud
below 1500 m when there is none (NSC), so the band above 1500 m holds no reports."""

import math
import statistics as st

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import BASE_PER_K, cloud_points

PTS = cloud_points()
assert len(PTS) == 1007 and max(b for _, b in PTS) < 1500
SLOPE = sum(x * y for x, y in PTS) / sum(x * x for x, _ in PTS)
assert round(SLOPE) == 125
MX, MY = st.mean(x for x, _ in PTS), st.mean(y for _, y in PTS)
RR = (sum((x - MX) * (y - MY) for x, y in PTS)
      / math.sqrt(sum((x - MX) ** 2 for x, _ in PTS) * sum((y - MY) ** 2 for _, y in PTS)))
assert round(RR, 2) == 0.81
BINS = []
for s in sorted({x for x, _ in PTS}):
    b = [y for x, y in PTS if x == s]
    if len(b) >= 10:
        BINS.append((s, st.mean(b), st.pstdev(b)))
assert [round(m) for s, m, _ in BINS if s in (5, 8)] == [701, 1042]


def jitter(k):
    return ((k * 0.6180339887) % 1 - 0.5) * 0.5


ALT = ("A graph of the cloud base in metres, from 0 to 1800, against the temperature minus the dew point in "
       "kelvins, from 0 to 14. Many small grey dots form columns at each whole kelvin, rising from lower left to "
       "upper right. Black dots with bars mark the mean of each column: about 350 metres at 1 kelvin, 700 at 5, "
       "1040 at 8 and 1310 at 11. A straight line from the origin labelled 125 metres per kelvin runs through them. "
       "A shaded band above 1500 metres is labelled not reported.")


@figure("b1-11-cloud-base", size=(4.8, 3.1), aspect="auto", alt=ALT)
def cloud_base_fig(c):
    ph.plot_frame(c, 0, 14, 0, 1800, x=r"T - T_\mathrm{d}", xunit="K", y=r"z_\mathrm{b}", yunit="m",
                  xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 500, 1000, 1500], grid=False)
    c.region([(0, 1500), (14, 1500), (14, 1800), (0, 1800)], color="muted", k=0.8)
    c.text((3.5, 1650), "not reported", pos="center")
    for k, (x, y) in enumerate(PTS):
        if x <= 13.5:
            c.point((x + jitter(k), y), r=0.7, color="light")
    c.segment((0, 0), (13.6, BASE_PER_K * 13.6), color="accent", width=1.1)
    c.text((12.4, BASE_PER_K * 12.4), "125 m/K", pos="above left", halo=True)
    ph.errorbars(c, [s for s, _, _ in BINS], [m for _, m, _ in BINS], yerr=[d for _, _, d in BINS], r=1.6)
