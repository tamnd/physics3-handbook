"""Shared numbers of F4, Chapter 9: Legendre polynomials, the Schmidt functions and the IGRF-14 field.

legendre(l, x)       the Legendre polynomial P_l(x), by the recurrence (l + 1) P_{l+1} = (2l + 1) x P_l - l P_{l-1}.
schmidt(nmax, th)    the Schmidt semi-normalised functions P_n^m(cos th) and their derivatives in th, as arrays.
coefficients(epoch)  the Gauss coefficients g[(n, m)] and h[(n, m)] of IGRF-14 in nT, from
                     data/F4/igrf14/extract/igrf14-coefficients.csv; the epoch is a column name such as "2025.0".
field(g, h, th, ph)  the parts B_r, B_theta, B_phi in nT on the sphere of the reference radius (r = a), at the
                     colatitude th and the east longitude ph in radians, to the largest degree nmax.
at_epoch(t)          the coefficients g, h at the decimal year t from 2025.0 to 2030.0, with the rates of change (sv).
at_place(g, h, lat, lon, height)  the parts X (north), Y (east), Z (down) in nT at a geodetic latitude and east
                     longitude in degrees and a height in km above the WGS84 ellipsoid, to degree 13.
harmonic(l, m, el, az)  the real harmonic S_l^m(cos th) cos(m ph) on the unit sphere seen from the direction of
                     latitude el and east longitude az (degrees), in the orthographic view: the patches of one sign as
                     (sign, 2D polygon) pairs and the visible parts of the nodal lines as 2D polylines.
view(el, az)         the direction toward the viewer and the two screen axes of that orthographic view.

field() is that of the reference sphere of radius 6371.2 km, not of the ellipsoid; at the ground it differs from the
field of the WGS84 ellipsoid by under 1 %, which the maps of the chapter do not show. at_place() is the field on the
ellipsoid, for the lab.
"""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "..", "..", "data", "F4", "igrf14", "extract", "igrf14-coefficients.csv")
A_REF = 6371.2              # the reference radius of the IGRF, km


def legendre(l, x):
    x = np.asarray(x, dtype=float)
    p0, p1 = np.ones_like(x), x
    if l == 0:
        return p0
    for k in range(1, l):
        p0, p1 = p1, ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
    return p1


def schmidt(nmax, th):
    """P[n][m] and dP[n][m] (derivative in th) for 0 <= m <= n <= nmax, each an array like th."""
    th = np.asarray(th, dtype=float)
    c, s = np.cos(th), np.sin(th)
    z = np.zeros_like(th)
    P = [[z.copy() for _ in range(nmax + 2)] for _ in range(nmax + 2)]
    dP = [[z.copy() for _ in range(nmax + 2)] for _ in range(nmax + 2)]
    P[0][0] = np.ones_like(th)
    for n in range(1, nmax + 1):
        for m in range(0, n + 1):
            if n == m:
                k = 1.0 if n == 1 else np.sqrt(1 - 1 / (2 * n))
                P[n][n] = k * s * P[n - 1][n - 1]
                dP[n][n] = k * (s * dP[n - 1][n - 1] + c * P[n - 1][n - 1])
            else:
                a = (2 * n - 1) / np.sqrt(n * n - m * m)
                b = np.sqrt(((n - 1) ** 2 - m * m) / (n * n - m * m)) if n > 1 else 0.0
                P[n][m] = a * c * P[n - 1][m] - (b * P[n - 2][m] if n > 1 else 0.0)
                dP[n][m] = a * (c * dP[n - 1][m] - s * P[n - 1][m]) - (b * dP[n - 2][m] if n > 1 else 0.0)
    return P, dP


