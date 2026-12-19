"""E1, Chapter 4, fig:pot-voltage-scale. Voltages on a log scale, from a cell to a thundercloud.

Nominal values: a 1.5 V cell, a USB port (5 V), a 9 V battery, the mains (230 V). Estimates of this chapter: about
10 kV for the spark from a knuckle (est:pot-knuckle), 450 kV for a school Van de Graaff generator of radius 0.15 m
(est:pot-van-de-graaff). From the sources: the 10 MV design of Van de Graaff's machine of 1933 [vandegraaff1933], the
largest potential difference measured by balloon in a thunderstorm, 130 MV [marshall2001], and the 1.3 GV inferred
from muons [hariharan2019].
"""

from _e1_04 import EB, log_scale

from phb.figlib import FULL, figure

V_SCHOOL = EB * 0.15
assert abs(V_SCHOOL - 4.5e5) < 1

ITEMS = [(1.5, "cell", "above"), (5.0, "USB", "below"), (9.0, "9 V battery", "above", 0.95),
         (230.0, "mains", "below"), (1e4, "spark from a knuckle", "above"), (V_SCHOOL, "school generator", "below"),
         (1e7, "Van de Graaff, 1933", "above"), (1.3e8, "thunderstorm, balloon", "below"),
         (1.3e9, "thundercloud, muons", "above", 0.95)]

ALT = ("A horizontal scale of voltage in volts, from 1 to 10 to the 9. Marked from left to right: a cell, 1.5; a USB "
       "port, 5; a 9 volt battery; the mains, 230; the spark from a knuckle, about 10 thousand; a school Van de Graaff "
       "generator, 450 thousand; the design of Van de Graaff's machine of 1933, 10 million; the largest difference "
       "measured by balloon in a thunderstorm, 130 million; and the potential of a thundercloud inferred from muons, "
       "1.3 billion.")


@figure("e1-04-voltage-scale", size=(FULL, 1.6), alt=ALT)
def voltage_scale(c):
    c.view(-0.5, 12.4, -1.7, 1.6)
    log_scale(c, 0, 9, 11.0, ITEMS, r"V\ (\mathrm{V})")
