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
- The sample record of the lab (calc12c.py), with the collimator. The true model: a DVD with d = 741 nm lit 0.5
  degrees from square, the camera turned by 50.4 degrees, its axis at the pixel 2028, f = 4250/1.41 = 3014.18 px (the
  focal length over the pixel size): rec_px(lam) = 2028 + f tan(asin(lam/d + sin 0.5) - 50.4), and its inverse
  rec_lam(x) = d (sin(50.4 + atan((x - 2028)/f)) - sin 0.5); rec_step(lam), the nm per pixel there (a central
  difference of rec_lam). The fit of the record: cal_lam(x) = 562.60 cos(psi) + 474.77 sin(psi), psi = atan((x -
  2016)/3014), so d = 736.2 nm and theta_c = 49.84 degrees; it gives the D table of the text, 589.028, 589.641,
  589.013 and 589.612 nm at the pixels 2190.0, 2194.2, 2189.9 and 2194.0 (asserted).
- record(): the rows of the record of calc12c.py, rebuilt with the same seed (numpy default_rng(7), drawn in the same
  order): a fluorescent lamp (hg), sunlight (sun), a sodium lamp (lamp) and a helium lamp (he), each a dict of the
  pixel values (0 to 255) and the noise-free light. A line of strength I at lam0 adds I k(lam - lam0) rec_step(lam0),
  k the kernel of _e3_12 with the slit REC_SLIT = 741 cos(0.5) 0.1/333 = 0.2225 nm, the pupil rec_zp(lam0) (lam0 d
  cos(theta)/D, D = 4.25/1.8 mm) and one pixel rec_step(lam0); each row is scaled to its peak, and the noise is
  N(0, 1) plus N(0, 1) sqrt(0.3 y), rounded and clipped to 0 to 255. The sun row is the solar flux of _e3_12 through
  that kernel at 589.3 nm, times 1 - 0.0006 (lam - 560), scaled so that 200 is its largest value from 586 to 593 nm;
  it is computed from 580 to 599 nm only (the row of calc12c.py from 480 to 700 nm agrees there). top(y, x, dark,
  half) reads a line: the vertex of the parabola through the brightest (darkest) pixel within half of x and its two
  neighbours. The reads of the record are asserted: mercury 1123.7, 1290.2, 1913.0, 2109.1, 2122.8; sun 2190.0,
  2194.2; lamp 2189.9, 2194.0; helium 1351.1, 1651.9, 2180.0, 2841.2.
- line_px(x, x0, lam, h): one line of the lamp at the pixel x0, the lab kernel (LAB_K, kernel of _e3_12) turned into
  pixels with the step rec_step(lam), scaled to the peak h.
- nist(path, spectrum): the (wavelength in air, intensity) pairs of a csv of data/ (the comment line and the header
  skipped; a "*" or other mark after an intensity dropped; spectrum picks the rows of one spectrum of lines.csv).
- strip(c, x0, x1, y0, y1, xs, lam, b, gain): a row of a photo as a strip of colour from the page x0 to x1 between
  y0 and y1: for the pixels xs, the colour of lam (wl_lin) times the brightness b times gain, clipped at 1 and raised
  to 0.8, each channel rounded to 1/24, equal neighbours merged; on black, with a thin frame.
