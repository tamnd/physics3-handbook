"""M1, Chapter 12, fig:precession. An orbit under the force F = -k/r^2 - c/r^3 does not close: the ellipse turns.

The program sims/M1/precession integrates the orbit by velocity Verlet for 12 radial periods, in the units k = 1 and
L = 1, with the eccentricity e = 0.5 and c = 0.05 L^2/m. The Binet equation gives the exact orbit
r = p / (1 + e cos(gamma theta)) with gamma = sqrt(1 - c), so the perihelion turns by 360 (1/gamma - 1) = 9.35 degrees
in each orbit. (a) The path of the 12 orbits, with the Sun at S and the 13 perihelia, from the start to the 12th.
(b) The angle of each perihelion from the integration (dots) and the line of the exact orbit. The figure reads the
output of the program, sims/M1/precession/out, and checks it against the formula.
"""

import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "precession", "out")

ALT = ("Two panels. Left: the path of a body around the Sun S over 12 orbits. Each loop is close to an ellipse, but "
       "each one is turned a little from the one before, so the path makes a rosette, and the dots of the 13 "
       "perihelia lie on an arc that turns through 112 degrees. Right: the angle of the perihelion against the "
       "number of the orbit. The dots from the simulation lie on a straight line from 0 to 112 degrees, the line of "
       "the exact orbit, which gives 9.35 degrees in each orbit.")


@figure("m1-12-precession", size=(FULL, 2.6), panels=2, ratios=(1, 1.15), aspect="auto", share=False, alt=ALT)
def precession(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    gamma, adv = run["gamma"], run["advance_deg"]
    assert run["e"] == 0.5 and run["c"] == 0.05 and run["orbits"] == 12
    assert abs(adv - 360 * (1 / gamma - 1)) < 1e-9 and abs(adv - 9.3522) < 1e-4
    assert run["max_peri"] < 1e-3 and run["max_orbit"] < 1e-5 and run["max_energy"] < 1e-6   # the tests of the sim

    path = ph.read_table(os.path.join(OUT, "path.csv"))
    peri = ph.read_table(os.path.join(OUT, "perihelia.csv"))
    n, turn = peri["n"], peri["advance_deg"]
    assert len(n) == 12 and np.max(np.abs(turn - n * adv)) < 1e-3

    # (a) the path, the Sun and the perihelia
    rp = gamma ** 2 / (1 + run["e"])
    a.aspect = "equal"
    a.curve(np.stack([path["x"], path["y"]], axis=1), color="ink", width=style.CTRL)
    angles = np.radians(np.concatenate([[0.0], turn]))
    for k, t in enumerate(angles):
        if k in (0, 12):
            a.segment((0, 0), (1.9 * math.cos(t), 1.9 * math.sin(t)), color="muted", width=style.CONSTR,
                      dash="dashed")
        a.point((rp * math.cos(t), rp * math.sin(t)), r=1.6, color="accent")
    a.arc((0, 0), 0.48, 0, math.degrees(angles[-1]), color="accent", width=style.CTRL)
    mid = angles[-1] / 2
    a.label((0.3 * math.cos(mid), 0.3 * math.sin(mid)), r"112^\circ", pos="center", color="accent")
    a.point((0, 0), r=2.4, label="S", pos="below left")
    a.caption = "12 orbits"

    # (b) the angle of the perihelion against the orbit
    ph.plot_frame(b, 0, 12, 0, 120, x="n", y=r"\Delta\theta", yunit=r"^\circ", xticks=[0, 3, 6, 9, 12],
                  yticks=[0, 30, 60, 90, 120])
    b.curve([(0, 0), (12, 12 * adv)], color="ink", width=style.CTRL)
    b.label((6, 6 * adv), r"360^\circ\,(1/\gamma - 1)\,n", pos="above left", size="footnotesize")
    for x, y in zip(n, turn, strict=True):
        b.point((x, y), r=1.6, color="accent")
    b.caption = "the turn of the perihelion"
