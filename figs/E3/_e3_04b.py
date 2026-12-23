"""E3, Chapter 4, part 2: the shared models, numbers and drawings of the figures of the camera, of the limits of detail
and of the telescope lab.

- airy(x): the Airy pattern [2 J1(x)/x]^2 of a round opening, with J1 from Bessel's integral
  J1(x) = (1/2 pi) int_0^2pi cos(t - x sin t) dt, summed on an even grid (exact to 1e-12 for the x of the figures;
  the figure environment has no scipy). AIRY_X1 = 3.8317 is its first zero, and AIRY_X1/pi = 1.22.
- The numbers of the text (asserted): the Rayleigh limit of the eye at a pupil of 3 mm and 550 nm, 2.24e-4 rad = 0.77';
  the Airy disc on the retina, 16.7 mm x 2.24e-4 = 3.7 um; the cones 2.4 um apart; a Snellen letter of 5' at 6 m,
  8.7 mm tall, and its stroke of 1' on the retina, 4.9 um; the Airy disc of a phone at f/1.8, 1.22 x 0.55 x 1.8 =
  1.21 um; pixels 1.41 and 0.70 um apart.
- Drawings: hex_centres (a hexagonal pattern), cones (the cones as small circles), airy_disc (a disc whose tint follows
  the Airy pattern, with its first dark ring), scale_bar, clip_convex (a polygon cut by a convex polygon).
"""

from __future__ import annotations

import math

import numpy as np

from _e3_04 import RE_NR, W  # noqa: F401

# ---------------------------------------------------------------------------------------------- the Airy pattern
_T = np.linspace(0.0, 2 * math.pi, 512, endpoint=False)


def j1(x):
    """The Bessel function J1 by Bessel's integral (the mean over a full period is exact for this smooth integrand)."""
    x = np.asarray(x, float)
    return np.cos(_T[None, :] - x.reshape(-1, 1) * np.sin(_T[None, :])).mean(axis=1).reshape(x.shape)


def airy(x):
    """The Airy pattern of a round opening, 1 at the centre."""
    x = np.asarray(x, float)
    small = np.abs(x) < 1e-8
    xs = np.where(small, 1.0, x)
    return np.where(small, 1.0, (2 * j1(xs) / xs) ** 2)


AIRY_X1 = 3.8317059702075125
assert abs(float(j1(AIRY_X1))) < 1e-12 and abs(float(j1(1.0)) - 0.4400505857449335) < 1e-12
assert round(AIRY_X1 / math.pi, 2) == 1.22
assert abs(float(airy(1.6163)) - 0.5) < 1e-3            # the half width, x = 1.6163

# ---------------------------------------------------------------------------------------------- numbers of the text
LAM = 550e-9                                       # m
ARCMIN = math.radians(1 / 60)
assert round(ARCMIN * 1e4, 2) == 2.91
EYE_D = 3e-3                                       # m, the pupil by day
EYE_TR = 1.22 * LAM / EYE_D                        # rad
EYE_RA = RE_NR * 1e3 * EYE_TR                      # um, the Airy disc on the retina
assert round(EYE_TR * 1e4, 2) == 2.24 and round(EYE_TR / ARCMIN, 2) == 0.77 and round(EYE_RA, 1) == 3.7
CONE = 2.4                                         # um, the centres of the cones
assert round(2.4 / 16700 * 1e4, 2) == 1.44
SNELLEN_H = 6.0 * 5 * ARCMIN * 1e3                 # mm, a letter of 5' at 6 m
STROKE = 16.7e3 * 2.91e-4                          # um, a stroke of 1' on the retina, with the rounded numbers of the text
assert round(SNELLEN_H, 1) == 8.7 and round(STROKE, 1) == 4.9
PHONE_N = 1.8
PHONE_RA = 1.22 * 0.55 * PHONE_N                   # um
assert round(PHONE_RA, 2) == 1.21
PIX_12, PIX_48 = 5.68e3 / 4032, 5.68e3 / 4032 / 2  # um
assert round(PIX_12, 2) == 1.41 and round(5.68e3 / 8064, 2) == 0.70 and round(4.26e3 / 3024, 2) == 1.41


# ---------------------------------------------------------------------------------------------- drawings
def hex_centres(x0, x1, y0, y1, pitch, origin=(0.0, 0.0)):
    """The centres of a hexagonal pattern of the given pitch (rows along x) inside the box, one centre at origin."""
    ox, oy = origin
    dy = pitch * math.sqrt(3) / 2
    out = []
    for j in range(math.floor((y0 - oy) / dy) - 1, math.ceil((y1 - oy) / dy) + 2):
        y = oy + j * dy
        shift = (j % 2) * pitch / 2
        for i in range(math.floor((x0 - ox) / pitch) - 1, math.ceil((x1 - ox) / pitch) + 2):
            x = ox + i * pitch + shift
            if x0 <= x <= x1 and y0 <= y <= y1:
                out.append((x, y))
    return out


def cones(c, centres, r):
    """The cones: small grey circles of radius r at the centres."""
    from phb.figlib import style
    for p in centres:
        c.circle(p, r, n=36, color="muted", width=style.CONSTR)


def airy_disc(c, centre, ra, levels=8, opacity=0.14, ring=True):
    """The image of a point: discs of the accent, one inside the other, out to where the Airy pattern falls to
    (k + 0.5)/levels, so that the tint grows with the light; the first dark ring (radius ra) as a circle."""
    from phb.figlib import style, tint
    xs = np.linspace(0.0, AIRY_X1, 2001)
    ii = airy(xs)
    for k in range(levels):
        t = (k + 0.5) / levels
        x = float(xs[np.argmax(ii < t)])
        c.circle(centre, ra * x / AIRY_X1, n=72, color=None, fill=tint("accent", 0.0), opacity=opacity, layer=1)
    if ring:
        c.circle(centre, ra, n=144, color="accent", width=style.CTRL)


def scale_bar(c, x, y, length, text, tick=0.0):
    """A scale bar from (x, y) to (x + length, y), with end strokes and its label below."""
    from phb.figlib import style
    c.segment((x, y), (x + length, y), color="ink", width=1.6)
    for xx in (x, x + length):
        c.tick((xx, y), (0, 1), length=5.0, color="ink", width=style.VECTOR)
    c.label((x + length / 2, y), text, pos="below", gap=3.0)


def clip_convex(poly, clip):
    """The polygon `poly` cut by the convex polygon `clip` (counterclockwise), by Sutherland and Hodgman."""
    out = [tuple(p) for p in poly]
    n = len(clip)
    for i in range(n):
        a, b = np.asarray(clip[i], float), np.asarray(clip[(i + 1) % n], float)
        inp, out = out, []
        if not inp:
            break

        def inside(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0

        def cut(p, q):
            p, q = np.asarray(p, float), np.asarray(q, float)
            d1 = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            d2 = (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])
            return tuple(p + d1 / (d1 - d2) * (q - p))

        for k in range(len(inp)):
            p, q = inp[k - 1], inp[k]
            if inside(q):
                if not inside(p):
                    out.append(cut(p, q))
                out.append(q)
            elif inside(p):
                out.append(cut(p, q))
    return out


def circle_poly(centre, r, n=180):
    """A circle as a counterclockwise polygon."""
    t = np.linspace(0.0, 2 * math.pi, n, endpoint=False)
    return [(centre[0] + r * math.cos(a), centre[1] + r * math.sin(a)) for a in t]
