"""E1, Chapter 8: the shared physics and drawings of the figures of Sources of the field.

The fields are computed here, not drawn by hand. `loop_field` gives the field of a circular loop at any point, from
the closed form with the complete elliptic integrals K and E (computed by the arithmetic-geometric mean, so that no
library beyond numpy is needed). A coil or a solenoid is a sum of loops. `trace_rz` follows a field line in the plane
through the axis with fourth-order Runge-Kutta steps along B/|B|, as the program `biotsavart` of the volume plan does
with its sum over small segments. The house style of the volume (docs/plan/volumes/E1.md, section 3.7): B lines in
the accent, currents as arrows on the wire with the label I, a current into the page as a cross in a circle and a
current out of the page as a dot in a circle.
"""

from __future__ import annotations

import math

import numpy as np

from _e1_02 import Frame, draw_lines, log_ticks, num, pow10, thin  # noqa: F401  (shared graph helpers)

from phb.figlib import style

# The constants of the chapter, from constants.yaml (CODATA 2022)
MU0 = 1.25663706127e-6  # N/A^2


# ------------------------------------------------------------------------------------------ elliptic integrals
def ellipke(m):
    """The complete elliptic integrals K(m) and E(m), with the parameter m = k^2 < 1, by the arithmetic-geometric
    mean. Works on numpy arrays."""
    m = np.asarray(m, float)
    a = np.ones_like(m)
    b = np.sqrt(1.0 - m)
    c = np.sqrt(m)
    s = 0.5 * c * c
    p = 0.5
    for _ in range(30):
        an = 0.5 * (a + b)
        bn = np.sqrt(a * b)
        c = 0.5 * (a - b)
        p *= 2.0
        s = s + p * c * c
        a, b = an, bn
        if np.all(np.abs(c) < 1e-15):
            break
    k = math.pi / (2.0 * a)
    e = k * (1.0 - s)
    return k, e


# ------------------------------------------------------------------------------------------ fields
def loop_field(rho, z, a=1.0, current=1.0):
    """The field (B_rho, B_z) of a circular loop of radius a in the plane z = 0, centred on the z axis, at the point
    (rho, z), in units of mu0*I/(2a) times `current` (so that B_z = current at the centre). rho >= 0."""
    rho = np.asarray(rho, float)
    z = np.asarray(z, float)
    q = (a + rho) ** 2 + z**2
    m = 4.0 * a * rho / q
    m = np.clip(m, 0.0, 1.0 - 1e-15)
    k, e = ellipke(m)
    d = (a - rho) ** 2 + z**2
    sq = np.sqrt(q)
    # mu0 I/(2 pi) in units of mu0 I/(2a) is a/pi
    bz = (a / math.pi) / sq * (k + (a * a - rho * rho - z * z) / d * e)
    with np.errstate(divide="ignore", invalid="ignore"):
        br = (a / math.pi) * z / (rho * sq) * (-k + (a * a + rho * rho + z * z) / d * e)
    br = np.where(rho < 1e-12, 0.0, br)
    return current * br, current * bz


def coil_field(rho, z, loops, a=1.0):
    """The field of several coaxial loops of radius a at the heights `loops` (one current each), in units of
    mu0*I/(2a)."""
    br = 0.0
    bz = 0.0
    for z0 in loops:
        r1, z1 = loop_field(rho, np.asarray(z, float) - z0, a)
        br = br + r1
        bz = bz + z1
    return br, bz


def loop_axis(z, a=1.0):
    """B on the axis of a loop, in units of its value mu0*I/(2a) at the centre: a^3/(a^2 + z^2)^(3/2)."""
    return a**3 / (a * a + np.asarray(z, float) ** 2) ** 1.5


def solenoid_axis(z, length, a=1.0):
    """B on the axis of a solenoid of length `length` and radius a, centred at z = 0, in units of mu0*n*I:
    (cos(beta_1) + cos(beta_2))/2 with the half-angles seen from the point."""
    z = np.asarray(z, float)
    u, v = z + length / 2, length / 2 - z
    return 0.5 * (v / np.sqrt(v * v + a * a) + u / np.sqrt(u * u + a * a))


def wire_field(r):
    """The size of the field of a long straight wire, mu0 I/(2 pi r), in units of mu0 I/(2 pi)."""
    return 1.0 / np.asarray(r, float)


