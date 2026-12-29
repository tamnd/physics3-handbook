"""M3, Chapter 7: the numbers and drawing helpers shared by the figures of Rigid bodies.

The phone of F4 as a uniform box (171 g, 147.6 mm by 71.6 mm by 7.8 mm) and its tensor about a corner of the face
(ex:rgd-phone-corner); the book of ex:rgd-book (0.80 kg, 24 cm by 17 cm by 3.0 cm) and the planes of the curves that
cross on its energy ellipsoid; the free spin of the phone from Euler's equations, solved by RK4, for the toss of the
opening; for part 2, many free spins at once, the growth rate about the middle axis and the sums of the lab; and the
faces of a box drawn in space through the camera of a canvas."""

import math

import numpy as np

from phb.figlib import style, tint

# the phone of F4: axis 1 along the long edge, 2 along the short edge, 3 across the screen
PM, PA, PB, PC = 0.171, 0.1476, 0.0716, 0.0078
I1, I2, I3 = PM * (PB**2 + PC**2) / 12, PM * (PA**2 + PC**2) / 12, PM * (PA**2 + PB**2) / 12
assert (round(I1, 7), round(I2, 6), round(I3, 6)) == (7.39e-5, 3.11e-4, 3.84e-4)

# ex:rgd-phone-corner: the tensor about a corner of the face, the point at d = (a/2, b/2, 0) from the centre
_d = np.array([PA / 2, PB / 2, 0.0])
CORNER = np.diag([I1, I2, I3]) + PM * (_d @ _d * np.eye(3) - np.outer(_d, _d))
assert (round(CORNER[0, 0], 6), round(CORNER[1, 1], 6), round(CORNER[0, 1], 6), round(CORNER[2, 2], 6)) == \
    (2.93e-4, 1.243e-3, -4.52e-4, 1.534e-3)
_w, _v = np.linalg.eigh(CORNER[:2, :2])
CI1, CI2 = _w
CANG = math.degrees(math.atan2(abs(_v[1, 0]), abs(_v[0, 0])))     # the axis of least moment from the long edge
DIAG = math.degrees(math.atan2(PB, PA))
assert (round(CI1, 7), round(CI2, 6), round(CANG, 1), round(DIAG, 1)) == (1.125e-4, 1.423e-3, 21.8, 25.9)
assert _v[0, 0] * _v[1, 0] > 0      # the axis leans from the long edge toward the far corner, as the diagonal does

# ex:rgd-book: axis 1 along the spine, 2 across the cover, 3 through the pages
BM, BA, BB, BC = 0.80, 0.24, 0.17, 0.030
B1, B2, B3 = BM * (BB**2 + BC**2) / 12, BM * (BA**2 + BC**2) / 12, BM * (BA**2 + BB**2) / 12
assert (round(B1, 5), round(B2, 5), round(B3, 5)) == (1.99e-3, 3.90e-3, 5.77e-3)
# the curves that cross lie in the planes L3 = +-k L1 (eq:rgd-separatrix with 2K = L^2/I2)
KSEP = math.sqrt((1 / B1 - 1 / B2) / (1 / B2 - 1 / B3))
SEPANG = math.degrees(math.atan(KSEP))
assert round(KSEP, 2) == 1.72 and round(SEPANG, 1) == 59.9


# the opening: the free phone tossed about axis 2 at 10 rad/s, with 0.1 rad/s about axes 1 and 3
def euler(w):
    w1, w2, w3 = w
    return np.array([(I2 - I3) / I1 * w2 * w3, (I3 - I1) / I2 * w3 * w1, (I1 - I2) / I3 * w1 * w2])


def toss(t1=6.0, h=1e-3, w0=(0.1, 10.0, 0.1)):
    """The times and the three parts of omega (rad/s) in body axes, by RK4 with the step h."""
    n = int(round(t1 / h))
    w = np.array(w0, dtype=float)
    out = [w]
    for _ in range(n):
        k1 = euler(w)
        k2 = euler(w + h / 2 * k1)
        k3 = euler(w + h / 2 * k2)
        k4 = euler(w + h * k3)
        w = w + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(w)
    return np.linspace(0, n * h, n + 1), np.array(out)


TT, WW = toss()
_s = np.nonzero(WW[:-1, 1] * WW[1:, 1] < 0)[0]
CROSS = TT[_s] - WW[_s, 1] * (TT[_s + 1] - TT[_s]) / (WW[_s + 1, 1] - WW[_s, 1])
FLIP = float(np.mean(np.diff(CROSS)))
assert len(CROSS) == 4 and round(FLIP, 2) == 1.61 and np.ptp(np.diff(CROSS)) < 2e-3
_K = I1 * WW[:, 0] ** 2 + I2 * WW[:, 1] ** 2 + I3 * WW[:, 2] ** 2
_L = (I1 * WW[:, 0]) ** 2 + (I2 * WW[:, 1]) ** 2 + (I3 * WW[:, 2]) ** 2
assert np.ptp(_K) / _K[0] < 1e-8 and np.ptp(_L) / _L[0] < 1e-8


# part 2: free spins of any body, many at once, by RK4 (rows of w are separate spins)
def euler_rows(w, m=(I1, I2, I3)):
    a, b, c = m
    return np.stack([(b - c) / a * w[:, 1] * w[:, 2], (c - a) / b * w[:, 2] * w[:, 0], (a - b) / c * w[:, 0] * w[:, 1]],
                    axis=1)


