"""F7, Chapter 1, fig:rdp-regulus-time, Section 2 (Ptolemy's rate of precession). The longitude of Regulus against
time, in the astronomical count of years (year 0 is 1 BCE). The true longitude of date comes from the Bright Star
Catalogue and the precession of Capitaine and others (2003): 120.37 degrees at 128 BCE (year -127.5) and 124.04
degrees at A.D. 137.5 (data/F7/almagest-stars); over 400 years it is drawn as the straight line through these two.
The hollow marks are the values of the sources (Halma 1816, volume 2, page 12): Hipparchus, 29 5/6 degrees from the
summer solstice, so 119.83 degrees, in the 50th year of the third Callippic period, 128 BCE; Ptolemy, 122.5 degrees,
in A.D. 139. The dashed line through them is Ptolemy's rate of one degree in a hundred years."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_01 import star  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

T0, L0, T1 = -127.5, 120.37, 137.5
L1 = float(star("Regulus")["lon_of_epoch"])
HIPP, PTOL = (-127, 90 + 29 + 5 / 6), (139, 122.5)
SLOPE = (PTOL[1] - HIPP[1]) / (PTOL[0] - HIPP[0])
assert round(L1, 2) == 124.04 and round(HIPP[1], 2) == 119.83 and abs(SLOPE - 0.01) < 0.0002


def true(t):
    return L0 + (L1 - L0) * (t - T0) / (T1 - T0)


assert round(true(-200), 1) == 119.4 and round(true(200), 1) == 124.9

ALT = ("A graph of the longitude of Regulus in degrees, from 118 to 126, against the year from 200 BCE to AD 200. A "
       "solid straight line rises from about 119.4 to about 124.9, labelled true. A hollow mark at 128 BCE and "
       "119.83 degrees is labelled Hipparchus, and a hollow mark at AD 139 and 122.5 degrees is labelled Ptolemy. A "
       "dashed line through the two hollow marks rises less steeply and is labelled 1 degree in 100 years.")


@figure("f7-01-regulus-time", size=(4.4, 2.6), aspect="auto", alt=ALT)
def regulus_time(c):
    ph.plot_frame(c, -200, 200, 118, 126, x="t", y=r"\lambda", xunit="", yunit=r"^\circ",
                  xticks=[-199, -99, 1, 100, 200], xticklabels=[r"\text{200 BCE}", r"\text{100 BCE}", r"\text{AD 1}", r"\text{AD 100}",
                               r"\text{AD 200}"],
                  yticks=[118, 120, 122, 124, 126], yticklabels=["118", "120", "122", "124", "126"], grid=False)
    c.curve([(-200, true(-200)), (200, true(200))], color="ink", width=1.2)
    c.text((150, true(150)), "true", pos="above left", gap=3)
    line = [(t, HIPP[1] + SLOPE * (t - HIPP[0])) for t in (-200, 200)]
    c.curve(line, color="ink", dash="dashed", width=0.8)
    c.text((-40, HIPP[1] + SLOPE * (-40 - HIPP[0])), "1° in 100 years", pos="below right", gap=3)
    c.point(HIPP, hollow=True, r=2.4)
    c.text(HIPP, "Hipparchus", pos="below right", gap=3)
    c.point(PTOL, hollow=True, r=2.4)
    c.text(PTOL, "Ptolemy", pos="below right", gap=3)