def finite_wire(x, half, y0=0.0):
    """The field at the distance x from a straight wire from y = -half to y = +half, at the height y0 along the wire,
    in units of mu0 I/(4 pi): (sin(theta_2) - sin(theta_1))/x with the angles from the perpendicular."""
    s2 = (half - y0) / math.hypot(x, half - y0)
    s1 = (-half - y0) / math.hypot(x, -half - y0)
    return (s2 - s1) / x


# ------------------------------------------------------------------------------------------ field lines
def trace_rz(field, start, box, h=0.02, nmax=6000, wires=(), stop_wire=0.04, close=True):
    """A field line in the half plane (rho, z) of an axially symmetric field `field(rho, z) -> (B_rho, B_z)`, from
    `start`, by RK4 steps along B/|B|. Near a wire in `wires` (points (rho, z)) the step shrinks. With close=True the
    line stops when it comes back to the plane z = start z after it has gone round. Returns an array of points."""
    x0, x1, y0, y1 = box

    def unit(p):
        br, bz = field(p[0], p[1])
        n = math.hypot(float(br), float(bz))
        if n == 0 or not math.isfinite(n):
            return None
        return np.array([float(br) / n, float(bz) / n])

    p = np.array(start, float)
    pts = [p.copy()]
    zs = p[1]
    went = False
    for _ in range(nmax):
        dw = min((math.dist(p, w) for w in wires), default=1.0)
        if dw < stop_wire:
            break
        hh = h * min(1.0, max(0.08, dw / 0.25))
        k1 = unit(p)
        if k1 is None:
            break
        k2 = unit(p + 0.5 * hh * k1)
        if k2 is None:
            break
        k3 = unit(p + 0.5 * hh * k2)
        if k3 is None:
            break
        k4 = unit(p + hh * k3)
        if k4 is None:
            break
        q = p + hh * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if q[0] < 0:
            q[0] = 0.0
        if abs(q[1] - zs) > 4 * h:
            went = True
        if close and went and (q[1] - zs) * (p[1] - zs) <= 0:
            t = (zs - p[1]) / (q[1] - p[1]) if q[1] != p[1] else 0.0
            pts.append(p + t * (q - p))
            break
        p = q
        pts.append(p.copy())
        if not (x0 - 0.5 < p[0] < x1 + 0.5 and y0 - 0.5 < p[1] < y1 + 0.5):
            break
    return np.array(pts)


def flux_starts(field_z, r_max, n, z=0.0, steps=4000):
    """The radii on the plane z where n field lines start, so that equal amounts of flux pass between them: the flux
    2 pi int B_z rho d rho from 0 to r_max is cut into n equal parts, and each line starts in the middle of its part.
    The density of the lines then shows the strength of the field."""
    r = np.linspace(0.0, r_max, steps)
    bz = np.asarray(field_z(r, np.full_like(r, z)), float)
    f = np.concatenate([[0.0], np.cumsum(0.5 * (bz[1:] * r[1:] + bz[:-1] * r[:-1]) * np.diff(r))])
    levels = (np.arange(n) + 0.5) / n * f[-1]
    return np.interp(levels, f, r)


def mirror_line(pts):
    """The whole closed line of an axially symmetric field from its upper half: the half, then its mirror image in
    the plane z = 0 (B_rho is odd in z and B_z is even, so the line is symmetric)."""
    pts = np.asarray(pts, float)
    low = pts[::-1] * np.array([1.0, -1.0])
    return np.concatenate([pts, low[1:]])


# ------------------------------------------------------------------------------------------ drawings
def wire_out(c, p, r=0.12, label=None, pos="above right", color="ink"):
    """A wire seen end on, with its current out of the page: a circle with a dot."""
    c.circle(p, r, color=color, width=style.VECTOR, fill="white", layer=3)
    c.circle(p, r * 0.22, color=color, width=style.VECTOR, fill=color, layer=3)
    if label:
        c.label(p, label, pos=pos, gap=r * 28 + 2)


def wire_in(c, p, r=0.12, label=None, pos="above right", color="ink"):
    """A wire seen end on, with its current into the page: a circle with a cross."""
    c.circle(p, r, color=color, width=style.VECTOR, fill="white", layer=3)
    d = r * 0.62
    c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color=color, width=style.VECTOR, layer=3)
    c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color=color, width=style.VECTOR, layer=3)
    if label:
        c.label(p, label, pos=pos, gap=r * 28 + 2)