def coefficients(epoch="2025.0"):
    g, h = {}, {}
    with open(TABLE, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            n, m = int(row["n"]), int(row["m"])
            (g if row["kind"] == "g" else h)[(n, m)] = float(row[epoch])
    for (n, m) in g:
        h.setdefault((n, m), 0.0)
    return g, h


def field(g, h, th, ph, nmax=13):
    th, ph = np.broadcast_arrays(np.asarray(th, dtype=float), np.asarray(ph, dtype=float))
    P, dP = schmidt(nmax, th)
    br, bt, bp = np.zeros_like(th), np.zeros_like(th), np.zeros_like(th)
    s = np.sin(th)
    for n in range(1, nmax + 1):
        for m in range(0, n + 1):
            gc, hc = g.get((n, m), 0.0), h.get((n, m), 0.0)
            cm, sm = np.cos(m * ph), np.sin(m * ph)
            br += (n + 1) * (gc * cm + hc * sm) * P[n][m]
            bt -= (gc * cm + hc * sm) * dP[n][m]
            bp += m * (gc * sm - hc * cm) * P[n][m] / np.where(s == 0, 1e-12, s)
    return br, bt, bp


def strength(g, h, th, ph, nmax=13):
    br, bt, bp = field(g, h, th, ph, nmax)
    return np.sqrt(br ** 2 + bt ** 2 + bp ** 2)


def at_epoch(t):
    g, h = coefficients("2025.0")
    rate = {}
    with open(TABLE, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rate[(row["kind"], int(row["n"]), int(row["m"]))] = float(row["sv"])
    g = {k: v + rate[("g",) + k] * (t - 2025.0) for k, v in g.items()}
    h = {k: v + rate.get(("h",) + k, 0.0) * (t - 2025.0) for k, v in h.items()}
    return g, h


WGS_A, WGS_F = 6378.137, 1 / 298.257223563     # the WGS84 ellipsoid, km


def at_place(g, h, lat, lon, height=0.0, nmax=13):
    phi = np.radians(lat)
    e2 = WGS_F * (2 - WGS_F)
    nu = WGS_A / np.sqrt(1 - e2 * np.sin(phi) ** 2)
    rho, z = (nu + height) * np.cos(phi), (nu * (1 - e2) + height) * np.sin(phi)
    r, latc = np.hypot(rho, z), np.arctan2(z, rho)
    k = A_REF / r
    gs = {key: v * k ** (key[0] + 2) for key, v in g.items()}
    hs = {key: v * k ** (key[0] + 2) for key, v in h.items()}
    br, bt, bp = field(gs, hs, np.pi / 2 - latc, np.radians(lon), nmax)
    psi = phi - latc
    x = -bt * np.cos(psi) - br * np.sin(psi)
    zz = bt * np.sin(psi) - br * np.cos(psi)
    return float(x), float(bp), float(zz)


def view(el, az):
    """The direction d toward the viewer at latitude el and east longitude az (degrees), and the screen axes u (right)
    and v (up) of the orthographic view: a point p of space is drawn at (p.u, p.v) and is in front if p.d > 0."""
    e, a = np.radians(el), np.radians(az)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    u = np.array([-np.sin(a), np.cos(a), 0.0])
    v = np.cross(d, u)
    return d, u, v


def _xyz(th, ph):
    return np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])


def nodes_theta(l, m):
    """The zeros of S_l^m(cos th) for 0 < th < pi, l - m of them, by bisection on a fine grid."""
    th = np.linspace(0, np.pi, 4001)[1:-1]
    y = schmidt(l, th)[0][l][m]
    out = []
    for k in np.nonzero(np.sign(y[:-1]) * np.sign(y[1:]) < 0)[0]:
        a, b = th[k], th[k + 1]
        fa = schmidt(l, np.array([a]))[0][l][m][0]
        for _ in range(60):
            c = 0.5 * (a + b)
            fc = schmidt(l, np.array([c]))[0][l][m][0]
            if np.sign(fc) == np.sign(fa):
                a, fa = c, fc
            else:
                b = c
        out.append(0.5 * (a + b))
    assert len(out) == l - m
    return out


