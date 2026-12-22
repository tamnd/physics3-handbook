"""A1, Chapter 2, fig:ems-umbra-on-earth. The shadow of the Moon on the Earth at the greatest eclipse of 2 August
2027, 10:07 UT: the Earth as seen from the Sun (north up), with the umbra near Luxor and the penumbra, and a box
that enlarges the umbra 5 times.

The numbers come from the Horizons run "se2027" at 10:07 UT (geocentric apparent places of the Sun and the Moon),
by the method of fig:ems-eclipse-paths: the axis of the shadow is the line through the centres of the Sun and the
Moon, met with the ellipsoid of the Earth (equatorial radius 6378.137 km, flattening 1/298.257), and the ground is
turned with the Greenwich mean sidereal time. The drawing projects along the axis onto the plane through the centre
of the Earth, so a point of the ground lies in the umbra or the penumbra when its distance from the axis is less
than r_u or r_p of @eq:ems-shadow-radii at its distance x behind the Moon. The program checks the numbers of the
text: the Moon 357384 km and the Sun 151828583 km from the centre of the Earth, the axis 0.142 radii of the Earth
from the centre, the ground point on the axis 351073 km from the Moon (within 3 km), the Moon 151471200 km from the
Sun (within 1 km), and an umbra 258 km across. At this moment the penumbra covers the south-east and the centre of Europe, the
north-east and the east of Africa and western Asia. The land is the Natural Earth outline of fig:ems-eclipse-paths,
read from its program.
"""

import ast
import math
import os

import numpy as np

import _a1_01 as k1
import _a1_02 as k
from phb.figlib import BACK, FILL, WIDE, figure, style, tint

F = 1 / 298.257                 # the flattening of the Earth
E2 = F * (2 - F)
R = k.R_EQ / 1000               # the radius of the disc in the drawing, in units of 1000 km
LUXOR = (25.69, 32.64)          # latitude, longitude in degrees


def unit_vec(ra: float, dec: float) -> np.ndarray:
    a, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])


ROW = [r for r in k.horizons("se2027") if r["date_ut"].endswith("10:07")][0]
S = unit_vec(ROW["sun_ra"], ROW["sun_dec"]) * ROW["sun_dist"] * k.AU
M = unit_vec(ROW["moon_ra"], ROW["moon_dec"]) * ROW["moon_dist"] * k.AU
U = (S - M) / np.linalg.norm(S - M)                             # the axis, from the Moon toward the Sun
D_MS = float(np.linalg.norm(S - M))
GAMMA = np.linalg.norm(M - (M @ U) * U) / k.R_EQ
EY = np.array([0.0, 0.0, 1.0]) - U[2] * U                       # north, across the line of sight
EY /= np.linalg.norm(EY)
EX = np.cross(EY, U)                                            # east on the side facing the Sun is to the right
THETA = math.radians(k1.gmst(ROW["jd_ut"]))


def ground(lat: float, lon: float) -> np.ndarray:
    """The point of the ellipsoid at a geodetic latitude and a longitude, in the frame of the sky (km)."""
    la, lo = math.radians(lat), math.radians(lon) + THETA
    n = k.R_EQ / math.sqrt(1 - E2 * math.sin(la) ** 2)
    return np.array([n * math.cos(la) * math.cos(lo), n * math.cos(la) * math.sin(lo), n * (1 - E2) * math.sin(la)])


def proj(p: np.ndarray) -> np.ndarray:
    """The point p (km) projected along the axis onto the plane of the drawing, in units of 1000 km."""
    return np.array([p @ EX, p @ EY]) / 1000


# the ground point on the axis
SC = np.array([1.0, 1.0, 1 / (1 - F)])
A_, B_, C_ = (U * SC) @ (U * SC), 2 * (M * SC) @ (U * SC), (M * SC) @ (M * SC) - k.R_EQ ** 2
X_AXIS = -(-B_ + math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)  # the distance of that point behind the Moon, km
RU_AXIS = k.shadow_radii(X_AXIS, D_MS, k.R_M)[0]
AXIS = proj(M)                                                  # where the axis meets the plane of the drawing

assert ROW["date_ut"] == "2027-Aug-02 10:07"
assert round(np.linalg.norm(M)) == 357384 and round(np.linalg.norm(S)) == 151828583
assert round(GAMMA, 3) == 0.142 and abs(X_AXIS - 351073) < 3 and abs(D_MS - 151471200) < 1
assert round(2 * RU_AXIS) == 258 and round(RU_AXIS, 1) == 129.0


