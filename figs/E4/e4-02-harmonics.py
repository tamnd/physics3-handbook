"""E4, Chapter 2, fig:mpl-harmonics. The patterns Re Y_l^m on a sphere, l <= 2 and m >= 0, with a set of charges each.

Each sphere is drawn by an orthographic projection from 20 degrees above the equator, looking from -y toward +y, so
x points to the right, z up and y away from the viewer: a point (x, y, z) goes to (x, y sin 20 + z cos 20). The
patterns are the real parts of the spherical harmonics with the Condon-Shortley phase, up to positive factors:
Y00 ~ 1, Y10 ~ z, Re Y11 ~ -x, Y20 ~ 3z^2 - 1, Re Y21 ~ -xz, Re Y22 ~ x^2 - y^2. All their nodal lines are circles of
constant theta (90 and 54.7, 125.3 degrees) or half circles of constant phi (multiples of 45 degrees), so the sphere is
cut into cells of constant theta and phi between those values, and each cell has one sign: accent where the pattern is
positive, grey where it is negative. Each cell is clipped to the visible half of the sphere, and where the clip cuts it
the limb of the sphere closes it. The nodal lines and the visible equator are drawn over the cells.

Under each sphere, in the same projection, a set of charges whose first nonzero moment is that pattern and no other:
q at the origin; +q, -q at z = +-s; +q at x = -s and -q at x = +s; q, -2q, q along z; +q at (-s, 0, s) and (s, 0, -s)
with -q at (s, 0, s) and (-s, 0, -s); +q at x = +-s and -q at y = +-s. Asserted, with the real solid harmonics of
degree 0, 1 and 2: each set has every moment of lower degree zero, and of its own degree only the moment of its
pattern, which is positive; and each charge off the origin sits where the pattern has its sign.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

EL = math.radians(20)
SE, CE = math.sin(EL), math.cos(EL)
V = np.array([0.0, -CE, SE])          # toward the viewer
E1 = np.array([1.0, 0.0, 0.0])        # screen right
E2 = np.array([0.0, SE, CE])          # screen up
S = 0.62                              # the spacing of the charges, in units of the drawing
GAP = 2.75                            # from one sphere to the next

PATTERNS = [
    ("0", "0", lambda x, y, z: 1.0),
    ("1", "0", lambda x, y, z: z),
    ("1", "1", lambda x, y, z: -x),
    ("2", "0", lambda x, y, z: 3 * z * z - (x * x + y * y + z * z)),
    ("2", "1", lambda x, y, z: -x * z),
    ("2", "2", lambda x, y, z: x * x - y * y),
]
SETS = [
    [(1, (0, 0, 0))],
    [(1, (0, 0, S)), (-1, (0, 0, -S))],
    [(1, (-S, 0, 0)), (-1, (S, 0, 0))],
    [(1, (0, 0, S)), (-2, (0, 0, 0)), (1, (0, 0, -S))],
    [(1, (-S, 0, S)), (-1, (S, 0, S)), (1, (S, 0, -S)), (-1, (-S, 0, -S))],
    [(1, (S, 0, 0)), (1, (-S, 0, 0)), (-1, (0, S, 0)), (-1, (0, -S, 0))],
]

# the real solid harmonics by degree, up to positive factors
SOLID = [
    [lambda x, y, z: 1.0],
    [lambda x, y, z: z, lambda x, y, z: -x, lambda x, y, z: y],
    [lambda x, y, z: 3 * z * z - (x * x + y * y + z * z), lambda x, y, z: -x * z, lambda x, y, z: x * x - y * y,
     lambda x, y, z: x * y, lambda x, y, z: y * z],
]
TARGET = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]
for (deg, k), charges, (_, _, f) in zip(TARGET, SETS, PATTERNS):
    for d in range(deg + 1):
        for j, h in enumerate(SOLID[d]):
            mom = sum(q * h(*x) for q, x in charges)
            if (d, j) == (deg, k):
                assert mom > 1e-9
            else:
                assert abs(mom) < 1e-12
    for q, x in charges:
        if np.linalg.norm(x) > 0:
            assert f(*x) * q > 0

TH = [0.0, math.degrees(math.acos(1 / math.sqrt(3))), 90.0, 180 - math.degrees(math.acos(1 / math.sqrt(3))), 180.0]
PH = [45.0 * k for k in range(9)]
STEP = 2.0                            # degrees between samples on the edges of a cell


def unit(th, ph_):
    t, p = math.radians(th), math.radians(ph_)
    return np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])


def screen(p, c0, r=1.0):
    p = np.asarray(p, float)
    return (c0[0] + r * float(p @ E1), c0[1] + r * float(p @ E2))


def cell_edge(th0, th1, ph0, ph1):
    pts = []
    for a in np.arange(ph0, ph1, STEP):
        pts.append(unit(th0, a))
    for t in np.arange(th0, th1, STEP):
        pts.append(unit(t, ph1))
    for a in np.arange(ph1, ph0, -STEP):
        pts.append(unit(th1, a))
    for t in np.arange(th1, th0, -STEP):
        pts.append(unit(t, ph0))
    return pts


def in_cell(p, th0, th1, ph0, ph1, eps=1e-6):
    th = math.degrees(math.acos(max(-1.0, min(1.0, p[2]))))
    ph_ = math.degrees(math.atan2(p[1], p[0])) % 360.0
    ok_ph = ph0 - eps <= ph_ <= ph1 + eps or (ph1 >= 360 and ph_ + 360 <= ph1 + eps)
    return th0 - eps <= th <= th1 + eps and (ok_ph or th < 1e-3 or th > 180 - 1e-3)


def limb_angle(p):
    return math.atan2(float(p @ E2), float(p @ E1))


def limb_arc(a, b, cell):
    """The points of the limb between the limb points a and b, the way round that stays in the cell."""
    ta, tb = limb_angle(a), limb_angle(b)
    for sgn in (1, -1):
        dt = (tb - ta) % (2 * math.pi) if sgn > 0 else -((ta - tb) % (2 * math.pi))
        mid = ta + dt / 2
        pm = math.cos(mid) * E1 + math.sin(mid) * E2
        if in_cell(pm, *cell):
            n = max(2, int(abs(math.degrees(dt)) / STEP))
            return [math.cos(ta + dt * i / n) * E1 + math.sin(ta + dt * i / n) * E2 for i in range(1, n)]
    return []


def clip(pts, cell):
    """The part of the closed loop pts on the sphere that faces the viewer, closed along the limb."""
    out = []                          # (point, kind) with kind "in", "exit" or "entry"
    n = len(pts)
    for i in range(n):
        s, e = pts[i - 1], pts[i]
        ds, de = float(s @ V), float(e @ V)
        if de >= 0:
            if ds < 0:
                t = ds / (ds - de)
                m = s + t * (e - s)
                out.append((m / np.linalg.norm(m), "entry"))
            out.append((e, "in"))
        elif ds >= 0:
            t = ds / (ds - de)
            m = s + t * (e - s)
            out.append((m / np.linalg.norm(m), "exit"))
    if not out:
        return []
    # fill each gap from an exit to the next entry with the limb
    res = []
    for i, (p, kind) in enumerate(out):
        res.append(p)
        nxt = out[(i + 1) % len(out)]
        if kind == "exit" and nxt[1] == "entry":
            res.extend(limb_arc(p, nxt[0], cell))
    return res


def visible_runs(pts):
    runs, cur = [], []
    for p in pts:
        if float(p @ V) > 0:
            cur.append(p)
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return [r for r in runs if len(r) > 1]


def sphere(c, c0, f, nodal_th, nodal_ph):
    pos, neg = tint("accent", 0.55), tint("muted", 0.62)
    for i in range(4):
        for j in range(8):
            cell = (TH[i], TH[i + 1], PH[j], PH[j + 1])
            mid = unit((TH[i] + TH[i + 1]) / 2, (PH[j] + PH[j + 1]) / 2)
            col = pos if f(*mid) > 0 else neg
            loop = clip(cell_edge(*cell), cell)
            if len(loop) > 2:
                c.path([screen(p, c0) for p in loop], color=col, width=0.3, closed=True, fill=col)
    eq = [unit(90, a) for a in np.arange(0, 360.01, STEP)]
    for run in visible_runs(eq):
        c.path([screen(p, c0) for p in run], color="muted", width=style.GRID)
    for th in nodal_th:
        for run in visible_runs([unit(th, a) for a in np.arange(0, 360.01, STEP / 2)]):
            c.path([screen(p, c0) for p in run], color="ink", width=style.CTRL)
    for ph_ in nodal_ph:
        for run in visible_runs([unit(t, ph_) for t in np.arange(0, 180.01, STEP / 2)]):
            c.path([screen(p, c0) for p in run], color="ink", width=style.CTRL)
    c.circle(c0, 1.0, color="ink", width=style.VECTOR)


NODAL = [
    ([], []),
    ([90.0], []),
    ([], [90.0, 270.0]),
    ([TH[1], TH[3]], []),
    ([90.0], [90.0, 270.0]),
    ([], [45.0, 135.0, 225.0, 315.0]),
]

ALT = ("Six spheres in a row, shaded accent where a pattern is positive and grey where it is negative, each seen from a "
       "little above its equator, with the labels l and m above them. The first is all accent. The second is accent "
       "on the upper half and grey on the lower. The third is accent on the left half and grey on the right. The "
       "fourth is accent round both poles with a grey band round the equator. The fifth is cut into four parts by "
       "the equator and a vertical circle, accent at upper left and lower right. The sixth is accent in front at "
       "the left and right edges and grey in the middle facing the viewer. Under each sphere a small set of charges: "
       "one charge; a pair one above the other; a pair side by side; three in a column with a larger minus in the "
       "middle; four at the corners of a square standing upright; four in a flat diamond lying in the horizontal "
       "plane.")


@figure("e4-02-harmonics", size=(FULL, 1.85), alt=ALT)
def harmonics(c):
    for i, ((l, m, f), charges, (nth, nph)) in enumerate(zip(PATTERNS, SETS, NODAL)):
        c0 = (GAP * i, 0.0)
        sphere(c, c0, f, nth, nph)
        c.label((c0[0], 1.05), f"\\ell = {l},\\ m = {m}", pos="above", size="footnotesize")
        k0 = (c0[0], -2.45)
        c.segment(screen((-1.0, 0, 0), k0), screen((1.0, 0, 0), k0), color="muted", width=style.CONSTR)
        c.segment(screen((0, 0, -0.95), k0), screen((0, 0, 0.95), k0), color="muted", width=style.CONSTR)
        if i == 5:
            sq = [(S * 1.35, 0, 0), (0, S * 1.35, 0), (-S * 1.35, 0, 0), (0, -S * 1.35, 0)]
            c.path([screen(p, k0) for p in sq], color="muted", width=style.CONSTR, closed=True,
                   fill=tint("muted", 0.9))
            c.label(screen((0, 0, 0.95), k0), "z", pos="above", color="muted", size="footnotesize")
            c.label(screen((1.0, 0, 0), k0), "x", pos="right", color="muted", size="footnotesize")
            c.label(screen((0, S * 1.35, 0), k0), "y", pos="above right", color="muted", size="footnotesize")
        if i == 0:
            c.label(screen((0, 0, 0.95), k0), "z", pos="above", color="muted", size="footnotesize")
            c.label(screen((1.0, 0, 0), k0), "x", pos="right", color="muted", size="footnotesize")
        for q, x in sorted(charges, key=lambda it: float(np.asarray(it[1], float) @ V)):
            ph.charge(c, screen(x, k0), q, r=0.2 if abs(q) > 1 else 0.16)
