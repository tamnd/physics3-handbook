"""Shared helpers for M2, Chapter 12 (Superposition and interference), Sections 12.3 and 12.4 (worker E).

The numbers of the text: the speed of sound v = 343 m/s in dry air at 20 C (Cramer 1993); the line of eight speakers
0.20 m apart at 1.00 kHz; the door 0.90 m wide at 200 Hz and 5.0 kHz; the harbour mouth 200 m wide for a swell of
period 10 s in water 10 m deep; the slit 0.1 mm wide in red light of 633 nm.

The formulas of the text:
- N sources in a line, the same amplitude, the phase step phi from one source to the next:
  I = I_1 sin^2(N phi/2) / sin^2(phi/2), with the peak N^2 I_1 at phi = 2 pi n;
- far away in the direction theta (from the perpendicular bisector), phi = k d sin(theta) - phi_0, where phi_0 is the
  phase lag of the drive from one source to the next (0 for sources in phase);
- a gap of width a: I = I_0 [sin(Phi/2)/(Phi/2)]^2 with Phi = k a sin(theta)."""

import math

import numpy as np

from phb.figlib import tint

V = 343.0                    # m/s, speed of sound in dry air at 20 C
G = 9.81                     # m/s^2


def array_rel(phi, N):
    """I/(N^2 I_1) for N sources with the phase step phi: [sin(N phi/2) / (N sin(phi/2))]^2, 1 at phi = 2 pi n."""
    phi = np.asarray(phi, float)
    s = np.sin(phi / 2)
    small = np.abs(s) < 1e-9
    out = np.where(small, 1.0, (np.sin(N * phi / 2) / (N * np.where(small, 1.0, s))) ** 2)
    return out


def array_theta(theta, N, d, lam, phi0=0.0):
    """I/(N^2 I_1) far away in the direction theta (radians) for N sources a distance d apart, the wavelength lam,
    and the drive lagging by phi0 from one source to the next."""
    k = 2 * math.pi / lam
    return array_rel(k * d * np.sin(theta) - phi0, N)


def gap_rel(theta, a, lam):
    """I/I_0 far behind a gap of width a: [sin(Phi/2)/(Phi/2)]^2 with Phi = k a sin(theta)."""
    x = math.pi * a / lam * np.sin(np.asarray(theta, float))
    small = np.abs(x) < 1e-12
    return np.where(small, 1.0, (np.sin(x) / np.where(small, 1.0, x)) ** 2)


def bisect(f, lo, hi, n=200):
    """A root of f in [lo, hi], where f changes sign."""
    flo = f(lo)
    for _ in range(n):
        m = 0.5 * (lo + hi)
        if (f(m) > 0) == (flo > 0):
            lo, flo = m, f(m)
        else:
            hi = m
    return 0.5 * (lo + hi)


def water_wavelength(T, h, g=G):
    """The wavelength of a water wave of period T on depth h from omega^2 = g k tanh(k h) (gravity waves: the
    surface tension of the relation of Chapter 10 changes nothing at these lengths)."""
    w = 2 * math.pi / T
    k = bisect(lambda k: g * k * math.tanh(k * h) - w * w, 1e-6, 10.0)
    return 2 * math.pi / k


def huygens(xs, ys, a, lam, n=None):
    """The complex wave behind a gap of width a in a wall along y = 0 (the gap from x = -a/2 to a/2), lit by a plane
    wave that arrives straight on. The model of the text: n sources of the same amplitude and phase spread evenly
    across the gap, each a circular wavelet exp(-i k r)/sqrt(r) in the plane (a gap much longer than wide). xs, ys are
    arrays of the same shape. n defaults to about 8 sources per wavelength."""
    k = 2 * math.pi / lam
    if n is None:
        n = max(24, int(8 * a / lam) + 1)
    xj = (np.arange(n) + 0.5) / n * a - a / 2
    out = np.zeros(np.shape(xs), complex)
    for x0 in xj:
        r = np.hypot(xs - x0, ys)
        out += np.exp(-1j * k * r) / np.sqrt(r)
    return out / n


