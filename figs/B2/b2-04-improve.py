"""B2, Chapter 4, fig:pwp-improve, Section 2. The efficiency of the ideal Rankine cycle (cycle() of _b2_04.py)
against the temperature of the steam, for a boiler at 10 MPa (from 350 °C) and at 25 MPa (from 450 °C), with the
condenser at 10 kPa, at the rows of the isobars up to 675 °C. The dashed curve is the Carnot limit 1 - 318.96 K/T.
The dots are the net efficiencies of the NETL designs B11A, 566 °C and 0.386, and B12A, 593 °C and 0.403
(tbl:pwp-plants, refs/netl2019). The asserts check tbl:pwp-improve and ex:pwp-rankine."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import ISO, K0, cycle  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert round(cycle("10", 773.15)["eta"], 3) == 0.402 and round(cycle("10", 873.15)["eta"], 3) == 0.417
assert round(cycle("25", 873.15)["eta"], 3) == 0.444
assert [round(cycle(p, 873.15)["x4"], 3) for p in ("10", "25")] == [0.834, 0.762]
assert round(cycle("10", 773.15, "0.005")["eta"], 3) == 0.419
TC = cycle()["1"][2]


def curve(p, t0):
    return [(t - K0, cycle(p, t)["eta"]) for t, h, s, ph_ in ISO[p] if t - K0 >= t0 - 1e-6 and ph_ != "liquid"]


ALT = ("A graph of efficiency, from 0.3 to 0.7, against the temperature of the steam in degrees Celsius, from 350 "
       "to 700. A dashed curve, Carnot, rises from about 0.49 to about 0.66. Below it two solid curves rise gently: "
       "the curve for 10 megapascals from about 0.38 at 350 °C to about 0.43 at 675 °C, and the curve for 25 "
       "megapascals 0.02 to 0.03 higher, from 450 °C. Two dots at 566 °C and 593 °C, near 0.39 and 0.40, lie just "
       "below the 10 megapascal curve.")


@figure("b2-04-improve", size=(4.5, 3.0), aspect="auto", alt=ALT)
def improve(c):
    ph.plot_frame(c, 350, 700, 0.3, 0.7, x="t", xunit="°C", y=r"\eta", xticks=[350, 400, 450, 500, 550, 600, 650, 700],
                  yticks=[0.3, 0.4, 0.5, 0.6, 0.7], grid=False)
    ts = [350 + 2.5 * k for k in range(141)]
    c.curve([(t, 1 - TC / (t + K0)) for t in ts], color="muted", width=style.VECTOR, dash="dashed")
    c.text((600, 1 - TC / (600 + K0) + 0.012), "Carnot", pos="above left")
    a, b = curve("10", 350), curve("25", 450)
    c.curve(a, color="series1", width=style.CURVE)
    c.curve(b, color="series2", width=style.CURVE)
    c.text((a[-1][0], a[-1][1]), "10 MPa", pos="below left")
    c.text((b[-1][0], b[-1][1]), "25 MPa", pos="above left")
    for t, eta in ((566, 0.386), (593, 0.403)):
        c.point((t, eta), color="ink")
    c.text((580, 0.38), "designs of 2019", pos="below")
