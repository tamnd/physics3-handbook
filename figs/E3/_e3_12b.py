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
- clip_poly(pts, box): the part of a polygon inside the rectangle box = (x0, y0, x1, y1), by the method of
  Sutherland and Hodgman (an empty list when nothing is left). clip_seg(p, q, box): the part of the segment pq inside
  box, by the method of Liang and Barsky, or None.
- inset(o, k, a): the map T(p) = o + k (p - a) of the drawing into an inset k times larger, the point a of the model
  going to o; used with clip_poly and clip_seg to draw a part of a set-up larger.
- The sample record of the lab (calc10.py). The true model: a DVD with d = 741 nm lit 0.5 degrees from square, the
  camera turned by 50.4 degrees, its axis at the pixel 2028, f = 3014.2 px: rec_px(lam) = 2028 +
  f tan(asin(lam/d + sin 0.5) - 50.4), and its inverse rec_lam(x) = d (sin(50.4 + atan((x - 2028)/f)) - sin 0.5);
  rec_step(lam), the nm per pixel there (a central difference of rec_lam). The fit of the record: cal_lam(x) =
  562.59 cos(psi) + 474.75 sin(psi), psi = atan((x - 2016)/f) with f = 4250/1.41 = 3014.2 px (the focal length
  over the pixel size, calc10.py; the text rounds it to 3014); it gives the D lines of the record table within
  0.0095 nm (asserted; 2189.8 and 2194.2 give 588.986 and 589.628, which the table gives as 588.98 and 589.62).
- line_px(x, x0, lam, h): one line of the lamp at the pixel x0, the lab kernel (LAB_K, kernel of _e3_12) turned into
  pixels with the step rec_step(lam), scaled to the peak h.
- nist(path, spectrum): the (wavelength in air, intensity) pairs of a csv of data/ (the comment line and the header
  skipped; a "*" or other mark after an intensity dropped; spectrum picks the rows of one spectrum of lines.csv).
- strip(c, x0, x1, y0, y1, xs, lam, b, gain): a row of a photo as a strip of colour from the page x0 to x1 between
  y0 and y1: for the pixels xs, the colour of lam (wl_lin) times the brightness b times gain, clipped at 1 and raised
  to 0.8, each channel rounded to 1/24, equal neighbours merged; on black, with a thin frame.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_06 import eye, lamp  # noqa: F401
from _e3_02 import ray  # noqa: F401
from pathlib import Path

from _e3_07 import hexcol
from _e3_11b import W  # noqa: F401
from _e3_12 import LAB_K, kernel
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