def bands(c, f, x0, x1, y0, y1, edges, colours, rows=120, cols=401, inside=None):
    """Shade the box in horizontal strips by the band of the value f(xs, y) (vectorised in xs): band i is the
    values between edges[i - 1] and edges[i] (edges rising); band 0 (below edges[0]) is left white, band i >= 1 gets
    colours[i - 1]. inside(xs, y) (a boolean array) limits the shading."""
    xs = np.linspace(x0, x1, cols)
    h = (y1 - y0) / rows
    for i in range(rows):
        y = y0 + (i + 0.5) * h
        v = f(xs, y)
        b = np.searchsorted(np.asarray(edges, float), v, side="right")
        if inside is not None:
            b = np.where(inside(xs, y), b, 0)
        start = 0
        for j in range(1, len(xs) + 1):
            if j == len(xs) or b[j] != b[start]:
                if b[start] > 0:
                    xa = xs[start] - (0 if start == 0 else 0.5 * (xs[1] - xs[0]))
                    xb = xs[j - 1] + (0 if j == len(xs) else 0.5 * (xs[1] - xs[0]))
                    yb, yt = y - h / 2, min(y + h, y1)      # each strip covers the seam of the one above
                    c.path([(xa, yb), (xb, yb), (xb, yt), (xa, yt)], color=None, closed=True,
                           fill=colours[b[start] - 1], layer=1)
                start = j


ACCENT_BANDS = [tint("accent", 0.85), tint("accent", 0.65), tint("accent", 0.4)]


def polar(c, centre, R, rel, th0=-90.0, th1=90.0, n=721, **kw):
    """A polar curve r = R rel(theta) about the centre, theta in degrees from the axis x (counterclockwise), for
    theta from th0 to th1. rel takes an array of angles in radians. Gives back the points."""
    th = np.radians(np.linspace(th0, th1, n))
    r = R * np.asarray(rel(th), float)
    pts = np.stack([centre[0] + r * np.cos(th), centre[1] + r * np.sin(th)], axis=1)
    c.path(pts, **kw)
    return pts


def polar_grid(c, centre, R, rings=(0.5, 1.0), rays=(-90, -60, -30, 0, 30, 60, 90), labels=True, lab_r=1.08):
    """The light grid of a polar plot of the front half plane: rings at the fractions `rings` of R and rays at the
    angles `rays` (degrees from the axis x), with the angles written outside the outer ring."""
    from phb.figlib import style
    cx, cy = centre
    for q in rings:
        c.arc(centre, q * R, -90, 90, color="light", width=style.GRID)
    for a in rays:
        t = math.radians(a)
        c.path([centre, (cx + R * math.cos(t), cy + R * math.sin(t))], color="light", width=style.GRID)
        if labels:
            p = (cx + lab_r * R * math.cos(t), cy + lab_r * R * math.sin(t))
            c.label(p, f"{a}^\\circ", pos="center", tick=True, color="mutedtext")


def rad(deg):
    return math.radians(deg)


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def rel_to_ring(a, lam, rmax, nr=260, nt=361, n=None, r0=None):
    """For the wave behind a gap (huygens), the largest |psi|^2 over the directions at each distance r from the
    middle of the gap: gives a function of r (an interpolation on nr distances, each with nt directions from -90 to
    90 deg)."""
    r0 = r0 or 0.02 * rmax
    rs = np.linspace(r0, rmax, nr)
    th = np.radians(np.linspace(-89.5, 89.5, nt))
    R, T = np.meshgrid(rs, th, indexing="ij")
    I = np.abs(huygens(R * np.sin(T), R * np.cos(T), a, lam, n)) ** 2
    top = I.max(axis=1)
    return lambda r: np.interp(r, rs, top)


def colour_bar(c, x0, y0, w, h, edges, colours, labels):
    """A vertical key: blocks from edges[i] to edges[i + 1] (drawn with equal heights) in colours[i], the lowest block
    white, with the numbers `labels` at the boundaries."""
    from phb.figlib import style
    m = len(edges) - 1
    hb = h / m
    for i in range(m):
        col = "white" if i == 0 else colours[i - 1]
        c.path([(x0, y0 + i * hb), (x0 + w, y0 + i * hb), (x0 + w, y0 + (i + 1) * hb), (x0, y0 + (i + 1) * hb)],
               color="ink", width=style.AXIS, closed=True, fill=col if col != "white" else "white")
    for i, lab in enumerate(labels):
        c.label((x0 + w, y0 + i * hb), lab, pos="right", tick=True, gap=2)
