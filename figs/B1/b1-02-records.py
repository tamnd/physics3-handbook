"""B1, Chapter 2, fig:jmp-records. The men's world records of the high jump and the long jump against the year, from
the progressions of World Athletics (Hymans and Matrahazi, Progression of IAAF World Records, 2015 edition; neither
record has been beaten since). Each dot is a new record; the line holds the record until the next one. Only the
first record of each year is kept. The asserts check the numbers of the text."""

from phb.figlib import figure
from phb.figlib import physics as ph

HIGH = [(1912, 2.00), (1924, 2.03), (1934, 2.06), (1937, 2.09), (1941, 2.11), (1953, 2.12), (1956, 2.15),
        (1957, 2.16), (1960, 2.22), (1963, 2.28), (1971, 2.29), (1973, 2.30), (1976, 2.32), (1977, 2.33),
        (1978, 2.34), (1980, 2.36), (1983, 2.38), (1984, 2.39), (1985, 2.41), (1987, 2.42), (1988, 2.43),
        (1989, 2.44), (1993, 2.45)]
LONG = [(1901, 7.61), (1921, 7.69), (1924, 7.76), (1925, 7.89), (1928, 7.93), (1931, 7.98), (1935, 8.13), (1960, 8.21),
        (1961, 8.28), (1962, 8.31), (1964, 8.34), (1965, 8.35), (1968, 8.90), (1991, 8.95)]
END = 2026
assert HIGH[-1] == (1993, 2.45) and LONG[-1] == (1991, 8.95) and (1968, 8.90) in LONG and (1935, 8.13) in LONG
assert all(b[1] > a[1] and b[0] > a[0] for s in (HIGH, LONG) for a, b in zip(s, s[1:]))
assert abs(HIGH[-1][1] - HIGH[0][1] - 0.45) < 1e-9 and abs(8.90 - 8.35 - 0.55) < 1e-9


def stairs(data):
    pts = []
    for (y0, v), (y1, _) in zip(data, data[1:] + [(END, None)]):
        pts += [(y0, v), (y1, v)]
    return pts


ALT = ("Two graphs of world records against the year, from 1900 to 2030, as rising stairs. Left: the high jump, "
       "from 2.00 metres in 1912 to 2.45 metres in 1993, rising fastest in the 1960s and 1980s, and flat since 1993. "
       "Right: the long jump, from 7.61 metres in 1901 to 8.13 in 1935, flat until 1960, then a jump from 8.35 to "
       "8.90 metres in 1968, and 8.95 metres in 1991, flat since.")


@figure("b1-02-records", size=(5.2, 2.2), aspect="auto", alt=ALT)
def records(c):
    hi = ph.Frame(c, (1900, 2030), (1.9, 2.5), box=(0, 0, 4, 3))
    hi.axes("", "\\text{record}", "", "m", xticks=[1900, 1950, 2000], yticks=[1.9, 2.1, 2.3, 2.5], over=0.25)
    pts = stairs(HIGH)
    hi.curve(([p[0] for p in pts], [p[1] for p in pts]), color="series1")
    for y, v in HIGH:
        hi.point(y, v, color="series1", r=1.8)
    c.text(hi(1970, 2.0), "high jump", pos="center")
    lo = ph.Frame(c, (1900, 2030), (7.5, 9.0), box=(5.6, 0, 9.6, 3))
    lo.axes("", "\\text{record}", "", "m", xticks=[1900, 1950, 2000], yticks=[7.5, 8.0, 8.5, 9.0], over=0.25)
    pts = stairs(LONG)
    lo.curve(([p[0] for p in pts], [p[1] for p in pts]), color="series2")
    for y, v in LONG:
        lo.point(y, v, color="series2", r=1.8)
    c.text(lo(1990, 7.7), "long jump", pos="center")
    c.text(lo(1968, 8.90), "Beamon", pos="above")
    c.text(hi(1993, 2.45), "Sotomayor", pos="below right")
