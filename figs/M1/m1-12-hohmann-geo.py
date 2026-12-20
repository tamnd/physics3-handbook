"""M1, Chapter 12, fig:hohmann-geo. The Hohmann transfer of ex:hohmann-geo, to scale: from a circular orbit 300 km up
(r_1 = 6678 km) to the geostationary orbit (r_2 = 42164 km), with GM = 3.986e14 m^3/s^2.

The program sims/M1/hohmann integrates the flight by velocity Verlet: one turn of the low orbit, the first burn
Delta v_1 = 2.426 km/s at the perigee, the half ellipse of the transfer (a_t = 24421 km, 18990 s = 5.3 h), the second
burn Delta v_2 = 1.467 km/s at the apogee, and one turn of the geostationary orbit. The figure draws the path of the
program, the Earth to scale (radius 6378 km), and the two burns as arrows of length 5000 km for each km/s. It reads
sims/M1/hohmann/out and checks the burns, the time and the apogee against the numbers of the example.
"""

import json
import os

import numpy as np
from _m1_12 import R_E

from phb.figlib import HALF, figure, style, tint
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "hohmann", "out")
EARTH = R_E / 1e3        # km, IAU 2015
SCALE = 5000.0          # km of arrow for each km/s of burn

ALT = ("The Earth to scale at the centre, with a circle close outside it for the low orbit 300 km up and a large "
       "circle, more than six times as wide, for the geostationary orbit. A half ellipse in colour goes from the "
       "right side of the low orbit, over the top, to the left side of the large circle. An arrow along the orbit "
       "at the start of the half ellipse is the first burn, Delta v_1, and a shorter arrow at its end is the second "
       "burn, Delta v_2.")


@figure("m1-12-hohmann-geo", size=(HALF, 2.6), alt=ALT)
def hohmann_geo(c):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert run["r1"] == 6678e3 and run["r2"] == 42164e3 and run["gm"] == 3.986e14
    dv1, dv2 = run["dv1"] / 1e3, run["dv2"] / 1e3                         # km/s
    assert round(dv1, 3) == 2.426 and round(dv2, 3) == 1.467 and round(dv1 + dv2, 3) == 3.893
    assert round(run["t"]) == 18990 and abs(run["sim_t"] - run["t"]) < 0.01     # the example and the integration
    assert abs(run["sim_ra"] - run["r2"]) < 10 and abs(run["sim_dv2"] - run["dv2"]) < 1e-3
    r1, r2 = run["r1"] / 1e3, run["r2"] / 1e3

    path = ph.read_table(os.path.join(OUT, "path.csv"))
    phase, xy = path["phase"], np.stack([path["x"], path["y"]], axis=1)

    c.circle((0, 0), EARTH, color="muted", width=style.CTRL, fill=tint("muted", 0.8))
    c.path(xy[phase == 1], color="ink", width=style.CTRL, closed=True)
    c.path(xy[phase == 3], color="ink", width=style.CTRL, closed=True)
    c.path(xy[phase == 2], color="accent", width=style.CURVE)
    c.segment((0, 0), (r2 * 0.7071, -r2 * 0.7071), color="muted", width=style.CONSTR, dash="dashed")
    c.label((r2 * 0.3536, -r2 * 0.3536), "r_2", pos="above right", color="muted")
    c.arrow((r1, 0), (r1, SCALE * dv1), color="accent", label=r"\Delta v_1", pos="right")
    c.arrow((-r2, 0), (-r2, -SCALE * dv2), color="accent", label=r"\Delta v_2", pos="left")
    c.point((r1, 0), r=1.6)
    c.point((-r2, 0), r=1.6)

