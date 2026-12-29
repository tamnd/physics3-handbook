"""M3, Chapter 8: the numbers and drawing helpers shared by the figures of Tops and gyroscopes.

The model top: a thin disc of 50 g and radius 3.0 cm on a light spindle, with its centre 3.0 cm from the tip, so that
I3 = m R^2/2 and I1 = m R^2/4 + m l^2 about the tip (ex:gyr-model-top). The Euler angles of z-x-z (sec:gyr-euler-
angles); the two rates of steady precession (eq:gyr-two-rates); the turning points of a top let go at rest
(ex:gyr-let-go); the motion of the tilt and the azimuth from the conserved p_phi, p_psi and energy, solved by RK4, for
the opening; and the top drawn in space."""

import math

import numpy as np

from phb.figlib import style, tint

G = 9.80665
M, L, R = 0.050, 0.030, 0.030
I3 = M * R**2 / 2
I1 = M * R**2 / 4 + M * L**2
MGL = M * G * L
assert (I3, round(I1, 10), round(MGL, 6)) == (2.25e-5, 5.625e-5, 0.01471)

W100 = 2 * math.pi * 100     # the spin of ex:gyr-top-precession, 100 turns a second
W20 = 2 * math.pi * 20       # the spin of the opening, 20 turns a second
TH0 = math.radians(30.0)     # the tilt of both


def rot(axis, a):
    """The matrix of a turn by the angle a (rad) about the axis 'x' or 'z'."""
    c, s = math.cos(a), math.sin(a)
    if axis == "z":
        return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])


def euler_matrix(phi, th, psi):
    """R = R_z(phi) R_x(theta) R_z(psi) (eq:gyr-r): its columns are the body axes e1, e2, e3 in room axes."""
    return rot("z", phi) @ rot("x", th) @ rot("z", psi)


def axis(phi, th):
    """The axis e3 of the top in room axes, the third column of R."""
    return np.array([math.sin(th) * math.sin(phi), -math.sin(th) * math.cos(phi), math.cos(th)])


def nodes(phi):
    """The line of nodes, the axis x turned by phi about z."""
    return np.array([math.cos(phi), math.sin(phi), 0.0])


_e = euler_matrix(0.7, 0.4, 1.1)
assert np.allclose(_e[:, 2], axis(0.7, 0.4)) and np.allclose(_e.T @ _e, np.eye(3))


def two_rates(w3, th):
    """The slow and the fast rate of steady precession at the spin w3 and the tilt th (eq:gyr-two-rates)."""
    c = math.cos(th)
    d = math.sqrt((I3 * w3) ** 2 - 4 * I1 * MGL * c)
    return (I3 * w3 - d) / (2 * I1 * c), (I3 * w3 + d) / (2 * I1 * c)


SLOW, FAST = two_rates(W100, TH0)
WMIN = math.sqrt(4 * I1 * MGL * math.cos(TH0)) / I3
assert (round(SLOW, 3), round(MGL / (I3 * W100), 3), round(FAST), round(WMIN, 1)) == (1.044, 1.041, 289, 75.2)


def let_go(w3, th0):
    """The lower turning point (rad) of a top let go at rest at the tilt th0 (ex:gyr-let-go): the root of
    beta (1 - u^2) = a^2 (u0 - u) below u0 = cos th0, with a = I3 w3 / I1 and beta = 2 m g l / I1."""
    u0, a2, beta = math.cos(th0), (I3 * w3 / I1) ** 2, 2 * MGL / I1
    u = (a2 - math.sqrt(a2 * a2 - 4 * beta * (a2 * u0 - beta))) / (2 * beta)
    return math.acos(u)


TH2 = let_go(W20, TH0)
assert round(math.degrees(TH2), 2) == 38.06 and round(math.degrees(let_go(W100, TH0)) - 30, 2) == 0.24


def veff(th, w3, pphi):
    """V(theta) = (p_phi - p_psi cos theta)^2 / (2 I1 sin^2 theta) + m g l cos theta (eq:gyr-veff), in J."""
    ppsi = I3 * w3
    return (pphi - ppsi * np.cos(th)) ** 2 / (2 * I1 * np.sin(th) ** 2) + MGL * np.cos(th)


def cubic(u, w3, pphi, e1):
    """f(u) = (1 - u^2)(alpha - beta u) - (b - a u)^2 (eq:gyr-cubic), with alpha = 2 E'/I1, in s^-2."""
    a, b, alpha, beta = I3 * w3 / I1, pphi / I1, 2 * e1 / I1, 2 * MGL / I1
    return (1 - u**2) * (alpha - beta * u) - (b - a * u) ** 2


