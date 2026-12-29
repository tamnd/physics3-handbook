"""E4, Chapter 3, fig:fim-pull. A sheet with eps_r = 3 partway into a capacitor, seen from the side, and its field.

Units of the gap d. The plates run from x = 0 to x = 6, 0.1 thick, with their inner faces at y = +-0.5; the upper one
is at V = +1 and the lower one at V = -1, so the field deep in the gap is 2 (in units of 1/d). The sheet fills the gap
from x = 3.5 to x = 9: it has gone in by 2.5 d from the right and sticks out by 3 d. The field is the solution of
div(eps grad V) = 0 on a grid of step 0.05 over -4 <= x <= 13, 0 <= y <= 5, with V = 0 on the plane y = 0 (V is odd in
y) and on the far edges, by red-black over-relaxation (eps on the cells of the grid, so that the faces of the sheet
are exact). The lines of E are traced by Runge-Kutta steps along E from the upper plate down to y = 0, and mirrored:
twelve from the inner face, 0.5 apart (E is the same in the air and in the sheet, so the lines keep their spacing),
one from the end of the plate, and three from its outer face near each end. At the plates the lines are normal to
them (asserted). At the right edge of the plates they bulge out and pass at a slant through the part of the sheet
outside the plates. The bound charge sigma_b = P.n on that part is negative on the top face and positive on the
bottom face (P points down, along E); its signs are spaced as the charge from the grid, in steps of equal charge
from x = 6 to x = 9, but at least 0.25 apart so that the crowd at the edge of the plates stays legible. There the
field has a part along x, outward above and below the edge, which pulls both signs to the left: the force F (accent)
pulls the sheet in. None sits on the end of the sheet inside the plates, where P is along the face. Asserted: the
solution has converged, E = 2 in the gap in the air and in the sheet, D three times larger in the sheet, the signs
of the charge and of the field along x where they sit, and F = 8.9e-6 N for ex:fim-pull.
"""

import math

import numpy as np

from _e4_03b import EPS0, MATTER, head, minus, plus
from phb.figlib import FULL, figure, style

EPS = 3.0
H = 0.05
X0, X1, YT = -4.0, 13.0, 5.0
PL, PT = 6.0, 0.1                # plate length and thickness
S0, S1 = 3.5, 9.0                # the sheet
XS = X0 + H * np.arange(round((X1 - X0) / H) + 1)
YS = H * np.arange(round(YT / H) + 1)
XX, YY = np.meshgrid(XS, YS)
PLATE = (XX > -1e-9) & (XX < PL + 1e-9) & (YY > 0.5 - 1e-9) & (YY < 0.5 + PT + 1e-9)
XC, YC = np.meshgrid((XS[:-1] + XS[1:]) / 2, (YS[:-1] + YS[1:]) / 2)
EC = np.where((XC > S0) & (XC < S1) & (YC < 0.5), EPS, 1.0)


def solve(iters=2400, omega=1.93):
    v = np.where(PLATE, 1.0, 0.0)
    v[1:-1, :] += np.clip(YY[1:-1, :] / 0.5, 0, 1) * ((XX[1:-1, :] > 0) & (XX[1:-1, :] < PL))
    v[PLATE] = 1.0
    sw, se, nw, ne = EC[:-1, :-1], EC[:-1, 1:], EC[1:, :-1], EC[1:, 1:]
    ae, aw, an, as_ = (se + ne) / 2, (sw + nw) / 2, (nw + ne) / 2, (sw + se) / 2
    tot = ae + aw + an + as_
    jj, ii = np.meshgrid(np.arange(1, len(YS) - 1), np.arange(1, len(XS) - 1), indexing="ij")
    free = ~PLATE[1:-1, 1:-1]
    colours = [free & ((jj + ii) % 2 == k) for k in (0, 1)]
    change = 0.0
    for _ in range(iters):
        change = 0.0
        for m in colours:
            new = (ae * v[1:-1, 2:] + aw * v[1:-1, :-2] + an * v[2:, 1:-1] + as_ * v[:-2, 1:-1]) / tot
            d = np.where(m, omega * (new - v[1:-1, 1:-1]), 0.0)
            v[1:-1, 1:-1] += d
            change = max(change, float(np.abs(d).max()))
    return v, change


V, CHANGE = solve()
assert CHANGE < 1e-6
GY, GX = np.gradient(V, H)
EX, EY = -GX, -GY


def efield(x, y):
    """E at (x, y), y >= 0, by bilinear interpolation of the grid."""
    fx, fy = (x - X0) / H, y / H
    i, j = min(max(int(fx), 0), len(XS) - 2), min(max(int(fy), 0), len(YS) - 2)
    tx, ty = fx - i, fy - j
    out = []
    for g in (EX, EY):
        out.append((1 - tx) * (1 - ty) * g[j, i] + tx * (1 - ty) * g[j, i + 1] + (1 - tx) * ty * g[j + 1, i]
                   + tx * ty * g[j + 1, i + 1])
    return np.array(out)


def node(x, y):
    return round(y / H), round((x - X0) / H)


# the field deep in the gap: 2 in the air and in the sheet, so D is three times larger in the sheet
for x in (2.0, 4.75):
    assert abs(EY[node(x, 0.0)] + 2.0) < 0.01 and abs(EX[node(x, 0.0)]) < 0.01
VIEW = (-1.7, 10.0, -2.1, 2.1)


