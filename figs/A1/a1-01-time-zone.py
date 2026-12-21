"""A1, Chapter 1, fig:sky-time-zone. The clock time of the mean solar noon in the zone UTC+7 against the longitude,
for six places in Vietnam: t = 12:00 - (4 min per degree) x (longitude - 105 degrees E).

The longitudes: Hanoi 105.85, Ho Chi Minh City 106.70 and Dien Bien Phu 103.02 degrees E as in the text (sec
sky-time); Ha Giang 104.98 and Ca Mau 105.15 as in the helper (_a1_01.PLACES); Da Nang 108.22.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

# (name, longitude in degrees E, place of the label)
PLACES = [
    ("Điện Biên Phủ", 103.02, "above right"),
    ("Hà Giang", 104.98, "below left"),
    ("Cà Mau", 105.15, "above right"),
    ("Hanoi", 105.85, "above right"),
    ("Ho Chi Minh City", 106.70, "above right"),
    ("Đà Nẵng", 108.22, "above right"),
]


def noon(lon):
    """The mean noon in minutes after 12:00 of UTC+7: the Sun is 4 minutes earlier for each degree east of 105 E."""
    return -4.0 * (lon - 105.0)


# the mean noons of the text: Hanoi 11:56.6, Ho Chi Minh City 11:53.2, Dien Bien Phu 12:07.9
assert abs(noon(105.85) + 3.4) < 0.05 and abs(noon(106.70) + 6.8) < 0.05 and abs(noon(103.02) - 7.9) < 0.05

X0, X1, Y0, Y1 = 102.5, 108.8, -14.0, 10.0
YT = [-12, -8, -4, 0, 4, 8]
YL = ["11{:}48", "11{:}52", "11{:}56", "12{:}00", "12{:}04", "12{:}08"]

ALT = ("A graph of the clock time of the mean solar noon, from 11:48 to 12:08 in the zone UTC+7, against the "
       "longitude, from 103 to 108 degrees east. A straight line falls by 4 minutes for each degree and crosses "
       "12:00 at 105 degrees east, the meridian of the zone. On it lie six places in Vietnam: Điện Biên Phủ "
       "at 12:07.9, Hà Giang and Cà Mau near 12:00, Hanoi at 11:56.6, Ho Chi Minh City at 11:53.2 and Đà Nẵng at "
       "11:47.1.")


@figure("a1-01-time-zone", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def time_zone(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    ox, oy = 0.06 * (X1 - X0), 0.06 * (Y1 - Y0)
    f.axes(r"\Lambda", "", r"^\circ E", "", xticks=range(103, 109), yticks=YT, yticklabels=YL, over=(ox, oy))
    c.text(f(X0, Y1) + (0, oy), "mean noon on the clock", pos="right", gap=4)
    # the meridian of the zone
    c.segment(f(105, Y0), f(105, Y1), color="muted", width=0.5, dash="dashed")
    c.text(f(105.05, -13.0), "meridian of UTC+7", pos="right", color="muted")
    # the line of 4 minutes for each degree
    c.curve([f(X0, noon(X0)), f(105 - Y0 / 4, Y0)], color="accent")
    # the slope triangle: 1 degree across, 4 minutes down
    a, b = 103.2, 104.2
    c.path([f(a, noon(a)), f(b, noon(a)), f(b, noon(b))], color="ink", width=0.5)
    c.label(f((a + b) / 2, noon(a)), r"1^\circ", pos="above", gap=1.5)
    c.text(f(b, (noon(a) + noon(b)) / 2), "4 min", pos="right", gap=2)
    for name, lon, pos in PLACES:
        c.point(f(lon, noon(lon)), r=2.2)
        c.text(f(lon, noon(lon)), name, pos=pos, gap=3)