def harmonic(l, m, el=20.0, az=15.0, step=2.0):
    """Patches and nodal lines of S_l^m(cos th) cos(m ph) on the unit sphere, orthographic, seen from (el, az).

    The nodal lines are circles of latitude (zeros of S_l^m) and meridians (zeros of cos m ph), so each patch of one
    sign is a rectangle in th and ph. Each patch is cut into pieces no wider than 30 degrees either way, so that the
    rim crosses a piece at most once; the edges of a piece are sampled every step degrees and clipped to the near
    half of the sphere, and where an edge passes behind, the outline follows the rim, by the shorter arc, from the
    point where it leaves to the point where it comes back. Pieces wholly behind are left out. The caller draws the
    pieces with an outline of their own fill, so that no seam shows between them."""
    d, u, v = view(el, az)
    st = np.radians(step)
    ths = [0.0] + nodes_theta(l, m) + [np.pi]
    phs = [0.0, 2 * np.pi] if m == 0 else [(k + 0.5) * np.pi / m for k in range(2 * m + 1)]

    def seq(a, b):
        n = max(int(np.ceil(abs(b - a) / st)), 1)
        return np.linspace(a, b, n + 1)

    def flat(p):
        return (float(p @ u), float(p @ v))

    def rim(e1, e2):
        a1, a2 = np.arctan2(e1 @ v, e1 @ u), np.arctan2(e2 @ v, e2 @ u)
        turn = (a2 - a1 + np.pi) % (2 * np.pi) - np.pi
        n = max(int(np.ceil(abs(turn) / st)), 1)
        return [(float(np.cos(a)), float(np.sin(a))) for a in np.linspace(a1, a1 + turn, n + 1)[1:-1]]

    def cuts(a, b):
        n = max(int(np.ceil((b - a) / np.radians(30) - 1e-9)), 1)
        return list(zip(np.linspace(a, b, n + 1)[:-1], np.linspace(a, b, n + 1)[1:]))

    def piece(t0, t1, p0, p1):
        ring = ([(t0, p) for p in seq(p0, p1)] + [(t, p1) for t in seq(t0, t1)[1:]]
                + [(t1, p) for p in seq(p1, p0)[1:]] + [(t, p0) for t in seq(t1, t0)[1:]])
        pts = [_xyz(t, p) for t, p in ring]
        side = [float(p @ d) for p in pts]
        if max(side) <= 0:
            return None
        k0 = int(np.argmax(side))
        pts, side = pts[k0:] + pts[:k0], side[k0:] + side[:k0]
        out, exit_ = [], None
        for k in range(1, len(pts) + 1):
            a, b = pts[k - 1], pts[k % len(pts)]
            sa, sb = side[k - 1], side[k % len(pts)]
            if (sa > 0) != (sb > 0):
                c = a + (b - a) * sa / (sa - sb)
                c = c - (c @ d) * d
                c = c / np.linalg.norm(c)
                if sa > 0:
                    exit_ = c
                    out.append(flat(c))
                else:
                    out += rim(exit_, c)
                    out.append(flat(c))
            if sb > 0:
                out.append(flat(b))
        return out

    patches = []
    for i in range(len(ths) - 1):
        t0, t1 = ths[i], ths[i + 1]
        for j in range(len(phs) - 1):
            p0, p1 = phs[j], phs[j + 1]
            sign = np.sign(schmidt(l, np.array([0.5 * (t0 + t1)]))[0][l][m][0] * np.cos(m * 0.5 * (p0 + p1)))
            for tt in cuts(t0, t1):
                for pp in cuts(p0, p1):
                    out = piece(*tt, *pp)
                    if out:
                        patches.append((int(sign), out))

    lines = []

    def visible(curve):
        run = []
        for p in curve:
            if p @ d > 0:
                run.append(flat(p))
            elif run:
                if len(run) > 1:
                    lines.append(run)
                run = []
        if len(run) > 1:
            lines.append(run)

    ring = np.linspace(0, 2 * np.pi, 721)
    for t in ths[1:-1]:
        visible([_xyz(t, p) for p in ring])
    if m > 0:
        for p in phs[:-1]:
            visible([_xyz(t, p) for t in np.linspace(0, np.pi, 361)])
    return patches, lines