def spins(w0, t1, h=1e-3, m=(I1, I2, I3)):
    """The times and omega (n_times x n_spins x 3, rad/s) of the free spins that start at the rows of w0."""
    n = int(round(t1 / h))
    w = np.array(w0, dtype=float).reshape(-1, 3)
    out = [w]
    for _ in range(n):
        k1 = euler_rows(w, m)
        k2 = euler_rows(w + h / 2 * k1, m)
        k3 = euler_rows(w + h / 2 * k2, m)
        k4 = euler_rows(w + h * k3, m)
        w = w + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(w)
    return np.linspace(0, n * h, n + 1), np.array(out)


def zeros(t, y):
    """The times where the samples y change sign, by linear interpolation."""
    s = np.nonzero(y[:-1] * y[1:] < 0)[0]
    return t[s] - y[s] * (t[s + 1] - t[s]) / (y[s + 1] - y[s])


def growth(m=(I1, I2, I3)):
    """lambda / Omega about the middle axis (eq:rgd-growth)."""
    a, b, c = m
    return math.sqrt((b - a) * (c - b) / (a * c))


LAM10 = 10 * growth()
assert round(LAM10, 2) == 7.77
# the phone axes of phyphox: y = 1, x = 2, z = -3 (the order y, x, z is left-handed); the sums of eq:rgd-lab-parts
CLAB = math.sqrt(I1 * (I2 - I1) / (I3 * (I3 - I2)))
assert round(CLAB, 2) == 0.80
GYRO = math.radians(2000)       # the range of many phone gyroscopes, 2000 degrees a second
assert round(GYRO, 1) == 34.9


# drawing in space
def faces(lo, hi):
    """The six faces of the box from lo to hi, each with its outward normal."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    return [
        ([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], (-1, 0, 0)),
        ([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], (1, 0, 0)),
        ([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], (0, -1, 0)),
        ([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, 1, 0)),
        ([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, -1)),
        ([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, 1)),
    ]


def solid(c, size, fill="ink", ks=(0.9, 0.8, 0.7)):
    """A box of the size (sx, sy, sz) about the origin, opaque, in depth order with the other things in space. The
    faces that look along x, y and z get the tints ks."""
    h = np.asarray(size, float) / 2
    for pts, n in faces(-h, h):
        k = ks[int(np.argmax(np.abs(n)))]
        c.polygon3(pts, fill=fill, k=k, opacity=1.0, edge="ink", width=style.CTRL)


def visible(c, n):
    """True if a face with the outward normal n looks toward the eye."""
    return float(np.dot(c.camera.eye, n)) > 0


def ring(c, p, e, r, a0=40.0, a1=320.0, color="accent", width=style.CTRL):
    """A curved arrow in space round the line through p along e, of radius r, from the angle a0 to a1 (degrees,
    counterclockwise seen from the tip of e). Drawn on the page, over the rest."""
    e = np.asarray(e, float) / np.linalg.norm(e)
    u = np.cross(e, [0.0, 0.0, 1.0]) if abs(e[2]) < 0.9 else np.cross(e, [1.0, 0.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(e, u)
    t = np.radians(np.linspace(a0, a1, 60))
    pts = np.asarray(p, float) + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))
    c.path(c.P(pts), color=color, width=width, arrow="->")
    return pts


def out_of_page(c, p, toward=True, r=0.08, color="ink"):
    """The sign of a vector out of the page: a circle with a dot (toward the reader) or a cross (away)."""
    p = np.asarray(p, dtype=float)
    c.circle(tuple(p), r, color=color, width=style.CTRL, fill="white")
    if toward:
        c.point(tuple(p), color=color, r=1.1)
    else:
        e = r / math.sqrt(2)
        c.segment(tuple(p + (-e, -e)), tuple(p + (e, e)), color=color, width=style.CTRL)
        c.segment(tuple(p + (-e, e)), tuple(p + (e, -e)), color=color, width=style.CTRL)


def hull(pts):
    """The convex hull of points on the page, counterclockwise (Andrew's monotone chain)."""
    p = sorted(map(tuple, np.round(np.asarray(pts, float), 9)))

    def half(seq):
        out = []
        for q in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (q[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(q)
        return out

    lower, upper = half(p), half(reversed(p))
    return lower[:-1] + upper[:-1]


def face_outline(w, h, r, centre=(0.0, 0.0), deg=0.0):
    """A rectangle with round corners, w by h, turned by deg about its centre."""
    pts = []
    for cx, cy, a0 in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90),
                       (-w / 2 + r, -h / 2 + r, 180)):
        for t in np.radians(np.linspace(a0, a0 + 90, 7)):
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    t = math.radians(deg)
    m = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return [tuple(m @ np.array(q) + np.array(centre)) for q in pts]


def phone_face(c, w, h, centre=(0.0, 0.0), deg=0.0, r=0.09):
    """The phone seen face on: the body and the screen."""
    c.path(face_outline(w, h, r, centre, deg), color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.75))
    c.path(face_outline(w - 0.08, h - 0.08, 0.7 * r, centre, deg), color="ink", width=style.CONSTR, closed=True,
           fill=tint("ink", 0.92))