def trace(p, h=0.02, nmax=3000):
    """A line of E from p along E until y = 0 or the edge of the view; the points as an n x 2 array."""
    pts = [np.array(p, float)]
    for _ in range(nmax):
        q = pts[-1]

        def f(r):
            e = efield(*r)
            return e / math.hypot(*e)
        k1 = f(q)
        k2 = f(q + h / 2 * k1)
        k3 = f(q + h / 2 * k2)
        k4 = f(q + h * k3)
        r = q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if r[1] <= 0:
            t = q[1] / (q[1] - r[1])
            pts.append(q + t * (r - q))
            break
        if not (VIEW[0] <= r[0] <= VIEW[1] and r[1] <= VIEW[3]):
            break
        pts.append(r)
    return np.array(pts)


INNER = [(0.25 + 0.5 * k, 0.5 - 0.004) for k in range(12)]
OUTER = [(PL + 0.004, 0.5 + PT / 2), (PL - 0.12, 0.5 + PT + 0.004), (PL - 0.45, 0.5 + PT + 0.004),
         (PL - 1.0, 0.5 + PT + 0.004), (-0.004, 0.5 + PT / 2), (0.12, 0.5 + PT + 0.004), (0.45, 0.5 + PT + 0.004),
         (1.0, 0.5 + PT + 0.004)]
for x, y in INNER:
    e = efield(x, y)
    assert abs(e[0]) < 0.03 * abs(e[1]) and e[1] < 0       # normal to the plate, away from it
for x, y in OUTER[1:4]:
    e = efield(x, y)
    assert abs(e[0]) < 0.1 * abs(e[1]) and e[1] > 0
LINES = [trace(p) for p in INNER + OUTER]


def charges(n=5):
    """The x of n signs on the top face of the sheet outside the plates, in steps of equal bound charge."""
    xs = np.arange(PL + H / 2, S1, H)
    sig = np.array([-EY[node(x, 0.45)] for x in xs])        # -E_y just inside the top face, > 0
    assert (sig > 0).all()
    cum = np.cumsum(sig)
    out = [float(np.interp((k + 0.5) / n * cum[-1], cum, xs)) for k in range(n)]
    out[0] = max(out[0], PL + 0.1)
    for k in range(1, n):
        out[k] = max(out[k], out[k - 1] + 0.25)
    return out


SIGNS = charges()
assert not any(((p[:, 0] > 7.35) & (p[:, 0] < 8.75) & (p[:, 1] < 0.5)).any() for p in LINES)
# the field along x just above the top face points out (+x) where the minus signs sit, so it pulls them in
assert all(efield(x, 0.55)[0] > 0 for x in SIGNS[:4])
assert SIGNS[0] < PL + 0.3 and SIGNS[-1] > PL + 1.0

# ex:fim-pull: w = 10 cm, d = 1 mm, V = 100 V, eps_r = 3
FORCE = EPS0 * (EPS - 1) * 0.10 * 100.0 ** 2 / (2 * 1.0e-3)
assert abs(FORCE - 8.9e-6) < 0.05e-6

ALT = ("A capacitor seen from the side: two long horizontal plates, the upper marked plus and the lower minus, and a "
       "grey sheet that fills the gap from the middle of the plates out past their right edge. Between the plates "
       "the field lines run straight down, evenly spaced, through the air on the left and through the sheet on the "
       "right. At each end of the plates the lines bulge out in curves. At the right end they leave the edge of the "
       "upper plate, curve out to the right and pass down through the part of the sheet outside the plates at a "
       "slant, then curve back to the lower plate. Minus signs line the top face of the sheet just outside the "
       "plates and plus signs its bottom face, crowded near the edge of the plates. An accent arrow F on the sheet "
       "points left, into the capacitor. A mark d gives the gap.")


@figure("e4-03-pull", size=(FULL, 2.0), alt=ALT)
def pull(c):
    c.view(*VIEW)
    c.polygon([(S0, -0.5), (S1, -0.5), (S1, 0.5), (S0, 0.5)], fill=MATTER, color="ink", width=style.VECTOR)
    for p in LINES:
        for s in (1, -1):
            c.path(p * np.array([1, s]), color="ink", width=style.CTRL)
        if p[-1][1] <= 1e-9 and abs(p[-1][0] - p[0][0]) < 0.05:
            i = len(p) - 2
        else:
            i = len(p) // 2
        head(c, p, i, efield(*p[i]), width=style.CTRL)
        q = p * np.array([1, -1])
        e = efield(*p[i])
        head(c, q, i, (-e[0], e[1]), width=style.CTRL)
    for s in (1, -1):
        y0, y1 = s * 0.5, s * (0.5 + PT)
        c.polygon([(0, y0), (PL, y0), (PL, y1), (0, y1)], fill="ink", color="ink", width=style.VECTOR)
    plus(c, (-0.35, 0.5 + PT + 0.18), 0.09)
    minus(c, (-0.35, -0.5 - PT - 0.18), 0.09)
    for x in SIGNS:
        minus(c, (x, 0.5 + 0.09), 0.06)
        plus(c, (x, -0.5 - 0.09), 0.06)
    # in the part of the sheet outside the plates that no line crosses, 7.3 < x < 8.8
    c.arrow((8.6, 0.22), (7.95, 0.22), color="accent", width=style.CURVE)
    c.label((7.95, 0.22), "F", pos="left", color="accent", gap=2)
    c.label((8.05, -0.24), "\\varepsilon_\\mathrm{r} = 3", pos="center")
    c.path([(-1.25, -0.5), (-1.25, 0.5)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((-1.25, 0.0), "d", pos="left", gap=2)
