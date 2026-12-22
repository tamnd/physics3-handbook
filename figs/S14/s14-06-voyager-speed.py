"""S14, Chapter 6, fig:fst-voyager-speed. The speed of Voyager 1 relative to the Sun on 1 January of each year from 1990
to 2025 (36 values, VOY_YEAR and VOY_SPEED of _s14_06b, read from data/S14/voyager1-speed/extract/voyager1.csv, JPL
Horizons). (a) On a speed scale from 0 to 20 km/s: the dots lie on an almost flat line. (b) The same dots on a scale
from 16.8 to 18.0 km/s: the speed falls every year, and the drop from one year to the next gets smaller.
"""

from _s14_06b import VOY_SPEED, VOY_YEAR

from phb.figlib import figure
from phb.figlib import physics as ph

assert len(VOY_SPEED) == 36 and 16.8 < min(VOY_SPEED) and max(VOY_SPEED) < 18.0
BOX = (0.0, 0.0, 1.75, 1.45)
YEARS = [1990, 2000, 2010, 2020]

ALT = ("Two graphs side by side of the speed v in km/s against the year, from 1990 to 2025, with one dot for each "
       "year. (a) The speed axis runs from 0 to 20. The dots form an almost flat row near 17 to 18. (b) The speed "
       "axis runs from 16.8 to 18.0. The dots fall from near 17.9 in 1990 to near 16.9 in 2025, steeply at first and "
       "then less and less steeply.")


def panel(c, lo, hi, yticks, yticklabels, r):
    f = ph.Frame(c, (1988, 2027), (lo, hi), box=BOX)
    f.axes("", "v", "", "km/s", xticks=YEARS, yticks=yticks, xticklabels=[str(y) for y in YEARS],
           yticklabels=yticklabels, over=(0.15, 0.15))
    for y, v in zip(VOY_YEAR, VOY_SPEED, strict=True):
        f.point(y, v, r=r)
    c.text(f(2027, lo) + (0.15, 0.0), "year", pos="below left", gap=10)


@figure("s14-06-voyager-speed", size=(5.1, 2.1), panels=2, aspect="auto", alt=ALT)
def voyager_speed(a, b):
    panel(a, 0, 20, [0, 5, 10, 15, 20], None, 1.3)
    panel(b, 16.8, 18.0, [16.8, 17.0, 17.2, 17.4, 17.6, 17.8, 18.0],
          ["16.8", "17.0", "17.2", "17.4", "17.6", "17.8", "18.0"], 1.6)
