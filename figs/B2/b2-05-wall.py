"""B2, Chapter 5, fig:bld-wall, Section 3. The temperature through the wall of ex:bld-brick-wall, from the street at
35 °C to the room at 27 °C, against the distance from the inner face. The wall is 15 mm of cement plaster, 220 mm of
solid brick and 15 mm of plaster, with conductivities 0.93 and 0.81 W/(m K) (refs/bxd2017, p. 22), and surface
resistances 0.04 outside and 0.13 inside (refs/iso1996); the second wall adds 50 mm of expanded polystyrene, 0.04
W/(m K), outside. The steps at the faces are the surface resistances. The flux falls from 16.9 to 4.6 W/m^2 and the
inner face from 29.2 °C to 27.6 °C (profile() of _b2_05.py, which asserts these numbers)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import profile, wall  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

XL, XR = -360, 60


def line(foam):
    """The points of the profile, in mm from the inner face, with the air at each end."""
    layers = wall(foam=foam)
    q, temps = profile(layers)
    x = -1000 * sum(d for d, _ in layers)
    pts = [(XL, 35.0), (x, 35.0), (x, temps[0])]
    for (d, _), t in zip(layers, temps[1:]):
        x += 1000 * d
        pts.append((x, t))
    return q, pts + [(0, 27.0), (XR, 27.0)]


Q0, BARE = line(0.0)
Q1, FOAM = line(0.05)
assert round(Q0, 1) == 16.9 and round(Q1, 1) == 4.6 and round(BARE[-3][1], 1) == 29.2 and round(FOAM[-3][1], 1) == 27.6

ALT = ("A graph of temperature, from 26 to 36 °C, against the distance from the inner face of a wall, from -360 to "
       "60 mm. Shaded bands mark the foam, from -300 to -250 mm, and the brick between two thin layers of plaster, "
       "from -250 to 0 mm. The line for the bare wall is level at 35 °C in the street, drops a little at the outer "
       "face, falls steeply across the brick to 29.2 °C at the inner face and steps down to 27 °C in the room. The "
       "dashed line for the wall with foam falls mostly across the foam, to 29 °C, then gently across the brick to "
       "27.6 °C at the inner face.")


@figure("b2-05-wall", size=(4.55, 3.0), aspect="auto", alt=ALT)
def wall_fig(c):
    ph.plot_frame(c, XL, XR, 26, 36, x="x", xunit="mm", y="t", yunit="°C", xticks=[-300, -200, -100, 0],
                  yticks=[26, 28, 30, 32, 34, 36], grid=False)
    for x0, x1, col, k in ((-300, -250, "series3", 0.75), (-250, -235, "muted", 0.7), (-235, -15, "series2", 0.8),
                           (-15, 0, "muted", 0.7)):
        c.region([(x0, 26), (x1, 26), (x1, 36), (x0, 36)], color=col, k=k)
    c.text((-275, 26.2), "foam", pos="above")
    c.text((-125, 26.2), "brick", pos="above")
    c.text((-340, 35.0), "street", pos="above right")
    c.text((XR, 27.0), "room", pos="below left")
    c.curve(BARE, color="series1", width=style.CURVE)
    c.curve(FOAM, color="series5", width=style.CURVE, dash="dashed")
    c.text((-150, 32.6), "bare wall", pos="above right", color="series1")
    c.text((-150, 28.75), "with foam", pos="above right", color="series5")
    c.label((0, BARE[-3][1]), r"29.2", pos="right", gap=3)
    c.label((0, FOAM[-3][1]), r"27.6", pos="right", gap=3)
