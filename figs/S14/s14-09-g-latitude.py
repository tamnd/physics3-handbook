"""S14, Chapter 9, fig:wgt-g-latitude (sec:wgt-weight, ex:wgt-hanoi-pole). The normal gravity of WGS 84 at sea level
against the geodetic latitude, from data/S14/normal-gravity (Somigliana's formula with the constants of nima2000): the
19 rows of 0 to 90 degrees joined by a smooth curve, and dots at Ho Chi Minh City (10.82, 9.782145), Hanoi (21.03,
9.786978), Oslo (59.91, 9.819106) and the North Pole (90, 9.832185). The curve rises from 9.780325 to 9.832185 m/s^2.
"""

from _s14_09a import GAMMA_LAT, GAMMA_PLACE

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the acceleration of free fall g in metres per second squared, from 9.78 to 9.83, against the "
       "latitude in degrees, from 0 to 90. A smooth curve starts flat at 9.780 at the equator, rises most steeply "
       "near 45 degrees, and levels off at 9.832 at the pole. Dots on the curve mark Ho Chi Minh City, Hanoi, Oslo "
       "and the North Pole.")

PLACES = (("Ho Chi Minh City", "below right"), ("Hanoi", "above left"), ("Oslo", "above left"),
          ("North Pole", "left"))


@figure("s14-09-g-latitude", size=(5.2, 2.4), aspect="auto", alt=ALT)
def g_latitude(c):
    f = ph.Frame(c, (0.0, 90.0), (9.775, 9.835), box=(0.0, 0.0, 3.9, 1.8))
    f.axes("", "g", "", "m/s^2", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[9.78, 9.79, 9.80, 9.81, 9.82, 9.83], yticklabels=["9.78", "9.79", "9.80", "9.81", "9.82", "9.83"],
           over=0.12)
    c.text(tuple(f(90.0, 9.775) + (0.12, 0.0)), "latitude (degrees)", pos="right", gap=3)
    c.path([tuple(f(x, y)) for x, y in GAMMA_LAT], color="accent", width=style.CURVE, smooth=True)
    for name, pos in PLACES:
        x, y = GAMMA_PLACE[name]
        c.point(tuple(f(x, y)), r=2.0)
        if name == "North Pole":
            c.text(tuple(f(x, y - 0.0075)), name, pos=pos, gap=3)
        else:
            c.text(tuple(f(x, y)), name, pos=pos, gap=4)