def field_out(c, p, r=0.07, color="accent"):
    """A field (not a current) out of the page: a small circle with a dot, in the colour of B."""
    c.circle(p, r, color=color, width=style.CTRL, fill="white", layer=3)
    c.circle(p, r * 0.3, color=color, width=style.CTRL, fill=color, layer=3)


def field_in(c, p, r=0.07, color="accent"):
    """A field into the page: a small circle with a cross, in the colour of B."""
    c.circle(p, r, color=color, width=style.CTRL, fill="white", layer=3)
    d = r * 0.62
    c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color=color, width=style.CTRL, layer=3)
    c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color=color, width=style.CTRL, layer=3)


def circle_line(c, centre, r, color="accent", width=0.7, ccw=True, heads=(0.125,), n=144):
    """A circular field line round a wire with arrowheads, counterclockwise for a current out of the page."""
    t = np.linspace(0.0, 2 * math.pi, n + 1)
    pts = np.stack([centre[0] + r * np.cos(t), centre[1] + r * np.sin(t)], axis=1)
    c.path(pts, color=color, width=width)
    for f in heads:
        a = 2 * math.pi * f
        m = np.array([centre[0] + r * math.cos(a), centre[1] + r * math.sin(a)])
        d = np.array([-math.sin(a), math.cos(a)]) * (1 if ccw else -1)
        c.arrow(m - 0.06 * d, m + 0.06 * d, color=color, width=width)


