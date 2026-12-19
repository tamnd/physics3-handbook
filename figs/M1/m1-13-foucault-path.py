"""M1, Chapter 13, fig:foucault-path. The swing of a Foucault pendulum, seen from above in the frame of the ground.

The program sims/M1/foucault integrates the small swings of the pendulum of the Pantheon in Paris (L = 67 m,
g = 9.81 m/s^2, period 16.42 s, latitude 48.85 degrees) by RK4, with the Coriolis force of the vertical part
Omega sin(phi) of the rotation of the Earth (Omega = 2 pi / 86164.1 s, sidereal). The bob is let go from rest 3 m
east of the centre. (a) The path over 8 periods (16 swings, 131 s), with the rotation of the Earth made 200 times
larger, so that the plane turns 10.3 degrees in each period and the path shows: a rosette with a cusp at each
turning point, where the bob stops. With the true rotation the plane turns only 0.05 degrees in each period. (b) The
angle of the plane of the swing over 24 h with the true rotation: the dots from the integration lie on the line
11.33 degrees per hour of Paris, between the pole (15.04 degrees per hour) and the equator (0). The figure reads
sims/M1/foucault/out and checks the rates.
"""

import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "foucault", "out")

ALT = ("Two panels. Left: the path of the bob seen from above over 8 periods, with the rotation of the Earth made 200 "
       "times larger. The bob swings through the centre and back, and each swing is turned a little clockwise from "
       "the one before, so the path is a star of thin petals with a sharp point at each end, inside a circle of "
       "radius 3 m. Right: the angle of the plane of the swing against the time over 24 hours. A dashed line for "
       "the pole rises to 361 degrees, the dots for Paris lie on a line that rises to 272 degrees, and the line for "
       "the equator stays at zero.")


@figure("m1-13-foucault-path", size=(FULL, 2.6), panels=2, ratios=(1, 1.25), aspect="auto", share=False, alt=ALT)
def foucault_path(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert run["length"] == 67 and run["lat"] == 48.85 and run["amp"] == 3 and run["factor"] == 200
    assert round(run["period"], 2) == 16.42 and round(run["rate"], 2) == 11.33 and round(run["pole"], 2) == 15.04
    assert abs(run["sim_rate"] - run["rate"]) < 1e-5 and run["max_angle"] < 1e-3 and run["max_speed"] < 1e-3
    amp, rate, pole = run["amp"], run["rate"], run["pole"]

    # (a) the path, with the rotation 200 times larger
    path = ph.read_table(os.path.join(OUT, "path.csv"))
    a.aspect = "equal"
    a.circle((0, 0), amp, color="muted", width=style.CONSTR, dash="dashed")
    a.curve(np.stack([path["x"], path["y"]], axis=1), color="ink", width=style.CTRL)
    a.point((amp, 0), r=1.8, color="accent")
    a.arrow((-amp - 0.2, -amp + 0.2), (-amp + 0.6, -amp + 0.2), width=style.CTRL)
    a.arrow((-amp - 0.2, -amp + 0.2), (-amp - 0.2, -amp + 1.0), width=style.CTRL)
    a.label((-amp + 0.6, -amp + 0.2), "E", pos="right", math=False, size="footnotesize")
    a.label((-amp - 0.2, -amp + 1.0), "N", pos="above", math=False, size="footnotesize")
    a.caption = "8 periods, the rotation 200 times larger"

    # (b) the angle of the plane over 24 hours
    turn = ph.read_table(os.path.join(OUT, "turn.csv"))
    t, ang = turn["t_h"], turn["angle_deg"]
    assert np.max(np.abs(ang - rate * t)) < 1e-3
    ph.plot_frame(b, 0, 24, 0, 380, x="t", xunit="h", y=r"\alpha", yunit=r"^\circ", xticks=[0, 6, 12, 18, 24],
                  yticks=[0, 90, 180, 270, 360])
    b.path([(0, 0), (24, 24 * pole)], color="muted", dash="dashed", width=style.CTRL)
    b.path([(0, 0), (24, 24 * rate)], color="ink", width=style.CTRL)
    b.path([(0, 0), (24, 0)], color="muted", dash="dashed", width=style.CTRL)
    for x, y in zip(t[::4], ang[::4], strict=True):
        b.point((x, y), r=1.4, color="accent")
    b.label((16, 16 * pole), "pole", pos="above left", math=False, size="footnotesize", color="muted")
    b.label((18, 18 * rate), "Paris", pos="below right", math=False, size="footnotesize")
    b.label((20, 0), "equator", pos="above", math=False, size="footnotesize", color="muted")
    b.caption = "the turn of the plane of the swing"
    assert math.isclose(24 * rate, 271.8, abs_tol=0.05)