def inside(lat: float, lon: float) -> tuple[bool, bool]:
    """Whether the ground at (lat, lon) is in the umbra and in the penumbra."""
    g = ground(lat, lon)
    x = (M - g) @ U
    rho = np.linalg.norm((g - M) - ((g - M) @ U) * U)
    ru, rp = k.shadow_radii(x, D_MS, k.R_M)
    return bool(rho < ru), bool(rho < rp)


assert inside(*LUXOR)[0]                                        # Luxor is in the umbra
for place in ((41.9, 12.5), (52.5, 13.4), (55.75, 37.6), (-1.3, 36.8), (35.7, 51.4), (24.9, 67.0)):
    assert inside(*place) == (False, True)                       # Rome, Berlin, Moscow, Nairobi, Tehran, Karachi
for place in ((48.86, 2.35), (40.4, -3.7), (6.5, 3.4), (-33.9, 18.4)):
    assert inside(*place) == (False, False)                      # not Paris, Madrid, Lagos or Cape Town


def outline(rad) -> np.ndarray:
    """The edge of a shadow on the ground, in the drawing: for each direction from the axis, the distance rho at
    which rho = rad(x), with x the distance behind the Moon of the ground (a sphere of radius R_EQ) there."""
    mu = M @ U
    pts = []
    for t in np.linspace(0, 2 * math.pi, 361):
        e = np.array([math.cos(t), math.sin(t)])
        lo, hi = 0.0, 6000.0
        for _ in range(50):
            rho = (lo + hi) / 2
            q = AXIS * 1000 + rho * e
            h = math.sqrt(max(k.R_EQ ** 2 - q @ q, 0.0))
            if rho < rad(mu - h):
                lo = rho
            else:
                hi = rho
        q = AXIS * 1000 + lo * e
        assert q @ q < k.R_EQ ** 2                                  # the whole shadow lies on the disc
        pts.append(q / 1000)
    return np.array(pts)


PEN = outline(lambda x: k.shadow_radii(x, D_MS, k.R_M)[1])
UMB = outline(lambda x: k.shadow_radii(x, D_MS, k.R_M)[0])
assert abs(2 * np.linalg.norm(UMB - AXIS, axis=1).mean() * 1000 - 258) < 1.5


def land() -> list[np.ndarray]:
    """The land polygons of fig:ems-eclipse-paths, (longitude, latitude) in degrees, read from its program."""
    src = open(os.path.join(k.HERE, "a1-02-eclipse-paths.py"), encoding="utf-8").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "LAND":
            text = ast.literal_eval(node.value)
            return [np.array([[int(v) / 10 for v in p.split(",")] for p in poly.split()]) for poly in text.split(";")]
    raise ValueError("no LAND in a1-02-eclipse-paths.py")


def visible_poly(poly: np.ndarray) -> np.ndarray | None:
    """A land polygon in the drawing; points on the far side are put on the edge of the disc."""
    pts, seen = [], False
    for lon, lat in poly:
        g = ground(lat, lon)
        q = proj(g)
        if g @ U > 0:
            seen = True
        else:
            q = q * R / max(np.linalg.norm(q), 1e-9)
        pts.append(q)
    return np.array(pts) if seen else None


def clip(poly: np.ndarray, x0: float, x1: float, y0: float, y1: float) -> np.ndarray:
    """The polygon clipped to the box x0..x1, y0..y1 (Sutherland and Hodgman)."""
    out = list(poly)
    for axis, val, keep in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        src, out = out, []
        for i, p in enumerate(src):
            q = src[i - 1]
            pin, qin = keep * (p[axis] - val) >= 0, keep * (q[axis] - val) >= 0
            if pin != qin:
                t = (val - q[axis]) / (p[axis] - q[axis])
                out.append(q + t * (p - q))
            if pin:
                out.append(p)
        if not out:
            break
    return np.array(out)


def graticule() -> list[np.ndarray]:
    """The visible parts of the parallels and meridians every 30 degrees, in the drawing."""
    lines = [[(lat, lon) for lon in np.arange(-180, 181, 2)] for lat in (-60, -30, 0, 30, 60)]
    lines += [[(lat, lon) for lat in np.arange(-90, 91, 2)] for lon in range(-180, 180, 30)]
    out = []
    for line in lines:
        part = []
        for lat, lon in line:
            g = ground(lat, lon)
            if g @ U > 0:
                part.append(proj(g))
            elif part:
                out.append(np.array(part))
                part = []
        if len(part) > 1:
            out.append(np.array(part))
    return [p for p in out if len(p) > 1]


