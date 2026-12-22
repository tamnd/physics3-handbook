"""A1, Chapter 4, fig:tel-lab-readers. Simulated results of lab:tel-dark-sky: the limiting magnitude at the zenith
from ten readers at ten places in Vietnam, from city centres to dark places, each from star counts in the box of
Orion on three nights, 7 to 9 January 2027 at 21:00, with the bar of its spread, and the model value of each place.

The results are a model, not measurements. Each place gets a model limiting magnitude at the zenith (the list PLACES,
from 3.0 in the centre of Ho Chi Minh City to 6.1 at Đồng Văn; values chosen to span the reports of Globe at Night,
not measured there). Each night the reader sees to that value, less the dimming k (X - 1) of the airmass at the
altitude of Alnilam, the middle of the belt (57 to 69 degrees), plus a random error of 0.25 magnitude from the night
and the eye (fixed seed 2027). The reader counts the stars of the box to that magnitude, reads the count table of the
text between its rows, and adds back the dimming. The dot is the mean of the three nights; the bar is their standard
deviation, or 0.25 magnitude, half a row of the table, if that is larger. The hollow circle is the model value.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_04 as k
from phb.figlib import WIDE, figure

PLACES = [("Ho Chi Minh City, centre", 10.78, 106.70, 3.0), ("Hanoi, centre", 21.03, 105.85, 3.3),
          ("Thủ Đức", 10.85, 106.77, 3.7), ("Đà Nẵng", 16.05, 108.21, 4.1), ("Cần Thơ", 10.03, 105.78, 4.3),
          ("Huế", 16.46, 107.59, 4.5), ("Sóc Sơn", 21.26, 105.85, 4.6), ("Đà Lạt", 11.94, 108.44, 5.3),
          ("Côn Đảo", 8.68, 106.61, 5.8), ("Đồng Văn", 23.28, 105.36, 6.1)]
NIGHT_ERR = 0.25
_, _, INS = k.orion()
TABLE = k.count_table(INS)
ALNILAM = next(dict(r, ra_deg=r["ra"], dec_deg=r["dec"], pmra_cosdec=0.0, pmdec=0.0) for r in k.lab_rows()
               if r["hr"] == "1903")
ORDER = [1, 6, 0, 2, 3, 5, 4, 7, 8, 9]              # the order of the places in the random draws


def results() -> list[tuple[str, float, float, float, list]]:
    rng = np.random.default_rng(2027)
    out = {}
    for i in ORDER:
        name, lat, lon, model = PLACES[i]
        nights = []
        for day in (7, 8, 9):
            alt = k1.star_altaz(ALNILAM, k1.jd(2027, 1, day, 21), lat, lon)[0]
            dim = k.dimming(alt)
            n = k.count(INS, model - dim + NIGHT_ERR * rng.normal())
            nights.append((alt, n, k.limit_from_table(TABLE, n) + dim))
        zs = [z for _, _, z in nights]
        out[i] = (name, model, float(np.mean(zs)), max(float(np.std(zs, ddof=1)), 0.25), nights)
    return [out[i] for i in range(len(PLACES))]


RES = results()
assert [round(r[2], 2) for r in RES] == [2.86, 3.04, 3.69, 4.06, 4.14, 4.48, 4.50, 5.40, 5.48, 6.33]
assert all(57 < a < 69 for r in RES for a, _, _ in r[4])

ALT = ("A chart of simulated results, not measurements: the limiting magnitude at the zenith found by ten readers at "
       "ten places in Vietnam from star counts in Orion on three nights, one row a place, from the centre of Ho Chi "
       "Minh City at the top to Đồng Văn at the bottom. Each result is a dot with a horizontal error bar of about a "
       "quarter to half a magnitude, next to a hollow circle for the model value of the place. The results go from "
       "2.9 in the centre of Ho Chi Minh City and 3.0 in the centre of Hanoi, through about 4 to 4.5 in Đà Nẵng, Cần "
       "Thơ, Huế and Sóc Sơn, to 5.4 and 5.5 at Đà Lạt and Côn Đảo and 6.3 at Đồng Văn.")


@figure("a1-04-lab-readers", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def lab_readers(c):
    x0, x1 = 2.0, 7.0
    n = len(RES)
    y0, y1 = -0.9, n - 0.3
    c.path([(x0, y0), (x1, y0)], color="ink", width=0.6, arrow="->")
    for t in range(2, 7):
        c.tick((t, y0), (0, 1))
        c.label((t, y0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
        c.path([(t, y0), (t, y1)], color="light", width=0.4)
    c.label((x1, y0), r"m_V", pos="right", gap=3)
    c.text(((x0 + x1) / 2, y0), "limiting magnitude at the zenith", pos="below", gap=13)
    for j, (name, model, mean, bar, _) in enumerate(RES):
        y = n - 1 - j
        c.path([(mean - bar, y), (mean + bar, y)], color="ink", width=0.6)
        for e in (mean - bar, mean + bar):
            c.tick((e, y), (0, 1), length=3.0, width=0.6)
        c.point((model, y), color="accent", r=2.4, hollow=True)
        c.point((mean, y), r=1.9)
        c.text((x0, y), name, pos="left", gap=3)
    c.point((4.7, n - 1.0), color="accent", r=2.4, hollow=True)
    c.text((4.7, n - 1.0), "model value of the place", pos="right", gap=4)
    c.point((4.7, n - 2.0), r=1.9)
    c.text((4.7, n - 2.0), "reader, mean of three nights", pos="right", gap=4)
