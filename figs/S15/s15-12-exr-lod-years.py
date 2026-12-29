"""S15, Chapter 12, fig:amo-exr-lod-years (exr:amo-lod-years). The yearly means of the excess length of the day,
LOD - 86 400 s in ms, for each full year 1962 to 2025 of the IERS series EOP 20 C04 (refs/iers-eop20c04.yaml), the
means of the twelve monthly means, read from data/M1/iers-lod/extract/lod_monthly.csv (LY_ALL of _s15_12c.py).
Small grey dots joined by a thin grey line; the seven years of the table of the problem, 1965 to 2025 in steps of
ten years, as larger accent dots (LY_YEARS).
"""

from _s15_12c import LY_ALL, LY_MEAN, LY_TXT, LY_YEARS

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert -0.5 < min(v for _, v in LY_ALL) and max(v for _, v in LY_ALL) < 3.5
assert LY_TXT[1995] == "2.31" and LY_TXT[2005] == "0.44"

ALT = ("A graph of the yearly mean of the length of the day minus 86 400 seconds, in milliseconds, from -0.5 to 3.5, "
       "against the year, from 1960 to 2030. Small grey dots, one for each year, rise from about 1.3 ms in 1962 to "
       "3.1 ms in 1972, swing down and up between about 1.2 and 2.9 ms until 1995, fall to about 0.3 ms in 2003, rise "
       "to about 1.3 ms in 2016 and fall below zero after 2020. Seven larger coloured dots mark the years 1965, 1975, "
       "1985, 1995, 2005, 2015 and 2025.")


@figure("s15-12-exr-lod-years", size=(4.2, 2.0), alt=ALT)
def lod_years(c):
    f = ph.Frame(c, (1958, 2032), (-0.6, 3.6), box=(0, 0, 3.5, 1.5))
    f.axes("t", r"\mathrm{LOD} - 86\,400\,\mathrm{s}", "year", "ms",
           xticks=[1960, 1980, 2000, 2020], yticks=[0, 1, 2, 3], over=(0.1, 0.12))
    c.path([tuple(f(t, v)) for t, v in LY_ALL], color="muted", width=style.CONSTR)
    for t, v in LY_ALL:
        c.point(tuple(f(t, v)), r=1.0, color="muted")
    for t in LY_YEARS:
        c.point(tuple(f(t, LY_MEAN[t])), r=2.0, color="accent")
