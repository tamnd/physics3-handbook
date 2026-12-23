"""E3, Chapter 5, part 1: the shared models, numbers and drawings of the figures of Polarization.

The conventions of the text (sec:pol-states): the wave moves along +z toward the receiver, who looks into the beam
with x to the right and y up, so the light comes out of the page toward the reader. At z = 0,
E_x = E0x cos(wt) and E_y = E0y cos(wt + delta). The tip turns clockwise, as the receiver sees it, for
0 < delta < 180 degrees (right handed light) and anticlockwise for -180 < delta < 0 (left handed).

- tip(e0x, e0y, delta, wt): the field at z = 0 (delta in degrees, wt in radians);
- sense(e0x, e0y, delta): -1 for clockwise, +1 for anticlockwise, 0 for linear light, from the sign of the cross
  product of the tip at t = 0 and a moment later (asserted for the circular states of the text);
- tilt(e0x, e0y, delta): the angle psi of the major axis from x in degrees (eq:pol-tilt);
- N_O, N_E: calcite at 589.3 nm [ghosh1999]; walk_off(theta): the angle rho between the ray and the wave vector of
  the extraordinary wave whose wave vector is at theta to the optic axis (eq:pol-walk-off); RHO = 6.23 degrees at
  45 degrees, the split 0.1092 d and the thickness 9.2 mm for a split of 1.0 mm (ex:pol-calcite-split, asserted);
- View: an orthographic camera for the figures in space, a rotation, so that a right-handed frame stays right handed
  (asserted with the determinant);
- disc(...), sheet(...): a polarizer sheet seen face on, or a disc in a plane in space, with short lines near its rim
  along its axis; stroke(...): a double arrow, the swing of E along a line.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_04 import W, mark, unit  # noqa: F401


# ---------------------------------------------------------------------------------------------- states
def tip(e0x, e0y, delta, wt):
    """The field (E_x, E_y) at z = 0 at the phase wt (radians), delta in degrees."""
    wt = np.asarray(wt, float)
    return np.stack([e0x * np.cos(wt), e0y * np.cos(wt + math.radians(delta))], axis=-1)


def sense(e0x, e0y, delta, dt=1e-3):
    """-1 if the tip turns clockwise as the receiver sees it, +1 if anticlockwise, 0 for linear light."""
    a, b = tip(e0x, e0y, delta, 0.0), tip(e0x, e0y, delta, dt)
    cr = float(a[0] * b[1] - a[1] * b[0])
    if abs(cr) < 1e-12:
        a, b = tip(e0x, e0y, delta, 1.0), tip(e0x, e0y, delta, 1.0 + dt)
        cr = float(a[0] * b[1] - a[1] * b[0])
    return 0 if abs(cr) < 1e-12 else (1 if cr > 0 else -1)


assert sense(1, 1, 90) == -1 and sense(1, 1, -90) == 1 and sense(1, 0.6, 60) == -1 and sense(1, 1, 0) == 0
assert np.allclose(tip(1, 1, 90, math.pi / 2), (0, -1))            # a quarter period later the tip is on -y


def tilt(e0x, e0y, delta):
    """The tilt psi of the major axis from x in degrees, eq:pol-tilt, on the branch of the major axis."""
    return 0.5 * math.degrees(math.atan2(2 * e0x * e0y * math.cos(math.radians(delta)), e0x ** 2 - e0y ** 2))


# ---------------------------------------------------------------------------------------------- calcite
N_O, N_E = 1.65834, 1.48613


def walk_off(theta):
    """The walk-off angle rho in degrees for the wave vector at theta degrees to the optic axis (eq:pol-walk-off)."""
    t = math.radians(theta)
    return math.degrees(math.atan((N_O / N_E) ** 2 * math.tan(t))) - theta


RHO = walk_off(45.0)
assert round((N_O / N_E) ** 2, 4) == 1.2452 and round(45 + RHO, 2) == 51.23 and round(RHO, 2) == 6.23
assert round(math.tan(math.radians(RHO)), 4) == 0.1092 and round(1.0 / math.tan(math.radians(RHO)), 1) == 9.2


# ---------------------------------------------------------------------------------------------- space
class View:
    """An orthographic camera: eye is the direction from the scene to the eye, up the direction that should look up.
    P(p) gives page coordinates and depth(p) grows toward the eye. It is a rotation, so it keeps the handedness."""

    def __init__(self, eye, up):
        e = np.asarray(eye, float)
        self.eye = e / np.linalg.norm(e)
        r = np.cross(np.asarray(up, float), self.eye)
        self.right = r / np.linalg.norm(r)
        self.up = np.cross(self.eye, self.right)
        assert abs(np.linalg.det(np.array([self.right, self.up, self.eye])) - 1) < 1e-12

    def P(self, p):
        p = np.asarray(p, float)
        return np.stack([p @ self.right, p @ self.up], axis=-1)

    def depth(self, p):
        return np.asarray(p, float) @ self.eye


# ---------------------------------------------------------------------------------------------- drawings
def _chords(axis_deg, r, n=4, lo=0.62, hi=0.9):
    """The short lines of a sheet, in its own plane: n lines along the axis near each end of the disc of radius r,
    between lo r and hi r from the centre along the axis, as pairs of 2D points (s along the axis, t across)."""
    out = []
    span = 0.3 * r
    for k in range(n):
        t = -span + 2 * span * k / (n - 1)
        for sg in (1, -1):
            out.append(((sg * lo * r, t), (sg * hi * r, t)))
    return out


def sheet(c, centre, r, axis_deg, k=0.9, n=4, width=None):
    """A polarizer seen face on: a disc of radius r about centre, a light grey tint, and short lines near its rim
    along its axis (axis_deg from x). The middle stays clear for the arrows of E."""
    from phb.figlib import style
    w = style.CTRL if width is None else width
    centre = np.asarray(centre, float)
    c.circle(centre, r, color="ink", width=style.VECTOR, fill="muted!12")
    u, v = unit(axis_deg), unit(axis_deg + 90)
    for (s0, t0), (s1, t1) in _chords(axis_deg, r, n):
        c.segment(centre + s0 * u + t0 * v, centre + s1 * u + t1 * v, color="ink", width=w)


def disc3(c, view, centre, e1, e2, r, axis_deg, n=4, fill="muted!12", width=None, lines=True):
    """A polarizer in space: the disc of radius r about centre in the plane of the unit vectors e1 and e2, drawn
    through the view, with short lines along its axis at axis_deg from e1 toward e2."""
    from phb.figlib import style
    w = style.CTRL if width is None else width
    centre, e1, e2 = (np.asarray(z, float) for z in (centre, e1, e2))
    ts = np.linspace(0, 2 * math.pi, 145)
    rim = view.P(centre + r * (np.cos(ts)[:, None] * e1 + np.sin(ts)[:, None] * e2))
    c.path(rim, color="ink", width=style.VECTOR, closed=True, fill=fill)
    if lines:
        a = math.radians(axis_deg)
        u = math.cos(a) * e1 + math.sin(a) * e2
        v = -math.sin(a) * e1 + math.cos(a) * e2
        for (s0, t0), (s1, t1) in _chords(axis_deg, r, n):
            c.segment(view.P(centre + s0 * u + t0 * v), view.P(centre + s1 * u + t1 * v), color="ink", width=w)


def stroke(c, p, d, color="accent", width=None):
    """The swing of E along a line: a double arrow from p - d to p + d."""
    from phb.figlib import style
    p, d = np.asarray(p, float), np.asarray(d, float)
    c.arrow(p - d, p + d, color=color, width=style.VECTOR if width is None else width, both=True)


def out_of_page(c, p, r=0.09, color="ink"):
    """The mark of a direction out of the page: a circle with a dot, radius r in drawing units."""
    from phb.figlib import style
    c.circle(p, r, color=color, width=style.AXIS, fill="white")
    c.point(p, r=1.1, color=color)
