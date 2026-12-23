"""A1, Chapter 12, fig:bbg-horn. A line drawing of the horn-reflector antenna at Holmdel, New Jersey, with which
Penzias and Wilson found the cosmic microwave background in 1964 (penzias1965: "the 20-foot horn-reflector"), seen
from the side, to scale, in feet. The sizes are those of Crawford, Hogg and Hunt (crawford1961, Section II): "The
antenna is about 50 feet in length, the radiating aperture is approximately 20 by 20 feet", "the axis of the horn
horizontal", "The horn flares at an angle of 28°", "The elevation wheel, 30 feet in diameter", and the receiver in
the cab at the apex of the horn.

The shape is computed: a square horn with its apex at the origin, flaring by 14 degrees on each side of its
horizontal axis, ends on a reflector that is a piece of a paraboloid with its focus at the apex and its axis
vertical, y = x^2 / (4 F) - F with F = 20 ft. The rays from the apex at -14 and +14 degrees meet it at
r = 2 F / (1 -+ sin 14 deg), and go up from there: the projected aperture is 19.9 ft wide and the far end of the
reflector is 51.2 ft from the apex (checked below against "approximately 20" and "about 50" feet). The upper wall of
the horn stops above the near edge of the reflector, where the aperture opens. The base frame, the rollers and the
turntable are drawn in outline; the person is 6 ft (1.8 m) tall.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

F = 20.0                                   # ft, the focal length of the reflector
HALF = math.radians(14.0)                  # half of the flare angle of 28 degrees


def hit(theta: float) -> np.ndarray:
    """Where the ray from the apex at the angle theta meets the paraboloid y = x^2 / (4F) - F."""
    r = 2 * F / (1 - math.sin(theta))
    return np.array([r * math.cos(theta), r * math.sin(theta)])


L, U = hit(-HALF), hit(HALF)               # the near (low) and far (high) edges of the reflector
W = np.array([L[0], L[0] * math.tan(HALF)])   # the end of the upper wall, straight above L
WIDTH, LENGTH = U[0] - L[0], U[0]
assert abs(WIDTH - 20) < 0.5 and abs(LENGTH - 50) < 2, (WIDTH, LENGTH)
assert abs(L[1] - (L[0] ** 2 / (4 * F) - F)) < 1e-9 and abs(U[1] - (U[0] ** 2 / (4 * F) - F)) < 1e-9
FT = 0.3048
assert abs(WIDTH * FT - 6.1) < 0.1 and abs(50 * FT - 15.2) < 0.1

WX = 22.0                                  # ft, where the elevation wheel sits along the axis
GROUND = -19.0

ALT = ("A side view, to scale, of the horn antenna at Holmdel. A long square horn lies on its side, its narrow end at "
       "the left going into a small cab that holds the receiver. The horn widens to the right and ends in a curved "
       "reflector that turns the radio waves straight up, out of an opening 6 metres across on the top of the "
       "right end. A large wheel stands upright around the middle of the horn and rests on rollers on a steel "
       "frame, which sits on a turntable on the ground. The antenna is about 15 metres long. A person 1.8 metres "
       "tall stands by the cab for scale. Arrows above the opening point to the sky.")


@figure("a1-12-horn", size=(WIDE + 0.3, 3.05), alt=ALT)
def horn(c):
    xs = np.linspace(L[0], U[0], 40)
    refl = [np.array([x, x * x / (4 * F) - F]) for x in xs]
    body = [np.array([0.0, 0.0]), L] + refl + [U, W]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=tint("muted", 0.85))
    c.path([W, U], color="ink", width=style.CONSTR, dash="dashed")
    c.path([(0, 0), (L[0] + 3, 0)], color="muted", width=style.CONSTR, dash="dashdotted")
    # the elevation wheel, seen edge on, and its rollers on the base frame
    c.polygon([(WX - 0.6, -15), (WX + 0.6, -15), (WX + 0.6, 15), (WX - 0.6, 15)], color="ink",
              fill=tint("muted", 0.55), width=style.VECTOR)
    for dx in (-2.2, 2.2):
        c.circle((WX + dx, -16.1), 1.1, color="ink", width=style.CONSTR)
    # the cab at the apex
    c.polygon([(-9, -5), (0.5, -5), (0.5, 5), (-9, 5)], color="ink", fill="white", width=style.VECTOR)
    # the triangular base frame on the turntable
    frame = [(-7, GROUND + 1), (WX + 6, GROUND + 1), (WX + 3.3, -16.1), (WX - 3.3, -16.1), (-1, -5),
             (-7, GROUND + 1)]
    c.path(frame, color="ink", width=style.CONSTR)
    c.path([(-1, -5), (-1, GROUND + 1)], color="ink", width=style.CONSTR)
    c.path([(-1, GROUND + 1), (WX - 3.3, -16.1)], color="ink", width=style.CONSTR)
    c.polygon([(-9, GROUND), (WX + 8, GROUND), (WX + 8, GROUND + 1), (-9, GROUND + 1)], color="ink",
              fill=tint("muted", 0.7), width=style.CONSTR)
    c.path([(-14, GROUND), (60, GROUND)], color="ink", width=style.AXIS)
    ph.person(c, (-12, GROUND), h=6.0)
    # the beam and the sizes
    for x in np.linspace(L[0] + 3, U[0] - 3, 4):
        c.arrow((x, 14.5), (x, 21.0), color="muted", width=style.CONSTR)
    c.path([(L[0], 23.0), (U[0], 23.0)], color="ink", width=style.CONSTR, arrow="<->")
    c.label(((L[0] + U[0]) / 2, 23.0), r"6\ \mathrm{m}", pos="above", size="footnotesize")
    c.path([(0, GROUND - 3.0), (U[0], GROUND - 3.0)], color="ink", width=style.CONSTR, arrow="<->")
    c.path([(0, GROUND - 1.8), (0, GROUND - 4.2)], color="muted", width=style.CONSTR)
    c.path([(U[0], U[1]), (U[0], GROUND - 4.2)], color="muted", width=style.CONSTR, dash="dotted")
    c.text((U[0] / 2, GROUND - 3.0), "about 15 m", pos="below", size="footnotesize")
    r = hit(math.radians(-6.0))
    c.segment(r, (43.0, -10.0), color="muted", width=style.CONSTR)
    c.text((43.0, -10.0), "reflector", pos="below", size="footnotesize")
    c.text((12, 6.5), "horn", pos="center", size="footnotesize")
    c.segment((WX - 0.6, 11), (17.5, 13.5), color="muted", width=style.CONSTR)
    c.text((17.3, 13.5), "wheel", pos="left", size="footnotesize")
    c.text((-4.3, 5), "cab with the receiver", pos="above", size="footnotesize")
    c.text((W[0] - 1, 18.0), "to the sky", pos="left", size="footnotesize")
