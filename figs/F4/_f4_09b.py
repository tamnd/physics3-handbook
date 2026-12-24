"""More shared code of F4, Chapter 9, for the sections on spherical harmonics, the Earth and the lab.

at_epoch(t)          the IGRF-14 coefficients g, h at the decimal year t from 2025.0 to 2030.0, with the rates of
                     change (sv) of data/F4/igrf14/extract/igrf14-coefficients.csv.
at_place(g, h, lat, lon, height)  the parts X (north), Y (east), Z (down) in nT at a geodetic latitude and east
                     longitude in degrees and a height in km above the WGS84 ellipsoid, to degree 13. Unlike field()
                     of _f4_09, which is on the reference sphere, this is the field on the ellipsoid, for the lab.
view(el, az)         the direction toward the viewer at latitude el and east longitude az (degrees) and the two
                     screen axes of that orthographic view.
nodes_theta(l, m)    the zeros of the Schmidt function S_l^m(cos th) between the poles.
harmonic(l, m, el, az)  the real harmonic S_l^m(cos th) cos(m ph) on the unit sphere seen from the direction of
                     latitude el and east longitude az (degrees; az 15, or 45 for m = 1, by default), in the
                     orthographic view: the patches of one sign as (sign, 2D polygon) pairs and the visible parts
                     of the nodal lines as 2D polylines.
"""

import csv

import numpy as np
from _f4_09 import A_REF, TABLE, coefficients, field, schmidt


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


def harmonic(l, m, el=20.0, az=None, step=2.0):
    """Patches and nodal lines of S_l^m(cos th) cos(m ph) on the unit sphere, orthographic, seen from (el, az).

    The longitude az is 15 degrees by default, and 45 degrees for m = 1, where 15 would put the nodal meridian at
    90 degrees almost on the rim.

    The nodal lines are circles of latitude (zeros of S_l^m) and meridians (zeros of cos m ph), so each patch of one
    sign is a rectangle in th and ph. Each patch is cut into pieces no wider than 30 degrees either way, so that the
    rim crosses a piece at most once; the edges of a piece are sampled every step degrees and clipped to the near
    half of the sphere, and where an edge passes behind, the outline follows the rim, by the shorter arc, from the
    point where it leaves to the point where it comes back. Pieces wholly behind are left out. The caller draws the
    pieces with an outline of their own fill, so that no seam shows between them."""
    if az is None:
        az = 45.0 if m == 1 else 15.0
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
