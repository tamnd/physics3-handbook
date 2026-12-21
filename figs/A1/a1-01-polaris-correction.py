"""A1, Chapter 1, fig:sky-polaris-correction. The correction h_P - phi = p cos H for Polaris against the local sidereal
time, from eq:sky-polaris-correction, with p = 0.62 degrees and the right ascension of Polaris in 2027, 47.19 degrees
(3.146 h), as the text gives it from skychart.

The program checks the numbers with the helper _a1_01: star_place puts Polaris 0.625 degrees from the pole on 1 January
2027 (skychart, which adds the aberration, gives 0.620) and at the right ascension 46.87 degrees; the aberration moves
a star this close to the pole by about 0.3 degrees in right ascension, so the figure uses the 47.19 of skychart. The
local sidereal time at 20:00 in Hanoi (UTC+7, 105.8542 E) on 1 January 2027 is 2.79 h, where the correction is +0.617.
"""

import math

import _a1_01 as k

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

P = 0.62
ALPHA_H = 47.19 / 15          # the right ascension of Polaris in 2027, in hours
T = k.jd(2027, 1, 1, 20.0)
LST = k.lst(T, k.PLACES["Hanoi"][1]) / 15
RA, DEC = k.star_place(k.star_by_name("Polaris"), T)


def corr(theta: float) -> float:
    return P * math.cos(math.radians(15 * (theta - ALPHA_H)))


assert abs(90 - DEC - P) < 0.01 and abs(RA - 47.19) < 0.4
assert abs(ALPHA_H - 3.15) < 0.005
assert abs(LST - 2.79) < 0.005 and abs(corr(LST) - 0.617) < 0.0015
assert abs(corr(ALPHA_H + 6)) < 1e-9 and abs(ALPHA_H + 6 - 9.15) < 0.005 and abs(ALPHA_H + 18 - 21.15) < 0.005

ALT = ("A graph of the correction for Polaris, the altitude of Polaris less the latitude, in degrees, against the "
       "local sidereal time from 0 to 24 hours. It is a cosine curve of amplitude 0.62 degrees, with its top, plus "
       "0.62, at 3.15 hours, its bottom, minus 0.62, at 15.15 hours, and zeros at 9.15 and 21.15 hours. A dot at "
       "2.79 hours, 20:00 in Hanoi on 1 January 2027, marks the correction plus 0.617 degrees.")


@figure("a1-01-polaris-correction", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def polaris_correction(c):
    ph.plot_frame(c, 0, 24, -0.8, 0.8, x=r"\theta_\mathrm{L}", xunit="h", y=r"h_\mathrm{P} - \phi",
                  yunit=r"^\circ", xticks=[0, 3, 6, 9, 12, 15, 18, 21, 24], yticks=[-0.6, -0.3, 0, 0.3, 0.6])
    c.path([(0, 0), (24, 0)], color="muted", width=style.CONSTR)
    c.curve([(i / 20, corr(i / 20)) for i in range(0, 481)])
    top, bottom = ALPHA_H, ALPHA_H + 12
    c.helper((top, 0), (top, P))
    c.helper((bottom, 0), (bottom, -P))
    c.text((top + 0.3, P), "$+$0.62° at 3.15 h", pos="above right", gap=1.5, halo=True)
    c.text((bottom, -P), "$-$0.62° at 15.15 h", pos="below", gap=2.5, halo=True)
    for z in (ALPHA_H + 6, ALPHA_H + 18):
        c.point((z, 0), color="ink", r=1.5, hollow=True)
        c.label((z, 0), f"{z:.2f}" + r"\ \mathrm{h}", pos="below left" if z < 12 else "below right", gap=2.5,
                halo=True)
    c.point((LST, corr(LST)), color="ink", r=2.2)
    # the words of the dot go in the free box under the axis on the left, joined to the dot by a thin line
    c.segment((LST - 0.1, corr(LST) - 0.05), (1.3, -0.19), color="muted", width=0.4)
    c.text((0.4, -0.25), "20:00 Hanoi", pos="right", gap=0, halo=True)
    c.text((0.4, -0.41), "1 Jan 2027", pos="right", gap=0, halo=True)
    c.label((0.4, -0.57), r"\theta_\mathrm{L} = 2.79\ \mathrm{h},\ +0.617^\circ", pos="right", gap=0, halo=True)
