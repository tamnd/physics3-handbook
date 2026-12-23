"""T1, Chapter 6, fig:eng-stations. Real power stations against the two limits.

(a) The efficiency 3412.14/(heat rate) of the power stations of the United States from 2015 to 2025, from the extract
data/T1/eia-heat-rates/extract/tested.csv of the EIA tested heat rates [@eia2025]: natural gas in the combined
cycle, coal in steam stations, nuclear steam stations, and natural gas in gas turbines. (b) The three stations of
tbl:eng-ca [@curzon1975]: the Carnot limit 1 - T_c/T_h, the Curzon-Ahlborn efficiency 1 - sqrt(T_c/T_h), with the
temperatures of the table in kelvins, and the efficiency observed. The figure uses the series colours and no accent.
Asserted: the 2025 values 0.453, 0.340, 0.327 and 0.311 of the table, the 2015 value 0.446 of the combined cycle, and
the six limits of tbl:eng-ca.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1", "eia-heat-rates", "extract", "tested.csv")
ROWS = list(csv.DictReader(open(DATA, encoding="utf-8")))
YEARS = list(range(2015, 2026))
KINDS = [("Combined Cycle", "natural_gas", "combined cycle", "series1"),
         ("Steam Generator", "coal", "coal", "series2"),
         ("Steam Generator", "nuclear", "nuclear", "series3"),
         ("Gas Turbine", "natural_gas", "gas turbine", "series4")]


def series(mover, fuel):
    rate = {int(r["year"]): float(r[fuel]) for r in ROWS if r["prime_mover"] == mover}
    return [3412.14 / rate[y] for y in YEARS]


ETA = {k[2]: series(k[0], k[1]) for k in KINDS}
assert [round(ETA[k][-1], 3) for k in ("combined cycle", "coal", "nuclear", "gas turbine")] == [0.453, 0.340, 0.327,
                                                                                                  0.311]
assert round(ETA["combined cycle"][0], 3) == 0.446

STATIONS = [("West Thurrock", 25, 565, 0.36), ("CANDU", 25, 300, 0.30), ("Larderello", 80, 250, 0.16)]
LIMITS = [(1 - (tc + 273.15) / (th + 273.15), 1 - math.sqrt((tc + 273.15) / (th + 273.15)), obs)
          for _, tc, th, obs in STATIONS]
assert [(round(a, 3), round(b, 3)) for a, b, _ in LIMITS] == [(0.644, 0.404), (0.480, 0.279), (0.325, 0.178)]

ALT = ("Two graphs. (a) The efficiency of four kinds of power station in the United States, from 0.28 to 0.46, against "
       "the year from 2015 to 2025. The gas stations of the combined cycle lie highest, rising slowly from 0.446 to "
       "0.453. The coal stations stay at 0.34 and the nuclear stations at 0.33. The gas turbines rise from 0.30 to "
       "0.31. (b) Bars for three stations of the 1970s. West Thurrock, a coal station: Carnot limit 0.64, efficiency "
       "at the largest power 0.40, observed 0.36. CANDU, a nuclear station: 0.48, 0.28 and 0.30. Larderello, a "
       "geothermal station: 0.33, 0.18 and 0.16. In each the observed bar is close to the middle one and far below "
       "the Carnot limit.")


@figure("t1-06-stations", size=(FULL, 2.6), panels=2, alt=ALT)
def stations(a, b):
    f = ph.Frame(a, (2014.5, 2025.5), (0.28, 0.46), box=(0, 0, 2.2, 1.9))
    f.axes("", r"\eta", "", "", xticks=[2015, 2020, 2025], yticks=[0.3, 0.35, 0.4, 0.45], grid=True, over=0.12)
    for _, _, name, col in KINDS:
        pts = list(zip(YEARS, ETA[name]))
        f.curve(tuple(zip(*pts)), color=col, width=style.VECTOR)
        for y, e in pts:
            f.point(y, e, color=col, r=1.3)
    at = lambda name, x: f(x, 0.5 * (ETA[name][int(x - 2015)] + ETA[name][int(x - 2015) + 1]))
    a.text(at("combined cycle", 2021.5), "combined cycle", pos="below", gap=4)
    a.text(at("coal", 2017.5), "coal", pos="above", gap=3)
    a.text(at("nuclear", 2017.5), "nuclear", pos="below", gap=2)
    a.text(at("gas turbine", 2021.5), "gas turbine", pos="below", gap=3)
    a.caption = "the United States"
    g = ph.Frame(b, (0, 3), (0, 0.7), box=(0, 0, 2.2, 1.9))
    g.axes("", r"\eta", "", "", xticks=[], yticks=[0, 0.2, 0.4, 0.6], grid=True, over=0.12)
    fills = [tint("muted", 0.7), tint("series1", 0.45), "series2"]
    for i, ((name, *_), vals) in enumerate(zip(STATIONS, LIMITS)):
        for j, v in enumerate(vals):
            x0 = i + 0.14 + 0.24 * j
            b.polygon([g(x0, 0), g(x0 + 0.22, 0), g(x0 + 0.22, v), g(x0, v)], fill=fills[j], color="ink",
                      width=style.CTRL)
        b.text(g(i + 0.5, 0), name, pos="below", gap=4, size="footnotesize")
    for j, (key, math_) in enumerate(((r"\eta_\mathrm{C}", True), (r"\eta_\mathrm{CA}", True), ("observed", False))):
        y = 0.66 - 0.075 * j
        b.polygon([g(1.95, y - 0.02), g(2.1, y - 0.02), g(2.1, y + 0.02), g(1.95, y + 0.02)], fill=fills[j],
                  color="ink", width=style.CTRL)
        b.label(g(2.1, y), key, pos="right", gap=3, math=math_)
    b.caption = "three stations"
