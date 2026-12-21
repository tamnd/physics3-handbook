"""A1, Chapter 1, fig:sky-polaris-distance. The angle between Polaris and the north celestial pole from 1000 to 3000.

The place of Polaris on 1 January of each year is star_place of the helper _a1_01: the proper motion of the Bright Star
Catalogue from J2000, then the IAU 1976 precession of Meeus (1998), chapter 21, as skychart does. The angle is 90
degrees less the declination of the date. The program checks the numbers of the caption: 6.2 degrees in 1000, 0.62 in
2027, least 0.46 about 2100, 2.3 by 2500 and 5.0 by 3000.
"""

import _a1_01 as k

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

POLARIS = k.star_by_name("Polaris")


def dist(year: int) -> float:
    """The angle in degrees from Polaris to the north celestial pole on 1 January of the year."""
    return 90.0 - k.star_place(POLARIS, k.jd(year, 1, 1, 0.0, tz=0.0))[1]


YEARS = list(range(1000, 3001, 5))
D = [dist(y) for y in YEARS]
YMIN = min(range(2000, 2201), key=dist)
assert abs(dist(1000) - 6.2) < 0.05
assert abs(dist(2027) - 0.62) < 0.01
assert abs(dist(YMIN) - 0.46) < 0.005 and abs(YMIN - 2100) <= 10
assert abs(dist(2500) - 2.3) < 0.05
assert abs(dist(3000) - 5.0) < 0.06

ALT = ("A graph of the angle between Polaris and the north celestial pole, in degrees, against the year from 1000 to "
       "3000. The curve falls from 6.2 degrees in 1000 to 0.62 degrees in 2027 and to its least value, 0.46 degrees, "
       "about 2100. Then it rises again, to 2.3 degrees in 2500 and 5.0 degrees in 3000.")


@figure("a1-01-polaris-distance", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def polaris_distance(c):
    ph.plot_frame(c, 1000, 3000, 0, 7, x="", y="p", yunit=r"^\circ", xticks=[1000, 1500, 2000, 2500, 3000],
                  yticks=[0, 1, 2, 3, 4, 5, 6, 7])
    c.text((3120, 0), "year", pos="right", gap=2)
    c.curve(list(zip(YEARS, D)))
    marks = [(1000, "6.2^\\circ", "right"), (2500, "2.3^\\circ", "above left"), (3000, "5.0^\\circ", "left")]
    for y, lab, pos in marks:
        c.point((y, dist(y)), color="accent", r=2.0)
        c.label((y, dist(y)), lab, pos=pos, gap=3.5, halo=True)
    # 2027 and the least angle lie close together: their labels sit above, joined to the points by thin lines
    for y, lab, at in ((2027, "0.62° in 2027", (1700, 2.2)), (YMIN, "0.46° about 2100", (2330, 4.1))):
        c.point((y, dist(y)), color="accent", r=2.0)
        c.segment((y, dist(y) + 0.15), (at[0], at[1] - 0.2), color="muted", width=0.4)
        c.text(at, lab, pos="above", gap=1, halo=True)