def clip_poly(pts, box):
    """The polygon pts cut to the rectangle box = (x0, y0, x1, y1) (Sutherland and Hodgman)."""
    x0, y0, x1, y1 = box
    out = [np.asarray(p, float) for p in pts]
    for k, lim, keep_lo in ((0, x0, True), (0, x1, False), (1, y0, True), (1, y1, False)):
        if not out:
            return []
        inp, out = out, []
        def inside(p):
            return p[k] >= lim if keep_lo else p[k] <= lim
        for i, cur in enumerate(inp):
            prev = inp[i - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(prev + (cur - prev) * (lim - prev[k]) / (cur[k] - prev[k]))
                out.append(cur)
            elif inside(prev):
                out.append(prev + (cur - prev) * (lim - prev[k]) / (cur[k] - prev[k]))
    return out


def clip_seg(p, q, box):
    """The part of the segment pq inside box = (x0, y0, x1, y1) (Liang and Barsky), or None."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    t0, t1 = 0.0, 1.0
    for pk, qk in ((-d[0], p[0] - box[0]), (d[0], box[2] - p[0]), (-d[1], p[1] - box[1]), (d[1], box[3] - p[1])):
        if abs(pk) < 1e-15:
            if qk < 0:
                return None
            continue
        t = qk / pk
        if pk < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
    if t0 > t1:
        return None
    return p + t0 * d, p + t1 * d


assert len(clip_poly([(-1, -1), (1, -1), (1, 1), (-1, 1)], (0, 0, 2, 2))) == 4
assert clip_seg((-1, 0.5), (3, 0.5), (0, 0, 2, 2))[1][0] == 2.0 and clip_seg((-1, 3), (3, 3), (0, 0, 2, 2)) is None


def inset(o, k, a):
    """The map p -> o + k (p - a) of a part of the drawing into an inset k times larger."""
    o, a = np.asarray(o, float), np.asarray(a, float)
    return lambda p: o + k * (np.asarray(p, float) - a)


# ---------------------------------------------------------------------------------------------- the sample record
REC_D, REC_THC, REC_F, REC_X0, REC_AI = 741.0, 50.4, 3014.2, 2028.0, 0.5
DATA = Path(__file__).resolve().parents[2] / "data"


def rec_px(lam):
    a = math.asin(lam / REC_D + math.sin(math.radians(REC_AI))) - math.radians(REC_THC)
    return REC_X0 + REC_F * math.tan(a)


def rec_lam(x):
    x = np.asarray(x, float)
    return REC_D * (np.sin(math.radians(REC_THC) + np.arctan((x - REC_X0) / REC_F)) - math.sin(math.radians(REC_AI)))


def rec_step(lam):
    x = rec_px(lam)
    return float(rec_lam(x + 0.5) - rec_lam(x - 0.5))


def cal_lam(x):
    psi = np.arctan((np.asarray(x, float) - 2016.0) / (4250 / 1.41))
    return 562.59 * np.cos(psi) + 474.75 * np.sin(psi)


assert abs(rec_lam(rec_px(546.075)) - 546.075) < 1e-9 and round(rec_step(588.995), 3) == 0.146
assert all(abs(float(cal_lam(x)) - lam) < 0.0095 for x, lam in ((2190.1, 589.03), (2193.7, 589.55), (2189.8, 588.98),
                                                               (2194.2, 589.62)))

_KX, _KK = kernel(0.002, *LAB_K)
_KK = _KK / _KK.max()


def line_px(x, x0, lam, h):
    """The lab kernel at the pixel x0, in pixels for the step at lam, peak h."""
    return h * np.interp((np.asarray(x, float) - x0) * rec_step(lam), _KX, _KK, left=0.0, right=0.0)


def nist(path, spectrum=None):
    """(wavelength in air, intensity) of the rows of a NIST csv of data/, marks after the intensity dropped."""
    out = []
    with open(DATA / path, encoding="utf-8") as fh:
        rows = [ln.rstrip("\n").split(",") for ln in fh if ln.strip() and not ln.startswith("#")]
    head = rows[0]
    iw, ii = head.index("obs_wl_air_nm"), head.index("intensity")
    for r in rows[1:]:
        if spectrum is not None and r[head.index("spectrum")] != spectrum:
            continue
        digits = "".join(ch for ch in r[ii] if ch.isdigit() or ch == ".")
        out.append((float(r[iw]), float(digits) if digits else 0.0))
    return out


def strip(c, x0, x1, y0, y1, xs, lam, b, gain=1.0, minw=0.0):
    """A row of a photo as a strip of colour (see the docstring of the module). A run of one colour narrower than
    minw (in the units of the drawing) is widened about its centre to minw and drawn after the others, the dimmest
    first, so that a line one pixel wide still shows in print."""
    xs = np.asarray(xs, float)
    kx = (x1 - x0) / (xs[-1] - xs[0])
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#000000", color=None)
    cols = []
    for lv, bv in zip(lam, b, strict=True):
        rgb = np.clip(np.asarray(wl_lin(lv)) * bv * gain, 0.0, 1.0) ** 0.8
        cols.append(hexcol(tuple(float(v) for v in np.round(rgb * 24) / 24)))
    start, thin = 0, []
    for i in range(1, len(xs) + 1):
        if i == len(xs) or cols[i] != cols[start]:
            if cols[start] != "#000000":
                xa = x0 + (xs[start] - xs[0]) * kx - 0.5 * kx
                xb = x0 + (xs[i - 1] - xs[0]) * kx + 0.5 * kx
                if xb - xa < minw:
                    thin.append(((xa + xb - minw) / 2, (xa + xb + minw) / 2, cols[start]))
                else:
                    c.polygon([(max(x0, xa), y0), (min(x1, xb), y0), (min(x1, xb), y1), (max(x0, xa), y1)],
                              fill=cols[start], color=None)
            start = i
    thin.sort(key=lambda t: sum(int(t[2][k:k + 2], 16) for k in (1, 3, 5)))
    for xa, xb, col in thin:
        xa, xb = max(x0, xa), min(x1, xb)
        c.polygon([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=col, color=None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CONSTR)
