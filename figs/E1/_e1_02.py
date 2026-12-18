"""E1, Chapter 2: the shared physics and drawings of the figures of The electric field.

The fields are computed here, not drawn by hand. `field` adds the Coulomb fields of point charges, and
`trace` follows a field line with fourth-order Runge-Kutta steps along E/|E|, as the program `fieldlines` of the
volume plan does: each line starts on a small circle round a charge, with a number of lines in proportion to the size
of the charge, and stops on another charge or at the edge of the box. The house style of the volume
(docs/plan/volumes/E1.md, section 3.7): a positive charge in the accent with a "+", a negative charge in ink with a
"-", field lines in ink with arrowheads, equipotentials dashed and grey.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint

# The constants of the chapter, from constants.yaml (CODATA 2022)
EPS0 = 8.8541878188e-12        # F/m
K = 1 / (4 * math.pi * EPS0)  # N m^2/C^2, 8.988e9
E_CHARGE = 1.602176634e-19     # C, exact
M_E = 9.1093837139e-31         # kg
A0 = 5.29177210544e-11         # m, the Bohr radius


# ------------------------------------------------------------------------------------------ fields of point charges
def field(charges, p) -> np.ndarray:
    """The field at p of the point charges [(q, (x, y)), ...], with k = 1 (the units of the drawing)."""
    p = np.asarray(p, float)
    e = np.zeros(2)
    for q, s in charges:
        r = p - np.asarray(s, float)
        d = math.hypot(*r)
        e += q * r / d**3
    return e


def _unit(cs, x, y, sign):
    """The unit vector along sign*E at (x, y), in plain floats for speed; None where E = 0."""
    ex = ey = 0.0
    for q, sx, sy in cs:
        dx, dy = x - sx, y - sy
        d2 = dx * dx + dy * dy
        f = q / (d2 * math.sqrt(d2))
        ex += f * dx
        ey += f * dy
    n = math.hypot(ex, ey)
    if n == 0:
        return None
    return sign * ex / n, sign * ey / n


def trace(charges, start, sign=1.0, box=(-5, 5, -5, 5), h=0.02, nmax=4000, stop=0.12):
    """A field line from start, along E (sign=1) or against it (sign=-1), by RK4 steps of the solution of
    dr/ds = E/|E| with the step h. It stops within `stop` of a charge that it did not start from, outside the box,
    or after nmax steps. Far from the charges the step grows in proportion to the distance to the nearest charge,
    where the lines are straighter. Returns the points and the index of the charge where it ended (or None)."""
    cs = [(float(q), float(s[0]), float(s[1])) for q, s in charges]
    x, y = float(start[0]), float(start[1])
    pts = [(x, y)]
    x0, x1, y0, y1 = box
    for n in range(nmax):
        dmin = min(math.hypot(x - sx, y - sy) for _, sx, sy in cs)
        hh = h * max(1.0, dmin)
        k1 = _unit(cs, x, y, sign)
        if k1 is None:
            break
        k2 = _unit(cs, x + 0.5 * hh * k1[0], y + 0.5 * hh * k1[1], sign)
        if k2 is None:
            break
        k3 = _unit(cs, x + 0.5 * hh * k2[0], y + 0.5 * hh * k2[1], sign)
        if k3 is None:
            break
        k4 = _unit(cs, x + hh * k3[0], y + hh * k3[1], sign)
        if k4 is None:
            break
        x += hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((x, y))
        if n > 2:
            for i, (q, sx, sy) in enumerate(cs):
                d = math.hypot(x - sx, y - sy)
                if d < stop:
                    pts.append((sx + 0.7 * stop * (x - sx) / d, sy + 0.7 * stop * (y - sy) / d))
                    return np.array(pts), i
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            return np.array(pts), None
    return np.array(pts), None


def lines(charges, per_unit=8, box=(-5, 5, -5, 5), r0=0.12, h=0.02, offset=0.0, from_negative=None, nmax=4000):
    """The field lines of the charges: per_unit lines for each unit of |q|, from the positive charges along E. When
    the net charge is negative (or from_negative=True), the negative charges send lines back against E too, but only
    in the directions that no line from a positive charge reached, so that each charge has lines in proportion to its
    size. Returns a list of point arrays, each oriented along E."""
    out = []
    qpos = sum(q for q, _ in charges if q > 0)
    qneg = -sum(q for q, _ in charges if q < 0)
    arrived = {i: [] for i in range(len(charges))}
    for i, (q, s) in enumerate(charges):
        if q <= 0:
            continue
        n = int(round(per_unit * q))
        for j in range(n):
            a = 2 * math.pi * (j + 0.5 + offset) / n
            st = np.asarray(s, float) + r0 * np.array([math.cos(a), math.sin(a)])
            pts, end = trace(charges, st, 1.0, box, h, nmax, stop=r0)
            out.append(pts)
            if end is not None:
                arrived[end].append(pts[-2])
    if from_negative is None:
        from_negative = qneg > qpos + 1e-9 or qpos == 0
    if from_negative:
        for i, (q, s) in enumerate(charges):
            if q >= 0:
                continue
            n = int(round(per_unit * -q))
            got = [math.atan2(p[1] - s[1], p[0] - s[0]) for p in arrived[i]]
            for j in range(n):
                a = 2 * math.pi * (j + 0.5 + offset) / n
                if got and min(abs((a - g + math.pi) % (2 * math.pi) - math.pi) for g in got) < math.pi / n:
                    continue
                st = np.asarray(s, float) + r0 * np.array([math.cos(a), math.sin(a)])
                pts, _ = trace(charges, st, -1.0, box, h, nmax, stop=r0)
                out.append(pts[::-1])
    return out


def thin(pts, clip=None, step=0.03, margin=0.3):
    """The pieces of a computed line that a drawing needs: the parts inside the box clip (widened by margin), with
    the points at least `step` apart along the line, so that the picture stays small."""
    pts = np.asarray(pts, float)
    inside = np.ones(len(pts), bool)
    if clip:
        x0, x1, y0, y1 = clip
        inside = ((pts[:, 0] > x0 - margin) & (pts[:, 0] < x1 + margin) & (pts[:, 1] > y0 - margin)
                  & (pts[:, 1] < y1 + margin))
    pieces, cur, last = [], [], None
    for i, p in enumerate(pts):
        if not inside[i]:
            if len(cur) > 1:
                pieces.append(np.array(cur))
            cur, last = [], None
            continue
        if last is None or math.dist(p, last) >= step or i == len(pts) - 1:
            cur.append(p)
            last = p
    if len(cur) > 1:
        pieces.append(np.array(cur))
    return pieces


def draw_lines(c, paths, color="ink", width=0.6, heads=(0.5,), clip=None):
    """Draw field lines with an arrowhead at each fraction of `heads` of the arc length of the longest part of the
    line inside the box clip (x0, x1, y0, y1), pointing along E."""
    for pts in paths:
        if len(pts) < 2:
            continue
        for piece in thin(pts, clip):
            c.path(piece, color=color, width=width)
        vis = thin(pts, clip, step=0.0, margin=0.0) if clip else [np.asarray(pts, float)]
        if not vis:
            continue
        part = max(vis, key=lambda v: float(np.hypot(*np.diff(v, axis=0).T).sum()))
        if len(part) < 3:
            continue
        seg = np.hypot(*np.diff(part, axis=0).T)
        s = np.concatenate([[0], np.cumsum(seg)])
        total = s[-1]
        for f in heads:
            k = int(np.searchsorted(s, f * total))
            k = min(max(k, 1), len(part) - 2)
            p, q = part[k - 1], part[k + 1]
            m = part[k]
            d = (q - p) / max(math.hypot(*(q - p)), 1e-12)
            c.arrow(m - 0.06 * d, m + 0.06 * d, color=color, width=width)


def charge(c, p, q, r=0.14, label=None, pos="above right"):
    """A point charge: accent disc with + for q > 0, white disc with an ink - for q < 0; label is its name."""
    if q > 0:
        c.circle(p, r, color="accent", width=style.VECTOR, fill="accent", layer=3)
        c.label(p, "+", pos="center", color="white", gap=0)
    else:
        c.circle(p, r, color="ink", width=style.VECTOR, fill="white", layer=3)
        c.label(p, "-", pos="center", color="ink", gap=0)
    if label:
        c.label(p, label, pos=pos, gap=r * 28 + 2, halo=True)


def test_charge(c, p, r=0.07, label=None, pos="below right"):
    """A small test charge: a hollow accent ring."""
    c.circle(p, r, color="accent", width=style.VECTOR, fill="white", layer=3)
    if label:
        c.label(p, label, pos=pos, gap=4)


# ------------------------------------------------------------------------------------------ graphs
def num(v: float, nd: int = 2) -> str:
    """A tick number with at most nd decimals, without trailing zeros."""
    t = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def pow10(k: int) -> str:
    return "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")


class Frame:
    """A graph on a canvas: the data range xr x yr goes into the box (bx0, by0, bx1, by1) of the drawing. logx and
    logy take the axis in powers of ten; ranges and ticks are then data values."""

    def __init__(self, c, xr, yr, box, logx=False, logy=False):
        self.c, self.xr, self.yr, self.box, self.logx, self.logy = c, xr, yr, box, logx, logy
        self.kx = (box[2] - box[0]) / (self._x(xr[1]) - self._x(xr[0]))
        self.ky = (box[3] - box[1]) / (self._y(yr[1]) - self._y(yr[0]))

    def _x(self, x):
        return math.log10(x) if self.logx else x

    def _y(self, y):
        return math.log10(y) if self.logy else y

    def __call__(self, x, y):
        return (self.box[0] + (self._x(x) - self._x(self.xr[0])) * self.kx,
                self.box[1] + (self._y(y) - self._y(self.yr[0])) * self.ky)

    def pts(self, xs, ys):
        return [self(float(x), float(y)) for x, y in zip(xs, ys)]

    def curve(self, xs, ys, **kw):
        return self.c.curve(self.pts(xs, ys), **kw)

    def hline(self, y, color="light", width=style.GRID, dash="solid", x0=None, x1=None):
        x0 = self.xr[0] if x0 is None else x0
        x1 = self.xr[1] if x1 is None else x1
        self.c.path([self(x0, y), self(x1, y)], color=color, width=width, dash=dash, layer=0)

    def vline(self, x, color="light", width=style.GRID, dash="solid", y0=None, y1=None):
        y0 = self.yr[0] if y0 is None else y0
        y1 = self.yr[1] if y1 is None else y1
        self.c.path([self(x, y0), self(x, y1)], color=color, width=width, dash=dash, layer=0)

    def axes(self, xlabel="", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             over=0.4, nd=2):
        c = self.c
        if grid:
            for x in xticks:
                self.vline(x)
            for y in yticks:
                self.hline(y)
        a, b = self(self.xr[0], self.yr[0]), self(self.xr[1], self.yr[0])
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(self.xr[0], self.yr[0]), self(self.xr[0], self.yr[1])
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for i, x in enumerate(xticks):
            p = self(x, self.yr[0])
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels is not None else num(x, nd)
            if lab != "":
                c.label(p, lab, pos="below", gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            p = self(self.xr[0], y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels is not None else num(y, nd)
            if lab != "":
                c.label(p, lab, pos="left", gap=2.6, tick=True)
        if xlabel:
            p = self(self.xr[1], self.yr[0])
            c.label((p[0] + over, p[1]), xlabel, pos="right", gap=2)
        if ylabel:
            p = self(self.xr[0], self.yr[1])
            c.label((p[0], p[1] + over), ylabel, pos="right", gap=3)

    def mark(self, x, y, color="ink", hollow=False):
        self.c.point(self(x, y), color=color, r=1.8, hollow=hollow)

    def errbar(self, x, y, sx=0.0, sy=0.0, color="ink", cap=2.2):
        c = self.c
        if sy:
            p, q = self(x, y - sy), self(x, y + sy)
            c.segment(p, q, color=color, width=style.CTRL)
            c.tick(p, (1, 0), length=cap, color=color)
            c.tick(q, (1, 0), length=cap, color=color)
        if sx:
            p, q = self(x - sx, y), self(x + sx, y)
            c.segment(p, q, color=color, width=style.CTRL)
            c.tick(p, (0, 1), length=cap, color=color)
            c.tick(q, (0, 1), length=cap, color=color)


def region_tint(k=0.85):
    return tint("accent", k)


def arrow_grid(c, charges, xs, ys, scale=0.5, cap=0.8, skip=0.5, color="ink", width=0.6, fixed=False):
    """Arrows of E at the grid points xs x ys, each drawn from its point: length scale*|E| (k = 1) cut at cap, or a
    fixed length cap when fixed=True. Points nearer than skip to a charge get no arrow."""
    for x in xs:
        for y in ys:
            p = np.array([x, y], float)
            if any(math.dist(p, s) < skip for _, s in charges):
                continue
            e = field(charges, p)
            n = math.hypot(*e)
            if n == 0:
                continue
            length = cap if fixed else min(cap, scale * n)
            if length < 0.04:
                continue
            c.arrow(p, p + length * e / n, color=color, width=width)


def log_ticks(lo: int, hi: int):
    """The powers of ten from 10^lo to 10^hi and their labels."""
    vals = [10.0**k for k in range(lo, hi + 1)]
    return vals, [pow10(k) for k in range(lo, hi + 1)]
