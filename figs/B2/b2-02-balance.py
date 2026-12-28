"""B2, Chapter 2, fig:ebl-balance, Section 3 (balance). The balance of a planet as two curves against its emission
temperature: the absorbed sunlight S0(1 - alpha)/4 with S0 = 1361 W/m^2 and alpha = 0.291, a level line at 241.3
W/m^2, and the output sigma T^4. They cross at T_e = 255.4 K. Below that temperature the planet takes in more than it
sends out and warms; above it, it cools."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import S0, SIGMA, t_emission  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALPHA = 0.291
IN = S0 * (1 - ALPHA) / 4
TE = t_emission(S0, ALPHA)
assert round(IN, 1) == 241.2 and round(TE, 1) == 255.4

ALT = ("A graph of the flux in watts per square metre, from 0 to 500, against the temperature from 150 to 310 "
       "kelvin. A level line at 241 is labelled absorbed sunlight. A rising curve, labelled sigma T to the "
       "fourth, starts near 29 at 150 K and reaches about 524 at 310 K. They cross at a dot labelled T sub e "
       "equals 255 K. Short arrows on the temperature axis point right below the crossing and left above it.")


@figure("b2-02-balance", size=(4.4, 2.6), aspect="auto", alt=ALT)
def balance(c):
    ph.plot_frame(c, 150, 310, 0, 550, x="T", y="F", xunit="K", yunit="W/m^2",
                  xticks=[150, 175, 200, 225, 250, 275, 300], yticks=[0, 100, 200, 300, 400, 500], grid=False)
    c.segment((150, IN), (310, IN), color="series2", width=1.6)
    c.curve([(t, SIGMA * t ** 4) for t in range(150, 311)], color="series1", width=1.6)
    c.text((160, IN + 12), "absorbed sunlight", pos="above right", color="series2")
    c.label((292, SIGMA * 292 ** 4), "\\sigma T^4", pos="left", color="series1")
    c.segment((TE, 0), (TE, IN), color="ink", dash="dashed", width=0.5)
    c.point((TE, IN), "T_\\mathrm{e} = 255\\ \\mathrm{K}", pos="below right")
    c.arrow((205, 25), (235, 25), color="ink", width=0.8)
    c.arrow((305, 25), (275, 25), color="ink", width=0.8)
    c.text((220, 40), "warms", pos="above")
    c.text((290, 40), "cools", pos="above")
