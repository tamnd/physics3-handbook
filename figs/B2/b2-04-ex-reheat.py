"""B2, Chapter 4, fig:pwp-ex-reheat, exr:pwp-reheat. The ideal Rankine cycle of ex:pwp-rankine with reheat, on a
temperature-entropy diagram with the dome of water (_b2_04.py). The steam leaves the boiler at 3 (10 MPa, 500 °C),
expands to 2 MPa at 4 (about 261 °C, superheated, since water boils at 212.4 °C at 2 MPa), is heated again along
the isobar of 2 MPa to 500 °C at 5 (s5 = 7.4337 kJ/(kg K)), and expands to the condenser at 6. A light grid every
100 K lets the reader find the temperature of state 4. The asserts check the numbers of exr:pwp-reheat."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import ISO, K0, SAT, at_T, cycle, dome, expand_to, liquid_10mpa  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

C = cycle()
S1, TC = C["1"][1], C["1"][2]
S3, TH = C["3"][1], C["3"][2]
H4, T4 = expand_to("2", S3)
H5, S5 = at_T("2", 773.15)
assert round(H4, 2) == 2930.74 and round(H5, 2) == 3468.24 and round(S5, 4) == 7.4337
assert round(T4 - K0) == 261 and round(SAT["2"]["T_K"] - K0, 1) == 212.4


def boiler():
    liq = [(s, t) for s, t, _ in liquid_10mpa() if s >= S1]
    return [(S1, C["2"][2])] + liq + [(s, t) for t, h, s, _ in ISO["10"] if 400 <= t <= TH + 1e-6]


REHEAT = [(S3, T4)] + [(s, t) for t, h, s, ph_ in ISO["2"] if ph_ == "vapor" and S3 < s < S5] + [(S5, TH)]

ALT = ("A temperature-entropy diagram with a light grid every 100 kelvin. Temperature runs up from 0 to 900 K and "
       "entropy across from 0 to 9 kilojoules per kilogram per kelvin, with the grey dome of water behind. The "
       "cycle rises from point 1 at about 320 K along the left edge of the dome, crosses it at about 584 K and "
       "climbs to point 3 at 773 K. It drops straight down to point 4, above the right side of the dome near "
       "530 K, curves up again to point 5 at 773 K, further right, and drops straight down to point 6 inside the "
       "dome. A line across the dome at about 320 K returns to 1.")


@figure("b2-04-ex-reheat", size=(4.5, 3.0), aspect="auto", alt=ALT)
def ex_reheat(c):
    ph.plot_frame(c, 0, 9, 0, 900, x="s", xunit=r"kJ/(kg\,K)", y="T", yunit="K", xticks=range(10),
                  yticks=[0, 100, 200, 300, 400, 500, 600, 700, 800, 900], grid=True)
    c.curve(dome(), color="muted", width=style.VECTOR)
    c.curve(boiler(), color="series1", width=style.CURVE)
    for pts in ([(S3, TH), (S3, T4)], REHEAT, [(S5, TH), (S5, TC), (S1, TC)]):     # apart, with no spikes at 4, 5
        c.curve(pts, color="series1", width=style.CURVE)
    for p, n, pos in (((S1, TC), "1", "below left"), ((S1, C["2"][2]), "2", "above left"),
                      ((S3, TH), "3", "above left"), ((S3, T4), "4", "left"), ((S5, TH), "5", "above right"),
                      ((S5, TC), "6", "below right")):
        c.point(p, r=1.6)
        c.label(p, n, pos=pos, gap=2.5)
    c.text((5.95, 690), "10 MPa", pos="left")
    c.text((7.5, 600), "2 MPa", pos="right")
