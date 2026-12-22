"""A1, Chapter 2, fig:ems-umbra. The umbra and the penumbra of a sphere of radius R at the distance d from the Sun
of radius R_sun, not to scale: the outer common tangents bound the umbra, a cone of length L, and the tangents that
cross between the two bodies bound the penumbra. At the distance x behind the sphere the umbra has the radius r_u
and the penumbra the radius r_p.

The drawing uses R_sun = 1, R = 0.42 and d = 3.4 and finds the tangent lines exactly: the outer ones pass through
the tip of the umbra at L = d R/(R_sun - R) behind the centre of the sphere (@eq:ems-umbra-length), the inner ones
cross the axis d R/(R_sun + R) in front of it. The program also checks the numbers of the text for the Earth and
the Moon with @eq:ems-umbra-length and @eq:ems-shadow-radii: an umbra of the Earth 1.383e6 km long, the radii
4600 km and 8175 km at 384400 km, 2.65 times the width of the Moon, and an umbra of the Moon 373600 km long with the
Sun at 1.4921e8 km.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

# the numbers of the text
R_EARTH, D_SUN = 6371.0, 1.49598e8
assert round(k.umbra_length(D_SUN, R_EARTH) / 1e3) == 1383
RU, RP = k.shadow_radii(k.D_MOON, D_SUN, R_EARTH)
assert round(R_EARTH - RU) == 1771 and round(RU, -1) == 4600 and round(RP) == 8175
assert round(RU / k.R_M, 2) == 2.65
assert round(k.umbra_length(1.4921e8, k.R_M), -2) == 373600

# the drawing
RS, R, D = 1.0, 0.42, 3.4
L = D * R / (RS - R)                   # the tip of the umbra, behind the centre of the sphere
XI = D - D * R / (RS + R)              # where the inner tangents cross the axis
X = 1.15                               # the place behind the sphere where r_u and r_p are drawn
XEND = D + 3.2                         # where the drawing of the penumbra ends


def outer_tangent(sign: float) -> tuple[np.ndarray, np.ndarray]:
    """The points where the outer tangent on the side `sign` (+1 above the axis) touches the Sun and the sphere."""
    tip = D + L
    a, b = math.acos(RS / tip), math.acos(R / L)
    return RS * np.array([math.cos(a), sign * math.sin(a)]), np.array([D + R * math.cos(b), sign * R * math.sin(b)])


def inner_tangent(sign: float) -> tuple[np.ndarray, np.ndarray]:
    """The points where the inner tangent that touches the Sun on the side `sign` touches the Sun and the sphere
    (on the other side)."""
    a, b = math.acos(RS / XI), math.acos(R / (D - XI))
    return RS * np.array([math.cos(a), sign * math.sin(a)]), np.array([D - R * math.cos(b), -sign * R * math.sin(b)])


def height(p, q, x: float) -> float:
    """The height of the line pq at the abscissa x."""
    return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])


# the tangents touch both circles: the radius to each point is at right angles to the line
for sign in (1, -1):
    for p, q in (outer_tangent(sign), inner_tangent(sign)):
        assert abs(np.dot(p, q - p)) < 1e-9 and abs(np.dot(q - (D, 0), q - p)) < 1e-9
    assert abs(height(*outer_tangent(sign), D + L)) < 1e-9 and abs(height(*inner_tangent(sign), XI)) < 1e-9

ALT = ("A diagram, not to scale, of the Sun on the left, a large disc of radius R sun, and a smaller sphere of "
       "radius R on the right at the distance d. The two outer lines that touch both bodies on the same side meet "
       "on the axis behind the sphere at the tip of the umbra, a dark cone of length L that narrows to a point. The "
       "two lines that cross on the axis between the bodies bound the penumbra, a light grey cone that widens "
       "behind the sphere around the umbra. At the distance x behind the sphere the radius of the umbra r u and "
       "the radius of the penumbra r p are marked.")


@figure("a1-02-umbra", size=(FULL, 2.1), alt=ALT)
def umbra(c):
    up_s, up = outer_tangent(1)
    dn_s, dn = outer_tangent(-1)
    tip = np.array([D + L, 0.0])
    pu_s, pu = inner_tangent(-1)          # touches the Sun below and the sphere above: the upper edge
    pd_s, pd = inner_tangent(1)
    end_u = np.array([XEND, height(pu_s, pu, XEND)])
    end_d = np.array([XEND, height(pd_s, pd, XEND)])
    c.path([pu, end_u, end_d, pd], color=None, closed=True, fill=tint("muted", 0.82), layer=1)
    c.path([up, tip, dn], color=None, closed=True, fill=tint("muted", 0.4), layer=1)
    c.path([(-RS - 0.1, 0), (XEND + 0.1, 0)], color="muted", width=style.CONSTR, dash="dash dot")
    for p, q in ((up_s, tip), (dn_s, tip)):
        c.path([p, q], color="ink", width=style.CTRL)
    for p, q in ((pu_s, end_u), (pd_s, end_d)):
        c.path([p, q], color="ink", width=style.CTRL, dash="dashed")
    k.sun(c, (0.0, 0.0), r=RS, rays=16, ray=0.1)
    c.text((0.0, RS + 0.16), "Sun", pos="above", gap=1)
    c.circle((D, 0.0), R, color="ink", width=style.VECTOR, fill="white")
    night = [(D + R * math.cos(t), R * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 40)]
    c.path(night, color=None, closed=True, fill=tint("muted", 0.55))
    c.circle((D, 0.0), R, color="ink", width=style.VECTOR)
    c.point((D, 0.0), r=1.2)
    c.point((0.0, 0.0), r=1.2, color="white")
    # the radii
    ph.dimension(c, (-RS - 0.18, 0.0), (-RS - 0.18, RS), r"R_\odot", offset=0.0)
    c.path([(-RS - 0.28, 0), (-RS - 0.08, 0)], color="muted", width=style.CONSTR)
    c.path([(-RS - 0.28, RS), (-0.08, RS)], color="muted", width=style.CONSTR)
    c.segment((D, 0.0), (D - R * math.sin(math.radians(25)), R * math.cos(math.radians(25))), color="ink",
              width=style.CTRL)
    c.label((D - 0.5 * R * math.sin(math.radians(25)), 0.5 * R * math.cos(math.radians(25))), "R", pos="left",
            gap=1.5)
    # the distances along the axis
    ph.dimension(c, (0.0, 0.0), (D, 0.0), "d", offset=-1.22)
    ph.dimension(c, (D, 0.0), (D + L, 0.0), "L", offset=-0.72)
    ph.dimension(c, (D, 0.0), (D + X, 0.0), "x", offset=-0.36, ext=False)
    xs = D + X
    ru, rp = height(up, tip, xs), height(pu_s, pu, xs)
    c.path([(xs, -0.45), (xs, rp)], color="ink", width=style.CONSTR)
    c.path([(xs, 0.0), (xs, ru)], color="ink", width=style.VECTOR, arrow="->")
    c.path([(xs + 0.07, 0.0), (xs + 0.07, rp)], color="ink", width=style.VECTOR, arrow="->")
    c.label((xs, 0.55 * ru), "r_u", pos="left", gap=2, halo=True)
    c.label((xs + 0.07, 0.8 * rp), "r_p", pos="right", gap=2, halo=True)
    xm = D + 0.68 * L                      # a short leader from the dark cone to its name in the penumbra
    c.segment((xm, 0.05), (xm + 0.22, 0.3), color="ink", width=style.CONSTR)
    c.text((xm + 0.22, 0.3), "umbra", pos="above right", gap=1)
    c.text((XEND - 0.15, 0.6 * end_u[1]), "penumbra", pos="left")
    k.not_to_scale(c, (2.3, -0.95))