"""

from __future__ import annotations

import functools
import math

import numpy as np

from _e3_06 import eye, lamp  # noqa: F401
from _e3_02 import ray  # noqa: F401
from pathlib import Path

from _e3_07 import hexcol
from _e3_11b import W  # noqa: F401
from _e3_12 import D1, D2, LAB_K, kernel, smooth, solar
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
REC_D, REC_THC, REC_F, REC_X0, REC_AI = 741.0, 50.4, 4250 / 1.41, 2028.0, 0.5
REC_SLIT = REC_D * math.cos(math.radians(REC_AI)) * 0.1 / 333.0
REC_PUPIL = 4.25 / 1.8
DATA = Path(__file__).resolve().parents[2] / "data"
HG = [404.6565, 435.8335, 546.0750, 576.9610, 579.0670]
HE = [447.148, 501.568, 587.562, 667.815]


def rec_px(lam):
    a = math.asin(lam / REC_D + math.sin(math.radians(REC_AI))) - math.radians(REC_THC)
    return REC_X0 + REC_F * math.tan(a)


def rec_lam(x):
    x = np.asarray(x, float)
    return REC_D * (np.sin(math.radians(REC_THC) + np.arctan((x - REC_X0) / REC_F)) - math.sin(math.radians(REC_AI)))


def rec_step(lam):
    x = rec_px(lam)
    return float(rec_lam(x + 0.5) - rec_lam(x - 0.5))


def rec_zp(lam):
    th = math.asin(lam / REC_D + math.sin(math.radians(REC_AI)))
    return lam * REC_D * math.cos(th) / (REC_PUPIL * 1e6)


def cal_lam(x):
    psi = np.arctan((np.asarray(x, float) - 2016.0) / 3014.0)
    return 562.60 * np.cos(psi) + 474.77 * np.sin(psi)


assert abs(rec_lam(rec_px(546.075)) - 546.075) < 1e-9 and round(rec_step(588.995), 3) == 0.146
assert round(REC_SLIT, 4) == 0.2225 and round(REC_F, 2) == 3014.18 and round(rec_zp(589.0), 3) == 0.110
assert [round(float(cal_lam(x)), 3) for x in (2190.0, 2194.2, 2189.9, 2194.0)] == [589.028, 589.641, 589.013, 589.612]
assert round(math.hypot(562.60, 474.77), 1) == 736.2 and round(math.degrees(math.atan2(562.60, 474.77)), 2) == 49.84


def top(y, xg, dark=False, half=4):
    """The vertex of the parabola through the brightest (dark: darkest) pixel within half of xg and its neighbours."""
    i0 = int(round(xg))
    k = (min if dark else max)(range(i0 - half, i0 + half + 1), key=lambda i: y[i])
    a, b, c = y[k - 1], y[k], y[k + 1]
    return k + (a - c) / (2 * (a - 2 * b + c))


def _phos(lam):
    def g(c, w, a):
        return a * np.exp(-0.5 * ((lam - c) / w) ** 2)
    return 2.0 + g(450, 25, 3) + g(487, 4, 4) + g(545, 5, 6) + g(611, 4, 10) + g(590, 12, 3)


@functools.lru_cache(maxsize=None)
def record():
    """The rows of the sample record (see the docstring of the module), as {name: (pixels, light)}."""
    lx = rec_lam(np.arange(4032.0))
    rng = np.random.default_rng(7)

    def noisy(y):
        n = y + rng.normal(0, 1.0, y.size) + rng.normal(0, 1, y.size) * np.sqrt(np.maximum(y, 0) * 0.3)
        return np.clip(np.round(n), 0, 255)

    def lines(base, pairs, peak):
        y = base
        for l0, s in pairs:
            kx, kk = kernel(0.001, REC_SLIT, rec_zp(l0), rec_step(l0))
            y = y + s * np.interp(lx - l0, kx, kk, left=0, right=0) * rec_step(l0)
        y = y / y.max() * peak
        return noisy(y), y

    out = {"hg": lines(_phos(lx), [(l0, 40 * s) for l0, s in zip(HG, [0.35, 0.8, 1.0, 0.25, 0.27])], 220.0)}
    lam, flux = solar(580.0, 599.0, 0.0005)
    y = np.interp(lx, lam, smooth(flux, 0.0005, REC_SLIT, rec_zp(589.3), rec_step(589.3))) * (1 - 0.0006 * (lx - 560))
    y = y / np.max(y[(lx > 586) & (lx < 593)]) * 200
    out["sun"] = (noisy(y), y)
    out["lamp"] = lines(0.5 + 0 * lx, [(D2, 2.0), (D1, 1.0)], 200.0)
    out["he"] = lines(0.3 + 0 * lx, [(l0, 1.0) for l0 in HE], 200.0)
    hg, sun, na, he = out["hg"][0], out["sun"][0], out["lamp"][0], out["he"][0]
    assert [round(top(hg, rec_px(l0)), 1) for l0 in HG] == [1123.7, 1290.2, 1913.0, 2109.1, 2122.8]
    assert [round(top(sun, rec_px(l0), True, 1), 1) for l0 in (D2, D1)] == [2190.0, 2194.2]
    assert [round(top(na, rec_px(l0), False, 1), 1) for l0 in (D2, D1)] == [2189.9, 2194.0]
    assert [round(top(he, rec_px(l0)), 1) for l0 in HE] == [1351.1, 1651.9, 2180.0, 2841.2]
    return out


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


def strip(c, x0, x1, y0, y1, xs, lam, b, gain=1.0, minw=0.0, ov=0.007):
    """A row of a photo as a strip of colour (see the docstring of the module). A run of one colour narrower than
    minw (in the units of the drawing) is widened about its centre to minw and drawn after the others, the dimmest
    first, so that a line one pixel wide still shows in print. Each run reaches ov (0.5 pt in a drawing in inches)
    over its right neighbour, drawn after it, so that no fine dark seam shows between them in a PDF."""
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
                    c.polygon([(max(x0, xa), y0), (min(x1, xb + ov), y0), (min(x1, xb + ov), y1), (max(x0, xa), y1)],
                              fill=cols[start], color=None)
            start = i
    thin.sort(key=lambda t: sum(int(t[2][k:k + 2], 16) for k in (1, 3, 5)))
    for xa, xb, col in thin:
        xa, xb = max(x0, xa), min(x1, xb)
        c.polygon([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=col, color=None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CONSTR)
