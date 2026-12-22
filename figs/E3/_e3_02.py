"""E3, Chapter 2: the shared models and numbers of the figures of Reflection and refraction.

- N_WATER = 1.333 and N_GLASS = 1.52, the indices of the text for yellow light;
- snell(t1, n1, n2): the angle of refraction in degrees, or None past the critical angle (eq:rfr-snell);
- PTOLEMY: Ptolemy's table of refraction from air into water, Book 5 of the Optics [smith1996], degrees;
- the lifeguard of ex:rfr-lifeguard: L at (0, 20) m on the sand, the waterline y = 0, the swimmer S at (30, -10) m,
  6.0 m/s on the sand and 1.5 m/s in the water; lifeguard_time(x) and X_BEST, the point of least time;
- deviation(t1, A, n): the deviation of a prism in degrees, or None if the ray does not leave by the second face
  (eq:rfr-deviation); the prism of the text has A = 60 degrees and n = 1.52.
The numbers of the text are asserted.
"""

from __future__ import annotations

import math

import numpy as np

N_WATER = 1.333
N_GLASS = 1.52


def snell(t1, n1=1.0, n2=N_WATER):
    s = n1 * math.sin(math.radians(t1)) / n2
    if abs(s) > 1:
        return None
    return math.degrees(math.asin(s))


assert round(snell(45), 1) == 32.0

PTOLEMY = [(10, 8.0), (20, 15.5), (30, 22.5), (40, 29.0), (50, 35.0), (60, 40.5), (70, 45.5), (80, 50.0)]
assert [round(snell(a), 2) for a, _ in PTOLEMY] == [7.49, 14.87, 22.03, 28.83, 35.08, 40.52, 44.83, 47.63]

LG_A, LG_B, LG_D, LG_V1, LG_V2 = 20.0, 10.0, 30.0, 6.0, 1.5


def lifeguard_time(x):
    x = np.asarray(x, float)
    return np.hypot(LG_A, x) / LG_V1 + np.hypot(LG_B, LG_D - x) / LG_V2


_XS = np.linspace(0.0, LG_D, 300001)
X_BEST = float(_XS[np.argmin(lifeguard_time(_XS))])
T_BEST = float(lifeguard_time(X_BEST))
X_STRAIGHT = LG_D * LG_A / (LG_A + LG_B)
T_STRAIGHT = float(lifeguard_time(X_STRAIGHT))
TH1_LG = math.degrees(math.atan2(X_BEST, LG_A))
TH2_LG = math.degrees(math.atan2(LG_D - X_BEST, LG_B))
assert round(X_BEST, 1) == 27.9 and round(T_BEST, 2) == 12.53 and X_STRAIGHT == 20.0
assert round(T_STRAIGHT, 2) == 14.14 and round(float(lifeguard_time(LG_D)), 2) == 12.68
assert round(TH1_LG, 1) == 54.4 and round(TH2_LG, 1) == 11.7

PRISM_A = 60.0


def deviation(t1, A=PRISM_A, n=N_GLASS):
    t2 = snell(t1, 1.0, n)
    t3 = A - t2
    t4 = snell(t3, n, 1.0)
    if t4 is None:
        return None
    return t1 + t4 - A


T1_EXIT = snell(PRISM_A - math.degrees(math.asin(1 / N_GLASS)), N_GLASS, 1.0)
D_MIN = math.degrees(2 * math.asin(N_GLASS * math.sin(math.radians(PRISM_A / 2)))) - PRISM_A
T1_MIN = (PRISM_A + D_MIN) / 2
assert round(T1_EXIT, 1) == 29.4 and round(D_MIN, 1) == 38.9 and round(T1_MIN, 1) == 49.5


# ---------------------------------------------------------------------------------------------- drawing helpers
def W(w):
    """The width in inches of a figure shown at the fraction w of the text block (F007 leaves 4 pt)."""
    return 5.35 * w - 0.1


def unit(deg):
    """The unit vector at the angle deg from the x axis."""
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def ray(c, p, q, color="accent", width=None, at=0.55, arrow=True, dash="solid"):
    """A ray of light from p to q, with an arrow head at the fraction `at` of the way."""
    from phb.figlib import style
    p, q = np.asarray(p, float), np.asarray(q, float)
    w = style.CURVE if width is None else width
    if not arrow:
        c.segment(p, q, color=color, width=w, dash=dash)
        return
    m = p + at * (q - p)
    c.arrow(p, m, color=color, width=w, dash=dash)
    c.segment(m, q, color=color, width=w, dash=dash)


def mark(c, v, p, q, label=None, r=11.0):
    """The mark of the angle at v between the rays toward p and q, the smaller of the two ways round."""
    v, p, q = (np.asarray(z, float) for z in (v, p, q))
    a, b = p - v, q - v
    if a[0] * b[1] - a[1] * b[0] < 0:
        p, q = q, p
    c.angle(v, p, q, label, r=r)


def water(c, x0, x1, y0, y1, k=0.88):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k)


def glass(c, pts, k=0.8):
    c.region(pts, color="muted", k=k)
