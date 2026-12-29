"""B2, Chapter 4, fig:pwp-ts, Section 2. The ideal Rankine cycle of ex:pwp-rankine on a temperature-entropy diagram,
with the dome of water behind it. The temperature axis starts at 0 K, as in T1, so that the area under a path is the
heat. The states come from cycle() of _b2_04.py: 1 and 2 at s = 0.6492 kJ/(kg K), 3 at 10 MPa and 500 °C, 4 at
10 kPa inside the dome (tbl:pwp-states). The path from 2 to 3 follows the liquid at 10 MPa (feed.csv, then the
isobar from 398.15 K), the boiling at 584.15 K and the superheated steam. The light area inside the cycle and the
dark area under 4 to 1 together make the heat in; the dark area alone is the heat out. The dashed rectangle is the
Carnot cycle between 773.15 K and 318.96 K over the same entropy. The asserts check tbl:pwp-states and
ex:pwp-rankine."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import ISO, cycle, dome, liquid_10mpa  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

C = cycle()
assert round(C["3"][0], 2) == 3375.13 and round(C["3"][1], 4) == 6.5995 and round(C["4"][0], 2) == 2089.68
assert round(C["x4"], 4) == 0.7934 and round(C["eta"], 3) == 0.402 and round(C["Tmean"], 1) == 533.3
S1, TC = C["1"][1], C["1"][2]
S3, TH = C["3"][1], C["3"][2]


def heat_in_path():
    """The points (s, T) from state 2 to state 3 along the isobar of 10 MPa."""
    liq = [(s, t) for s, t, _ in liquid_10mpa() if s >= S1]
    hot = [(s, t) for t, h, s, _ in ISO["10"] if t >= 400 and t <= TH + 1e-6]
    return [(S1, C["2"][2])] + liq + hot


ALT = ("A temperature-entropy diagram. Temperature in kelvin runs up from 0 to 900, and entropy in kilojoules per "
       "kilogram per kelvin runs across from 0 to 9. A grey dome rises from the bottom left to a peak near 650 K and "
       "falls to the right. The cycle starts at point 1 on the left edge of the dome near 320 K. It goes up the left "
       "edge of the dome to about 584 K, straight across the dome, then curves up to point 3 at 773 K. From 3 it "
       "drops straight down to point 4 inside the dome and runs back left to 1. A dark band under the line from 4 to "
       "1 marks the heat out; a lighter area inside the cycle sits on top of it. A dashed rectangle over the same "
       "entropy reaches from 319 K up to 773 K.")


@figure("b2-04-ts", size=(4.5, 3.0), aspect="auto", alt=ALT)
def ts(c):
    ph.plot_frame(c, 0, 9, 0, 900, x="s", xunit=r"kJ/(kg\,K)", y="T", yunit="K", xticks=range(10),
                  yticks=[0, 200, 400, 600, 800], grid=False)
    up = heat_in_path()
    # the heat out, under 4 to 1, and the net work, inside the cycle
    c.region([(S1, 0), (S3, 0), (S3, TC), (S1, TC)], color="series1", k=0.55)
    c.region([(S1, TC)] + up + [(S3, TC)], color="series1", k=0.85)
    c.curve(dome(), color="muted", width=style.VECTOR)
    c.path([(S1, TC), (S3, TC), (S3, TH), (S1, TH)], color="series2", width=style.CTRL, dash="dashed",
           closed=True)
    c.curve(up, color="series1", width=style.CURVE)
    c.curve([(S3, TH), (S3, TC), (S1, TC)], color="series1", width=style.CURVE)
    for p, n, pos in (((S1, TC), "1", "below left"), ((S1, C["2"][2]), "2", "above left"),
                      ((S3, TH), "3", "above right"), ((S3, TC), "4", "below right")):
        c.point(p, r=1.6)
        c.label(p, n, pos=pos, gap=2.5)
    c.label((3.6, 160), r"q_\mathrm{out}", pos="center")
    c.text((3.6, 450), "net work", pos="center")
    c.text((2.0, 773.15), "Carnot", pos="above")
    c.text((5.95, 690), "10 MPa", pos="left")