def motion(w3, th0, thd0=0.0, phid0=0.0, t1=1.3, h=1e-4):
    """The times, tilt and azimuth (rad) of the heavy top from eq:gyr-theta with phi-dot from the conserved p_phi,
    by RK4 with the step h."""
    ppsi = I3 * w3
    pphi = I1 * phid0 * math.sin(th0) ** 2 + ppsi * math.cos(th0)

    def rate(y):
        th, thd, phi = y
        s, c = math.sin(th), math.cos(th)
        phid = (pphi - ppsi * c) / (I1 * s * s)
        return np.array([thd, phid * phid * s * c - ppsi / I1 * phid * s + MGL / I1 * s, phid])

    n = int(round(t1 / h))
    y = np.array([th0, thd0, 0.0])
    out = [y]
    for _ in range(n):
        k1 = rate(y)
        k2 = rate(y + h / 2 * k1)
        k3 = rate(y + h / 2 * k2)
        k4 = rate(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    out = np.array(out)
    return np.linspace(0, n * h, n + 1), out[:, 0], out[:, 2], pphi


# the opening: the model top at 20 turns a second, let go at rest at 30 degrees
OT, OTH, OPHI, OPPHI = motion(W20, TH0)
assert abs(np.max(OTH) - TH2) < 2e-4 and np.min(OTH) > TH0 - 1e-6
_dip = np.nonzero((OTH[1:-1] < OTH[:-2]) & (OTH[1:-1] <= OTH[2:]))[0] + 1     # the cusps, where the tilt is least
OCUSP = OT[_dip]
ONUT = float(np.mean(np.diff(OCUSP)))                       # the period of the nod
OPREC = 2 * math.pi * ONUT / float(np.mean(np.diff(OPHI[_dip])))    # the time of one turn of the mean precession


# drawing in space
def circle3(p, e, r, n=73):
    """The points of the circle in space round the line through p along e, of radius r."""
    e = np.asarray(e, float) / np.linalg.norm(e)
    u = np.cross(e, [0.0, 0.0, 1.0]) if abs(e[2]) < 0.9 else np.cross(e, [1.0, 0.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(e, u)
    t = np.linspace(0, 2 * math.pi, n)
    return np.asarray(p, float) + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))


def top(c, e3, l=3.0, r=2.0, t=0.5, stem=2.6, k=0.82, wire=False):
    """The model top drawn in space with its tip at the origin and its axis along e3 (units of cm): a disc of radius
    r and thickness t centred at the distance l along the axis, opaque (or only its two rims with wire=True), and
    the spindle through it, of length l + stem. The disc is drawn smaller than the 3.0 cm of the model, so that the
    spindle and the paths round it show. Gives back the point of the axis at the top of the spindle."""
    e3 = np.asarray(e3, float) / np.linalg.norm(e3)
    lo = circle3((l - t / 2) * e3, e3, r, n=49)[:-1]
    hi = circle3((l + t / 2) * e3, e3, r, n=49)[:-1]
    if wire:
        for ring_ in (lo, hi):
            for i in range(len(ring_)):
                c.segment3(ring_[i], ring_[(i + 1) % len(ring_)], color="ink", width=style.CTRL)
    else:
        for i in range(len(lo)):
            j = (i + 1) % len(lo)
            c.polygon3([lo[i], lo[j], hi[j], hi[i]], fill="ink", k=k - 0.12, opacity=1.0, edge=None)
        c.polygon3(lo, fill="ink", k=k, opacity=1.0, edge="ink", width=style.CTRL)
        c.polygon3(hi, fill="ink", k=k + 0.06, opacity=1.0, edge="ink", width=style.CTRL)
    end = (l + stem) * e3
    c.segment3((0, 0, 0), end, color="ink", width=style.CURVE)
    return end


def table(c, half=4.5, z=0.0):
    """The top of a table round the origin, a light square in the plane z."""
    c.polygon3([(-half, -half, z), (half, -half, z), (half, half, z), (-half, half, z)], fill="muted", k=0.92,
               opacity=1.0, edge="muted", width=style.CONSTR)


def ring(c, p, e, r, a0=40.0, a1=320.0, color="accent", width=style.CTRL):
    """A curved arrow round the line through p along e, of radius r, from a0 to a1 degrees, drawn on the page."""
    e = np.asarray(e, float) / np.linalg.norm(e)
    u = np.cross(e, [0.0, 0.0, 1.0]) if abs(e[2]) < 0.9 else np.cross(e, [1.0, 0.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(e, u)
    t = np.radians(np.linspace(a0, a1, 60))
    pts = np.asarray(p, float) + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))
    c.path(c.P(pts), color=color, width=width, arrow="->")
    return pts


def arc3(c, o, a, b, r, color="ink", width=style.CTRL, arrow=""):
    """The arc in space of radius r round o from the direction a to the direction b (the shorter way), drawn on the
    page. Gives back its middle point."""
    a = np.asarray(a, float) / np.linalg.norm(a)
    b = np.asarray(b, float) / np.linalg.norm(b)
    w = math.acos(max(-1.0, min(1.0, float(a @ b))))
    q = b - (a @ b) * a
    q /= np.linalg.norm(q)
    t = np.linspace(0, w, 40)
    pts = np.asarray(o, float) + r * (np.outer(np.cos(t), a) + np.outer(np.sin(t), q))
    c.path(c.P(pts), color=color, width=width, arrow=arrow)
    return pts[20]