HALF = 0.6                      # the half side of the window of the box, in units of 1000 km (600 km)
BOX = np.array([10.8, 0.4])     # the centre of the box in the drawing
MAG = 5.0                       # the box enlarges 5 times


def boxed(q: np.ndarray) -> np.ndarray:
    return BOX + MAG * (np.asarray(q) - AXIS)


ALT = ("The Earth as seen from the Sun on 2 August 2027 at 10:07 UT, the greatest eclipse, computed from JPL "
       "Horizons, with north up and the land in light grey. A grey round patch, the penumbra, about 3400 "
       "kilometres in radius, covers the south-east and the centre of Europe, the north-east and the east of Africa "
       "and western Asia. At its middle, near Luxor in Egypt, is the umbra, a black dot. A small square there is "
       "enlarged 5 times in a box on the right, which shows the umbra as a black disc 258 kilometres across over "
       "Luxor, with the coast of the Red Sea. The box is not to scale with the Earth.")


@figure("a1-02-umbra-on-earth", size=(WIDE, 2.75), alt=ALT)
def umbra_on_earth(c):
    sea = "white"
    c.circle((0, 0), R, color=None, fill=sea, layer=BACK)
    for line in graticule():
        c.path(line, color="light", width=style.GRID, layer=BACK)
    polys = [p for p in (visible_poly(poly) for poly in land()) if p is not None]
    for p in polys:
        c.path(p, color="muted", width=0.25, closed=True, fill=tint("muted", 0.8), layer=FILL)
    c.path(PEN, color="ink", width=0.4, closed=True, fill="ink", opacity=0.22, layer=FILL)
    c.path(UMB, color=None, closed=True, fill="ink")
    c.circle((0, 0), R, color="ink", width=style.VECTOR)
    for words, (lat, lon) in (("Europe", (52, 8)), ("Africa", (-8, 20)), ("Asia", (52, 80))):
        g = ground(lat, lon)
        assert g @ U > 0
        c.text(proj(g), words, pos="center", color="mutedtext", halo=True)
    c.text(AXIS + (0.0, -2.3), "penumbra", pos="center", halo=True)
    # the square and the box
    sq = [AXIS + (-HALF, -HALF), AXIS + (HALF, -HALF), AXIS + (HALF, HALF), AXIS + (-HALF, HALF)]
    c.path(sq, color="ink", width=0.5, closed=True)
    bx = [boxed(p) for p in sq]
    c.path([sq[2], bx[3]], color="muted", width=style.CONSTR)
    c.path([sq[1], bx[0]], color="muted", width=style.CONSTR)
    c.path(bx, color=None, closed=True, fill=sea, layer=BACK)
    x0, y0, x1, y1 = AXIS[0] - HALF, AXIS[1] - HALF, AXIS[0] + HALF, AXIS[1] + HALF
    for p in polys:
        q = clip(p, x0, x1, y0, y1)
        if len(q) > 2:
            c.path([boxed(v) for v in q], color="muted", width=0.25, closed=True, fill=tint("muted", 0.8),
                   layer=FILL)
    c.path(bx, color=None, closed=True, fill="ink", opacity=0.22, layer=FILL)
    c.path([boxed(v) for v in UMB], color=None, closed=True, fill="ink")
    c.path(bx, color="ink", width=style.VECTOR, closed=True)
    lux = boxed(proj(ground(*LUXOR)))
    c.point(lux, color="white", r=1.4)
    tag = lux + (-1.2, 1.25)
    c.segment(lux, tag, color="ink", width=0.4)
    c.text(tag, "Luxor", pos="above", gap=1.5, halo=True)
    r_box = MAG * RU_AXIS / 1000
    yd = boxed(AXIS)[1] - r_box - 0.45
    for s in (-1, 1):
        c.segment((boxed(AXIS)[0] + s * r_box, yd - 0.15), (boxed(AXIS)[0] + s * r_box, yd + 0.3), color="ink",
                  width=0.4)
    c.path([(boxed(AXIS)[0] - r_box, yd), (boxed(AXIS)[0] + r_box, yd)], color="ink", width=0.5, arrow="<->")
    c.text((boxed(AXIS)[0], yd), "258 km", pos="below", gap=2, halo=True)
    c.text(boxed(AXIS) + (0.7 * r_box, 0.7 * r_box), "umbra", pos="above right", gap=2, halo=True)
    k1.not_to_scale(c, (BOX[0], BOX[1] - MAG * HALF), pos="below")