def current_arrow(c, p, q, label="I", pos="above", at=0.55, color="ink", width=style.VECTOR):
    """A wire from p to q drawn with an arrowhead part of the way along it, for the direction of the current."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.segment(p, q, color=color, width=width)
    m = p + at * (q - p)
    d = (q - p) / np.linalg.norm(q - p)
    c.arrow(m - 0.1 * d, m + 0.1 * d, color=color, width=width)
    if label:
        c.label(m, label, pos=pos, gap=4)


# ------------------------------------------------------------------------------------------ coils and wires
def _loop_s(rho, z, a):
    """loop_field for one point in plain floats (the math module is much faster than numpy on single numbers)."""
    q = (a + rho) ** 2 + z * z
    m = min(4.0 * a * rho / q, 1.0 - 1e-15)
    x, y = 1.0, math.sqrt(1.0 - m)
    c = math.sqrt(m)
    s, p = 0.5 * m, 0.5
    while abs(c) > 1e-15:
        x, y, c = 0.5 * (x + y), math.sqrt(x * y), 0.5 * (x - y)
        p *= 2.0
        s += p * c * c
    k = math.pi / (2.0 * x)
    e = k * (1.0 - s)
    d = (a - rho) ** 2 + z * z
    sq = math.sqrt(q)
    bz = (a / math.pi) / sq * (k + (a * a - rho * rho - z * z) / d * e)
    br = 0.0 if rho < 1e-12 else (a / math.pi) * z / (rho * sq) * (-k + (a * a + rho * rho + z * z) / d * e)
    return br, bz


def coil(zs, a=1.0):
    """The field function (rho, z) -> (B_rho, B_z) of coaxial loops of radius a at the heights zs, one current
    each, in units of mu0*I/(2a), summed in plain floats for speed. It agrees with loop_field (assert)."""
    zs = [float(v) for v in zs]

    def f(rho, z):
        rho, z = float(rho), float(z)
        br = bz = 0.0
        for z0 in zs:
            r1, z1 = _loop_s(rho, z - z0, a)
            br += r1
            bz += z1
        return br, bz

    return f


for _p in ((0.3, 0.2), (1.4, -0.7), (0.0, 0.5), (0.97, 0.02)):
    _a = coil([0.0])(*_p)
    _b = loop_field(*_p)
    assert abs(_a[0] - float(_b[0])) < 1e-9 * max(1.0, abs(_a[0])) and abs(_a[1] - float(_b[1])) < 1e-9 * max(1.0, abs(_a[1]))


def _walk(field, start, box, h, nmax, wires, stop_wire, sign):
    """RK4 steps along sign*B/|B| from start in the half plane (rho, z). Stops near a wire, outside the box, or when
    the line comes back within 1.5 steps of the start after it has gone more than 10 steps away (a closed line;
    the step is the one at the start, which is shorter near a wire).
    Returns the points and True when the line closed."""
    x0, x1, y0, y1 = box

    def unit(px, pz):
        br, bz = field(px, pz)
        n = math.hypot(br, bz)
        if n == 0 or not math.isfinite(n):
            return None
        return sign * br / n, sign * bz / n

    px, pz = float(start[0]), float(start[1])
    pts = [(px, pz)]
    away = False
    dw0 = min((math.hypot(px - w[0], pz - w[1]) for w in wires), default=1.0)
    h0 = h * min(1.0, max(0.08, dw0 / 0.25))
    for _ in range(nmax):
        dw = min((math.hypot(px - w[0], pz - w[1]) for w in wires), default=1.0)
        if dw < stop_wire:
            break
        hh = h * min(1.0, max(0.08, dw / 0.25))
        k1 = unit(px, pz)
        if k1 is None:
            break
        k2 = unit(px + 0.5 * hh * k1[0], pz + 0.5 * hh * k1[1])
        if k2 is None:
            break
        k3 = unit(px + 0.5 * hh * k2[0], pz + 0.5 * hh * k2[1])
        if k3 is None:
            break
        k4 = unit(px + hh * k3[0], pz + hh * k3[1])
        if k4 is None:
            break
        px = max(0.0, px + hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6)
        pz = pz + hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((px, pz))
        d0 = math.hypot(px - start[0], pz - start[1])
        if d0 > 10 * h0:
            away = True
        elif away and d0 < 1.5 * h0:
            pts.append((float(start[0]), float(start[1])))
            return np.array(pts), True
        if not (x0 - 0.5 < px < x1 + 0.5 and y0 - 0.5 < pz < y1 + 0.5):
            break
    return np.array(pts), False


def line_rz(field, start, box, h=0.03, nmax=6000, wires=(), stop_wire=0.04):
    """The whole visible field line through `start` in the half plane (rho, z): along B until it closes on itself,
    or, if it leaves the box first, along B and against B from the start. Returns the points in the order of B."""
    fw, closed = _walk(field, start, box, h, nmax, wires, stop_wire, 1.0)
    if closed:
        return fw
    bw, _ = _walk(field, start, box, h, nmax, wires, stop_wire, -1.0)
    return np.concatenate([bw[::-1], fw[1:]])


def side_view(pts, flip=False):
    """Points (rho, z) of the half plane drawn with the axis across the page: (z, rho), or (z, -rho) for the lower
    half (flip=True)."""
    pts = np.asarray(pts, float)
    return np.stack([pts[:, 1], -pts[:, 0] if flip else pts[:, 0]], axis=1)


def wires_2d(wires, p):
    """The field at p of long straight wires along z, [(I, (x, y)), ...], in units of mu0/(2 pi): the sum of
    I z x r / r^2. A positive I is out of the page."""
    b = np.zeros(2)
    for i, (x, y) in wires:
        dx, dy = p[0] - x, p[1] - y
        r2 = dx * dx + dy * dy
        b += i * np.array([-dy, dx]) / r2
    return b


def paddle(c, p, r=0.16, turn=0.0, color="ink", spin=None):
    """A small paddle wheel at p: a hub and four blades, turned by `turn` degrees. spin = +1 or -1 adds a curved
    arrow round it, counterclockwise or clockwise."""
    c.circle(p, r * 0.18, color=color, width=style.CTRL, fill=color, layer=3)
    for k in range(4):
        a = math.radians(turn + 90 * k)
        c.segment(p, (p[0] + r * math.cos(a), p[1] + r * math.sin(a)), color=color, width=style.VECTOR, layer=3)
    if spin:
        rr = r * 1.45
        if spin > 0:
            pts = [(p[0] + rr * math.cos(t), p[1] + rr * math.sin(t)) for t in np.radians(np.linspace(20, 290, 30))]
        else:
            pts = [(p[0] + rr * math.cos(t), p[1] + rr * math.sin(t)) for t in np.radians(np.linspace(160, -110, 30))]
        c.path(pts, color="accent", width=style.CTRL, arrow="->")
