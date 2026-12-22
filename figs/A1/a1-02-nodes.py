"""A1, Chapter 2, fig:ems-nodes. The tilted orbit of the Moon and the eclipse seasons, seen at a slant from above the
north side of the plane of the orbit of the Earth (the ecliptic), with the Sun at the centre, not to scale.

The frame: x along the line of the nodes, toward the ascending node, z the north pole of the ecliptic. The Earth is
drawn at four places a quarter of a year apart, on a circle of radius 3.6. Around each the orbit of the Moon is a
circle of radius 1 in the plane through the line of the nodes tilted by 15 degrees, three times the true tilt of
5.145 degrees (@williams2024); the line of the nodes has the same direction at all four places. The Moon moves
counterclockwise seen from the north, as the Earth does, so it goes north of the ecliptic at the node on the +x side.
The part of each orbit north of the ecliptic is solid, the part south of it, seen through the plane, dashed.

At each place the new Moon is the point of the orbit whose direction from the Earth, seen in the ecliptic, points to
the Sun, and the full Moon the opposite point. At the places on the line of the nodes (the eclipse seasons) both lie
on the ecliptic, at the nodes. At the places a quarter of a year away they are the farthest points of the orbit
from the ecliptic, at the height sin(15 degrees) above and below it, and the new Moon passes above or below the Sun:
at the front place above, at the back place below. The new Moon is grey (its night side faces the Earth), the full
Moon white, and a dashed line drops from each new Moon at a quarter place to the line from the Earth to the Sun.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import FULL, figure, style, tint

I_TRUE = 5.145                         # the tilt of the orbit of the Moon (degrees), as in the text
assert round(I_TRUE, 1) == 5.1         # the caption
I = math.radians(15.0)                 # the tilt as drawn, enlarged
A, a = 3.6, 1.0                        # the orbit of the Earth and the orbit of the Moon, as drawn
X, Y, Z = np.eye(3)
TILTED = math.cos(I) * Y + math.sin(I) * Z          # in the plane of the orbit of the Moon, at right angles to x
RE, RMOON, RSUN = 0.16, 0.085, 0.3    # the discs on the page
# (heliocentric angle of the Earth in degrees, the words under or over it, their side)
PLACES = ((0, "eclipse season", "below"), (180, "eclipse season", "below"),
          (-90, "new Moon above the Sun", "below"), (90, "new Moon below the Sun", "above"))


def earth_at(theta: float) -> np.ndarray:
    t = math.radians(theta)
    return A * np.array([math.cos(t), math.sin(t), 0.0])


def moon_at(e: np.ndarray, u: float) -> np.ndarray:
    """The Moon on its orbit about the Earth at e, at the angle u (radians) from the ascending node."""
    return e + a * (math.cos(u) * X + math.sin(u) * TILTED)


def new_moon_u(e: np.ndarray) -> float:
    """The angle u of the new Moon: the point of the orbit whose direction in the ecliptic points to the Sun."""
    s = -e / np.linalg.norm(e)
    return math.atan2(s @ Y, s @ X)    # the direction (cos u, sin u cos I) in the ecliptic is along s


# the checks of the geometry: the new and the full Moon are on the ecliptic at the eclipse seasons, and at the
# height a sin I above (front) and below (back) it a quarter of a year away; the Moon goes north at the +x node
for theta, _, _ in PLACES:
    e = earth_at(theta)
    u = new_moon_u(e)
    new, full = moon_at(e, u), moon_at(e, u + math.pi)
    flat = (new - e) - ((new - e) @ Z) * Z
    assert np.allclose(np.cross(flat, -e), 0.0, atol=1e-12) and flat @ -e > 0     # the new Moon toward the Sun
    if theta in (0, 180):
        assert abs(new[2]) < 1e-12 and abs(full[2]) < 1e-12
    else:
        assert abs(abs(new[2]) - a * math.sin(I)) < 1e-12 and np.sign(new[2]) == (1 if theta == -90 else -1)
assert (moon_at(earth_at(0), 0.01) - moon_at(earth_at(0), 0.0))[2] > 0

ALT = ("A drawing at a slant, not to scale, of the plane of the orbit of the Earth as a pale grey ellipse, with "
       "the Sun at the centre and the Earth at four places on its orbit, a quarter of a year apart; an arrow on "
       "the orbit shows the motion. Around each Earth the orbit of the Moon is a small circle tilted to the plane, "
       "solid where it is above the plane and dashed where it is below, and a line through the Earth marks the "
       "line of the nodes, where the orbit crosses the plane; it points the same way at all four places. At the "
       "two places on the left and the right the line of the nodes points to the Sun. The new Moon, grey, and "
       "the full Moon, white, sit on the plane at the nodes: these are the eclipse seasons. At the place in front "
       "the new Moon is at the highest point of its orbit, above the line from the Earth to the Sun, and at the "
       "place at the back at the lowest point, below it.")


def orbit_pieces(c, e: np.ndarray):
    """The orbit of the Moon about the Earth at e: solid north of the ecliptic, dashed south of it."""
    u = np.linspace(0, 2 * math.pi, 241)
    north = [moon_at(e, t) for t in u[u <= math.pi + 1e-9]]
    south = [moon_at(e, t) for t in u[u >= math.pi - 1e-9]]
    c.path(south, color="muted", width=style.VECTOR, dash="dashed")
    c.path(north, color="ink", width=style.VECTOR)


@figure("a1-02-nodes", size=(FULL, 2.6), view=(-68, 24), alt=ALT)
def nodes(c):
    t = np.linspace(0, 2 * math.pi, 241)
    rim = A + 1.45 * a
    c.path([(rim * math.cos(s), rim * math.sin(s), 0.0) for s in t], color=None, closed=True,
           fill=tint("muted", 0.88), layer=1)
    c.path([(A * math.cos(s), A * math.sin(s), 0.0) for s in t], color="muted", width=style.VECTOR, closed=True)
    arc = [(A * math.cos(s), A * math.sin(s), 0.0) for s in np.radians(np.linspace(-72, -42, 20))]
    c.path(arc, color="muted", width=style.VECTOR, arrow="->")
    sun = c.P((0.0, 0.0, 0.0))
    for theta, words, pos in PLACES:
        e = earth_at(theta)
        s = -e / np.linalg.norm(e)
        # the line from the Earth to the Sun, and the line of the nodes through the Earth
        c.path([e, e + (A - 0.1) * s], color="muted", width=style.CONSTR)
        c.path([e - 1.3 * a * X, e + 1.3 * a * X], color="ink", width=style.CONSTR)
        orbit_pieces(c, e)
        for u in (0.0, math.pi):
            c.point(moon_at(e, u), r=1.6)
        un = new_moon_u(e)
        new, full = moon_at(e, un), moon_at(e, un + math.pi)
        if theta in (-90, 90):
            c.path([new, new - new[2] * Z], color="muted", width=style.CTRL, dash="dashed")
            c.path([full, full - full[2] * Z], color="muted", width=style.CTRL, dash="dashed")
        p = c.P(e)
        c.circle(p, RE, color="ink", width=style.VECTOR, fill="white")
        c.circle(c.P(new), RMOON, color="ink", width=style.VECTOR, fill=tint("muted", 0.45))
        c.circle(c.P(full), RMOON, color="ink", width=style.VECTOR, fill="white")
        off = -0.72 if pos == "below" else 0.72
        c.text(p + (0.0, off), words, pos=pos, gap=1)
    k.sun(c, sun, r=RSUN, rays=12, ray=0.12)
    c.text(sun + (0.0, -RSUN - 0.16), "Sun", pos="below", gap=1)
    e = earth_at(0)
    c.text(c.P(e + 1.3 * a * X), "line of the nodes", pos="right", gap=2)
    p = c.P(earth_at(180))
    c.path([p + (-0.09, 0.13), p + (-0.42, 0.78)], color="ink", width=style.CONSTR)
    c.text(p + (-0.42, 0.78), "Earth", pos="above", gap=1)
    k.not_to_scale(c, (sun[0] + 3.2, sun[1] - 1.9), pos="right")
