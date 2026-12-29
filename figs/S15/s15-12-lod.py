"""S15, Chapter 12, fig:amo-lod (sec:amo-earth, ex:amo-day). The excess length of the day, LOD - 86 400 s in ms,
from the IERS series EOP 20 C04 (refs/iers-eop20c04.yaml), 1962 to 2026: the monthly means (thin grey line) and the
centred means over 12 months (accent), both from data/M1/iers-lod/extract (LOD_* of _s15_12b.py). The longest and
the shortest mean over 12 months are marked, 3.1 ms about 1972 and -0.3 ms about 2022. A dashed ink line has the
slope of the slow growth of the day, 1.8 ms per century (stephenson2016, DAY_RATE); it is drawn through the mean of
the record at the middle year, so only its slope counts.
"""

from _s15_12b import DAY_RATE, LOD_LOW, LOD_MEAN, LOD_MEAN12, LOD_MONTHS, LOD_TOP

from phb.figlib import figure, style
from phb.figlib import physics as ph

T0, T1 = LOD_MONTHS[0][0], LOD_MONTHS[-1][0]
TM = (T0 + T1) / 2


def tide_line(t):
    """The dashed line: the slope DAY_RATE ms per century, through the mean of the record at the middle year."""
    return LOD_MEAN + DAY_RATE * (t - TM) / 100


assert f"{LOD_TOP[1]:.1f}" == "3.1" and f"{LOD_LOW[1]:.1f}" == "-0.3" and f"{DAY_RATE:.1f}" == "1.8"
assert -1.5 < min(v for _, v in LOD_MONTHS) and max(v for _, v in LOD_MONTHS) < 4.0
assert f"{tide_line(T1) - tide_line(T0):.2f}" == "1.17"          # 1.8 ms per century over the 64.8 years drawn

ALT = ("A graph of the length of the day minus 86 400 seconds, in milliseconds, from -1.5 to 4, against the year, from"
       " 1960 to 2030. A thin grey line of monthly means wiggles up and down each year. A coloured line, the mean over"
       " 12 months, rises from about 1.3 ms in 1962 to a top of 3.1 ms about 1972, falls to about 0.7 ms near 2000, "
       "and falls again to -0.3 ms about 2022. A dashed straight line rises gently from left to right, by a little "
       "over 1 ms across the whole graph, and is marked eclipses, 1.8 ms per century.")


@figure("s15-12-lod", size=(5.0, 2.2), alt=ALT)
def lod(c):
    f = ph.Frame(c, (1958, 2032), (-1.5, 4.2), box=(0, 0, 4.3, 1.7))
    f.axes("t", r"\mathrm{LOD} - 86\,400\,\mathrm{s}", "year", "ms",
           xticks=[1960, 1970, 1980, 1990, 2000, 2010, 2020, 2030], yticks=[-1, 0, 1, 2, 3, 4], over=(0.1, 0.12))
    c.path([tuple(f(t, v)) for t, v in LOD_MONTHS], color="muted", width=style.CONSTR)
    c.path([tuple(f(t, v)) for t, v in LOD_MEAN12], color="accent", width=style.CURVE)
    c.path([tuple(f(T0, tide_line(T0))), tuple(f(T1, tide_line(T1)))], color="ink", width=style.VECTOR,
           dash="dashed")
    c.point(tuple(f(*LOD_TOP)), color="accent")
    c.label(tuple(f(*LOD_TOP)), r"3.1\,\mathrm{ms}", pos="above", gap=12)    # above the monthly wiggles
    c.point(tuple(f(*LOD_LOW)), color="accent")
    c.label(tuple(f(*LOD_LOW)), r"-0.3\,\mathrm{ms}", pos="below left", gap=6)
    p = f(2016, tide_line(2016))
    q = f(2008, 3.55)
    c.path([tuple(p), tuple(q)], color="ink", width=style.CONSTR)
    c.text(tuple(q), "eclipses, 1.8 ms per century", pos="above", gap=2)
