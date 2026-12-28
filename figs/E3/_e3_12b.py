"""E3, Chapter 12: the helpers of the figures drawn by helper B (the tracks of discs, the disc colours, the exercises).

- order_angle(d, lam, m): the angle in degrees of the order m of a grating of period d lit square on,
  sin(theta) = m lam / d (eq:grt-equation with theta_i = 0), or None when |m lam / d| > 1 (no such order).
- wl_lin(nm): a simple colour of a wavelength, the piecewise linear (r, g, b) of Bruton (1996), dimmed to 0.3
  towards the ends of 380 to 780 nm, black outside; a copy of wl_lin of _e3_12 (helper A). mix_hex(lams): the
  additive mix of the colours of the wavelengths lams, the sum of wl_lin clipped at 1 per channel and raised to the
  power 0.8, as "#RRGGBB" (mix_rgb of _e3_12 with gain 1); black when lams is empty.
- pit(c, x0, x1, y, w, xlo, xhi, fill): a pit of a disc seen from above, a dark rectangle from x0 to x1 along the
  track at height y, w wide, with round ends of radius w/2; a pit cut by the edge of the field (xlo, xhi) is cut
  square there.
- narrow_dim(c, x, y0, y1, ...): the dimension of a short length along y, with two arrows from outside pointing in
  to the two lines at y0 and y1, for a gap too narrow for a double arrow.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_06 import eye, lamp  # noqa: F401
from _e3_02 import ray  # noqa: F401
from _e3_07 import hexcol
from _e3_11b import W  # noqa: F401
from phb.figlib import style


def order_angle(d, lam, m):
    """The angle (degrees) of the order m, sin theta = m lam / d, or None if there is no such order."""
    s = m * lam / d
    return math.degrees(math.asin(s)) if abs(s) <= 1 else None


def wl_lin(nm):
    """The (r, g, b) of Bruton (1996) before his gamma, dimmed to 0.3 towards the ends (from 420 down to 380 nm and
    from 700 up to 780 nm); black outside 380 to 780 nm. A copy of wl_lin of _e3_12 (helper A), so that the colours
    of both sets of figures agree."""
    w = float(nm)
    if w < 380 or w > 780:
        return (0.0, 0.0, 0.0)
    if w < 440:
        r, g, b = (440 - w) / 60, 0.0, 1.0
    elif w < 490:
        r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510:
        r, g, b = 0.0, 1.0, (510 - w) / 20
    elif w < 580:
        r, g, b = (w - 510) / 70, 1.0, 0.0
    elif w < 645:
        r, g, b = 1.0, (645 - w) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if w < 420:
        k = 0.3 + 0.7 * (w - 380) / 40
    elif w > 700:
        k = 0.3 + 0.7 * (780 - w) / 80
    else:
        k = 1.0
    return (k * r, k * g, k * b)


def mix_hex(lams):
    """The hex colour of the additive mix of the lines lams (nm): the sum of their wl_lin, each channel clipped at
    1, then raised to the power 0.8 (the display values of Bruton), as mix_rgb of _e3_12 with gain 1."""
    s = np.zeros(3)
    for lam in lams:
        s += np.asarray(wl_lin(lam))
    return hexcol(tuple(float(v) ** 0.8 for v in np.clip(s, 0.0, 1.0)))


assert mix_hex([]) == "#000000" and mix_hex([300.0, 900.0]) == "#000000"
assert mix_hex([650.0]) == "#FF0000" and mix_hex([650.0, 440.0]) == "#FF00FF"


def pit(c, x0, x1, y, w, xlo, xhi, fill="ink"):
    """A pit from x0 to x1 at y, w wide, round ends of radius w/2, cut square at xlo and xhi. Gives back True if
    any part of it lies in the field."""
    a, b = max(x0, xlo), min(x1, xhi)
    if b - a <= 1e-9:
        return False
    r = min(w / 2, (x1 - x0) / 2)
    pts = []
    if x1 <= xhi:                    # a round right end
        for t in np.linspace(-90, 90, 13):
            pts.append((x1 - r + r * math.cos(math.radians(t)), y + (w / 2) * math.sin(math.radians(t))))
    else:
        pts += [(b, y - w / 2), (b, y + w / 2)]
    if x0 >= xlo:                    # a round left end
        for t in np.linspace(90, 270, 13):
            pts.append((x0 + r + r * math.cos(math.radians(t)), y + (w / 2) * math.sin(math.radians(t))))
    else:
        pts += [(a, y + w / 2), (a, y - w / 2)]
    c.polygon(pts, fill=fill, color=None)
    return True


def narrow_dim(c, x, y0, y1, reach, color="ink", ext=None):
    """The dimension of the short length from y0 to y1 at x: an arrow from y1 + reach down to y1 and one from
    y0 - reach up to y0. ext = (xa, xb): thin extension lines at y0 and y1 from xa to xb."""
    if ext is not None:
        for y in (y0, y1):
            c.segment((ext[0], y), (ext[1], y), color="muted", width=style.CONSTR)
    c.arrow((x, y1 + reach), (x, y1), color=color, width=style.CONSTR)
    c.arrow((x, y0 - reach), (x, y0), color=color, width=style.CONSTR)
