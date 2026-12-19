"""M1, Chapter 9, fig:lod-seasonal. The mean year of the length of the day, 2000 to 2025, from the IERS series EOP 20
C04 (refs/iers-eop20c04.yaml, data/M1/iers-lod). Dots: each monthly mean less the 12-month running mean around it,
placed at its day of the year. Curve: the annual and semiannual waves of the fit in fetch.py (fit.json, mean_year).
The right axis gives the angular momentum that the atmosphere must gain, Delta L = L Delta T / T, with L = 5.86e33 kg
m^2/s (ex:earth-spin-l) and T = 86 400 s."""

import csv
import json
import os

from phb.figlib import FULL, figure, style

from _m1_06 import Frame

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "iers-lod", "extract")
with open(os.path.join(DATA, "lod_monthly.csv")) as f:
    MONTHS = [(int(r["year"]), float(r["mid_year"]), float(r["lod_ms"])) for r in csv.DictReader(f)]
FIT = json.load(open(os.path.join(DATA, "fit.json")))
DOTS = []
for i in range(6, len(MONTHS) - 6):
    y, t, v = MONTHS[i]
    if 2000 <= y <= 2025:
        DOTS.append(((t % 1) * 365.25, v - sum(m[2] for m in MONTHS[i - 6:i + 6]) / 12))
WAVE = FIT["mean_year"]
DAYS = [(k + 0.5) / len(WAVE) * 365.25 for k in range(len(WAVE))]
S = FIT["season"]
assert round(S["range_ms"], 2) == 1.17 and len(DOTS) == 26 * 12
L_SPIN, T_DAY = 5.86e33, 86400.0
MS_PER_1E25 = 1e25 * T_DAY / L_SPIN * 1e3   # ms of the day for 1e25 kg m^2/s
assert round(S["range_ms"] * 1e-3 / T_DAY * L_SPIN / 1e25, 1) == 7.9
MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

ALT = ("A graph of the change of the length of the day in milliseconds over one year, January to December. Grey dots, "
       "one for each month of the years 2000 to 2025, scatter around a smooth curve. The curve is near zero in "
       "January, rises to a peak of about +0.46 ms in early April, falls to a low of about -0.71 ms in late July, "
       "and has a second, smaller peak of about +0.30 ms in November. The range is 1.17 ms. A scale on the right "
       "gives the angular momentum that the atmosphere gains, from -6 to +4 times 10 to the 25 kg square metres per "
       "second.")


@figure("m1-09-lod-seasonal", size=(FULL, 2.5), alt=ALT)
def season(c):
    f = Frame(c, (0, 365.25), (-1.0, 0.8), (0, 0, 7.6, 3.4))
    f.axes(xlabel="", ylabel=r"\Delta\mathrm{LOD}\ (\mathrm{ms})", xticks=MONTH_DAY[1:-1],
           xticklabels=[""] * 11, yticks=[-1.0, -0.5, 0.5], xat=0, yat=0, over=0.3)
    for k, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[k] + MONTH_DAY[k + 1]) / 2, -1.0), name, pos="below", size="footnotesize",
               color="mutedtext")
    for d, v in DOTS:
        c.point(f(d, v), r=0.9, color="muted")
    c.curve([f(d, v) for d, v in zip([DAYS[-1] - 365.25] + DAYS + [DAYS[0] + 365.25], [WAVE[-1]] + WAVE + [WAVE[0]])],
            color="accent", width=style.CURVE)
    x1 = 365.25
    c.path([f(x1, -1.0), f(x1, 0.8)], color="ink", width=style.AXIS, layer=0)
    for dl in (-6, -4, -2, 2, 4):
        y = dl * MS_PER_1E25
        c.tick(f(x1, y), (1, 0))
        c.label(f(x1, y), str(dl), pos="right", size="footnotesize", gap=2.6, tick=True)
    c.label(f(x1, 0.8), r"\Delta L_\mathrm{atm}\ (10^{25}\ \mathrm{kg\,m^2/s})", pos="above left", gap=3)
    i_hi = max(range(len(WAVE)), key=lambda k: WAVE[k])
    i_lo = min(range(len(WAVE)), key=lambda k: WAVE[k])
    c.label(f(DAYS[i_hi], WAVE[i_hi]), r"+0.46", pos="above", size="footnotesize", color="accent")
    c.label(f(DAYS[i_lo], WAVE[i_lo]), r"-0.71", pos="below right", size="footnotesize", color="accent")
    assert round(WAVE[i_hi], 2) == 0.46 and round(WAVE[i_lo], 2) == -0.71
