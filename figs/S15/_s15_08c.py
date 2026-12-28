"""S15, Chapter 8 (Centre of mass), section 04 (the lab, lab:cmo-plumb) and section 05: the numbers of the text,
checked, and the shapes that the figures of the lab share. Run this file to print the numbers.

The card is the L of ex:cmo-l-shape (_s15_08a: arms 20 cm long and 4 cm wide, the origin at the outer corner, x along
the foot, y up the upright), with its centre of mass at (6.44, 6.44) cm. All lengths are in cm.

- The card: 250 g/m2 (A4 craft card; a cereal box is about the same), so the L of 144 cm2 has a mass of 3.6 g.
- The holes: 1 at (2, 19), near the top of the upright; 2 at (19, 2), near the end of the foot; 3 at (1, 1), near the
  outer corner. The angles between the three lines through the centre of mass are 51 and 64 degrees.
- The paper patch: a square of printer paper (80 g/m2) 7 cm on a side, from (3, 3) to (10, 10), taped on the back
  across the gap with two short pieces of tape on the 1 cm overlaps. It moves the centre of mass by under 0.1 mm.
- The nut of the plumb line: the mass of a steel nut M6 from its ISO 4032 sizes, about 3 g (M8: under 6 g).
- The simulated readings (tbl:cmo-plumb-readings, fig:cmo-plumb-lines): each line is moved sideways from the true
  centre of mass (with the patch) by a random amount with a spread of 0.4 mm (seed 19); the crossings are read to 1 mm.
- The cut corner (fig:cmo-shape, the start of the moving figure cmo-shape): a square 4 cm on a side is cut off the
  end of the foot, so the foot ends at x = 16 cm; the centre of mass moves to (5.0, 7.0) cm. Two plumb lines, from
  hole 1 at (2, 19) and a new hole 4 at (15, 2), cross there.
- The answers of chk:cmo-plumb-lab.
"""

import math
import random

from _s15_08a import L_L, L_W, L_X, L_Y, cm


def f1(x):
    return f"{x:.1f}"


def f2(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------------------------------- the card
assert (L_L, L_W) == (20.0, 4.0) and f2(L_X) == "6.44" and f2(L_Y) == "6.44"
AREA = L_L * L_W + (L_L - L_W) * L_W                     # 144 cm2
GSM_CARD = 250.0                                         # g/m2
M_CARD = AREA * 1e-4 * GSM_CARD                          # 3.6 g
assert AREA == 144.0 and f1(M_CARD) == "3.6"
for _gsm in (200.0, 300.0):                              # thinner and thicker card: 2.9 g to 4.3 g
    assert 2.8 < AREA * 1e-4 * _gsm < 4.4

G0 = (L_X, L_Y)                                          # the computed centre of mass, the bare card
OUTLINE = [(0, 0), (L_L, 0), (L_L, L_W), (L_W, L_W), (L_W, L_L), (0, L_L)]


def outline(cut=0.0):
    """The L, with a square of side `cut` (at most L_W) cut off the outer corner of the end of the foot."""
    if cut <= 0:
        return list(OUTLINE)
    if cut >= L_W:
        return [(0, 0), (L_L - L_W, 0), (L_L - L_W, L_W), (L_W, L_W), (L_W, L_L), (0, L_L)]
    return [(0, 0), (L_L - cut, 0), (L_L - cut, cut), (L_L, cut), (L_L, L_W), (L_W, L_W), (L_W, L_L), (0, L_L)]


def inside(p, poly):
    """True if the point p lies inside the polygon poly (ray casting)."""
    x, y = p
    n, c = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


# ------------------------------------------------------------------------------------------- the holes
HOLES = {1: (2.0, 19.0), 2: (19.0, 2.0), 3: (1.0, 1.0)}


def direction(p, q):
    """The direction of the line from p to q, in degrees from 0 to 180 (a line has no sense)."""
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 180.0


def between(a, b):
    """The angle between two lines of directions a and b, from 0 to 90 degrees."""
    d = abs(a - b) % 180.0
    return min(d, 180.0 - d)


DIRS = {k: direction(h, G0) for k, h in HOLES.items()}
ANG = {(1, 2): between(DIRS[1], DIRS[2]), (1, 3): between(DIRS[1], DIRS[3]), (2, 3): between(DIRS[2], DIRS[3])}
assert f"{ANG[1, 2]:.0f}" == "51" and f"{ANG[1, 3]:.0f}" == "64" and f"{ANG[2, 3]:.0f}" == "64"
assert f"{DIRS[3]:.0f}" == "45"                          # hole 3 lies on the line of symmetry y = x
for _h in HOLES.values():                                # each hole lies on the card, 1 cm or more from each edge
    assert inside(_h, OUTLINE) and min(_h) >= 1.0 and max(_h) <= L_L - 1.0
# two holes 2 cm apart at the top of the upright: the lines meet at only 8 degrees
CLOSE = ((1.0, 19.0), (3.0, 19.0))
ANG_CLOSE = between(direction(CLOSE[0], G0), direction(CLOSE[1], G0))
assert f"{ANG_CLOSE:.0f}" == "8"
# a line moved sideways by 0.5 mm moves the crossing along the other line by 0.5 mm / sin(angle)
assert f"{0.5 / math.sin(math.radians(ANG[1, 2])):.2f}" == "0.64"
assert f"{0.5 / math.sin(math.radians(ANG_CLOSE)):.1f}" == "3.5"

# ------------------------------------------------------------------------------------------- the paper patch
PATCH = (3.0, 10.0)                                      # x and y from 3 to 10 cm
PATCH_SIDE = PATCH[1] - PATCH[0]
GSM_PAPER = 80.0
M_PATCH = PATCH_SIDE ** 2 * 1e-4 * GSM_PAPER             # 0.392 g
C_PATCH = (sum(PATCH) / 2, sum(PATCH) / 2)               # (6.5, 6.5)
assert PATCH_SIDE == 7.0 and f2(M_PATCH) == "0.39" and C_PATCH == (6.5, 6.5)
assert f"{M_PATCH / M_CARD:.2f}" == "0.11"               # about a ninth of the card
_dp = math.hypot(C_PATCH[0] - G0[0], C_PATCH[1] - G0[1])
assert f"{10 * _dp:.2f}" == "0.79"                       # its centre lies 0.8 mm from the centre of the card
SHIFT_PATCH = M_PATCH * _dp / (M_CARD + M_PATCH)         # cm
assert f"{10 * SHIFT_PATCH:.3f}" == "0.077"
# the tape: two pieces 2 cm by 1.9 cm of clear tape (about 65 g/m2), on the overlaps at (3.5, 8) and (8, 3.5)
M_TAPE = 2 * 2.0 * 1.9 * 1e-4 * 65.0
C_TAPE = (5.75, 5.75)
G1 = tuple(cm((M_CARD, M_PATCH, M_TAPE), (g, p, t)) for g, p, t in zip(G0, C_PATCH, C_TAPE))
SHIFT_ALL = math.hypot(G1[0] - G0[0], G1[1] - G0[1])
assert f2(M_TAPE) == "0.05" and 10 * SHIFT_ALL < 0.1 and 10 * SHIFT_PATCH < 0.1
# the same patch placed badly, its centre 5 cm from the centre of the card (chk:cmo-plumb-lab 3)
assert f"{0.39 * 5.0 / (3.6 + 0.39):.2f}" == "0.49"
for _h in HOLES.values():                                # the patch covers no hole
    assert not (PATCH[0] <= _h[0] <= PATCH[1] and PATCH[0] <= _h[1] <= PATCH[1])
assert PATCH[0] < G0[0] < PATCH[1]                       # the patch covers the centre of mass

# ------------------------------------------------------------------------------------------- the pivot and the line
# the steel nut, ISO 4032: width across flats s, height m, hole about the minor diameter; no chamfers (a little high)
RHO_STEEL = 7.85e-3                                      # g/mm3
NUT = {name: (math.sqrt(3) / 2 * s * s - math.pi * d * d / 4) * m * RHO_STEEL
       for name, (s, m, d) in {"M6": (10.0, 5.2, 4.92), "M8": (13.0, 6.8, 6.65)}.items()}
assert f"{NUT['M6']:.0f}" == "3" and 5.0 < NUT["M8"] < 6.0
# the card swings as a pendulum about the pin: T = 2 pi sqrt(k^2 / (g d)), k^2 = I/m about the pin, per unit area
def _rect(x0, x1, y0, y1):
    a = (x1 - x0) * (y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return a, a * ((x1 - x0) ** 2 + (y1 - y0) ** 2) / 12 + a * ((cx - G0[0]) ** 2 + (cy - G0[1]) ** 2)


_a1, _i1 = _rect(0, L_W, 0, L_L)
_a2, _i2 = _rect(L_W, L_L, 0, L_W)
K2_CM = (_i1 + _i2) / (_a1 + _a2)                        # cm2
G_CM = 981.0                                             # \const{g} in cm/s2
PERIOD = {k: 2 * math.pi * math.sqrt((K2_CM + d * d) / (G_CM * d))
          for k, d in ((k, math.hypot(G0[0] - h[0], G0[1] - h[1])) for k, h in HOLES.items())}
assert all(0.8 < T < 0.9 for T in PERIOD.values())       # about once a second
# friction at a pin of radius 0.3 mm, friction coefficient up to 0.5: the card may rest with its centre of mass
# off the vertical through the pin by at most mu r / sqrt(1 + mu^2)
OFF_FRICTION = 0.5 * 0.3 / math.sqrt(1 + 0.5 ** 2)       # mm
assert OFF_FRICTION < 0.2
# the thread leaves the side of the pin, 0.3 mm from the top where the card rests: under half a line width
# parallax: a thread 2 mm in front of the card, seen 10 degrees from square on
assert f"{2.0 * math.tan(math.radians(10)):.2f}" == "0.35"
LINE_WIDTH = (0.5, 1.0)                                  # mm, the thread and the pencil line


# ------------------------------------------------------------------------------------------- simulated readings
def line_through(h, c, off):
    """The line from the hole h towards the point c, moved sideways by `off` (cm): (a point, a unit vector)."""
    dx, dy = c[0] - h[0], c[1] - h[1]
    n = math.hypot(dx, dy)
    u = (dx / n, dy / n)
    return (c[0] - off * u[1], c[1] + off * u[0]), u


def crossing(l1, l2):
    (p, u), (q, v) = l1, l2
    det = -u[0] * v[1] + u[1] * v[0]
    t = (-(q[0] - p[0]) * v[1] + (q[1] - p[1]) * v[0]) / det
    return p[0] + t * u[0], p[1] + t * u[1]


SIGMA = 0.04                                             # cm, the sideways scatter of a line
SEED = 19
_r = random.Random(SEED)
LINES = {k: line_through(HOLES[k], G1, _r.gauss(0.0, SIGMA)) for k in (1, 2, 3)}
PAIRS = ((1, 2), (1, 3), (2, 3))
CROSS = {pq: crossing(LINES[pq[0]], LINES[pq[1]]) for pq in PAIRS}
READ = {pq: tuple(round(v, 1) for v in p) for pq, p in CROSS.items()}
assert READ == {(1, 2): (6.4, 6.5), (1, 3): (6.4, 6.4), (2, 3): (6.5, 6.5)}
for p in CROSS.values():                                 # each lies within 1 mm of the centre, in the gap, on the patch
    assert math.hypot(p[0] - G0[0], p[1] - G0[1]) < 0.12 and min(p) > L_W and max(p) < PATCH[1]
_pts = list(CROSS.values())
SPREAD = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a in _pts for b in _pts)
assert f"{10 * SPREAD:.1f}" == "1.7"                     # the three crossings lie within 2 mm of each other
_xs = [p[0] for p in READ.values()]
_ys = [p[1] for p in READ.values()]
MEAN = (sum(_xs) / 3, sum(_ys) / 3)
HALF = ((max(_xs) - min(_xs)) / 2, (max(_ys) - min(_ys)) / 2)
assert f"{sum(_xs):.1f}" == "19.3" and f"{sum(_ys):.1f}" == "19.4"
assert f2(MEAN[0]) == "6.43" and f2(MEAN[1]) == "6.47" and f2(HALF[0]) == "0.05" and f2(HALF[1]) == "0.05"
assert abs(MEAN[0] - G0[0]) < HALF[0] and abs(MEAN[1] - G0[1]) < HALF[1]   # the computed point lies in both ranges

# ------------------------------------------------------------------------------------------- the cut corner
CUT = 4.0                                                # cm, the side of the square cut off the end of the foot
A_CUT = AREA - CUT * CUT
# by rectangles: the upright (80 cm2 at (2, 10)) and the rest of the foot (48 cm2 at (10, 2))
_fa, _fx = (L_L - L_W - CUT) * L_W, L_W + (L_L - L_W - CUT) / 2
G_CUT = (cm((L_L * L_W, _fa), (L_W / 2, _fx)), cm((L_L * L_W, _fa), (L_L / 2, L_W / 2)))
assert A_CUT == 128.0 and (_fa, _fx) == (48.0, 10.0) and G_CUT == (5.0, 7.0)
assert 80 * 2 + 48 * 10 == 640 and 80 * 10 + 48 * 2 == 896
# as a missing mass: the cut L and the square make the whole L
assert A_CUT * G_CUT[0] + CUT * CUT * (L_L - CUT / 2) == AREA * G0[0] == 928.0
assert A_CUT * G_CUT[1] + CUT * CUT * (CUT / 2) == AREA * G0[1]
MOVE = (G_CUT[0] - G0[0], G_CUT[1] - G0[1])
assert f1(MOVE[0]) == "-1.4" and f1(MOVE[1]) == "0.6" and f1(math.hypot(*MOVE)) == "1.5"
assert G_CUT[0] > L_W and G_CUT[1] > L_W and not inside(G_CUT, outline(CUT))      # still in the gap
# the symmetric cut, off the end of the upright, gives (7.0, 5.0) (chk:cmo-plumb-lab 5)
HOLES_CUT = {1: HOLES[1], 4: (15.0, 2.0)}                # hole 2 is cut away with the square
assert not inside(HOLES[2], outline(CUT)) and inside(HOLES_CUT[4], outline(CUT))
ANG_CUT = between(direction(HOLES_CUT[1], G_CUT), direction(HOLES_CUT[4], G_CUT))
assert f"{ANG_CUT:.0f}" == "49"
_r2 = random.Random(SEED + 1)
LINES_CUT = {k: line_through(h, G_CUT, _r2.gauss(0.0, SIGMA)) for k, h in HOLES_CUT.items()}
CROSS_CUT = crossing(LINES_CUT[1], LINES_CUT[4])
READ_CUT = tuple(round(v, 1) for v in CROSS_CUT)
assert math.hypot(CROSS_CUT[0] - G_CUT[0], CROSS_CUT[1] - G_CUT[1]) < 0.1 and READ_CUT == (5.0, 7.0)

# the start values of the moving figure cmo-shape
SHAPE_START = {"arm length (cm)": L_L, "arm width (cm)": L_W, "cut square side (cm)": CUT,
               "hole A (cm)": HOLES_CUT[1], "hole B (cm)": HOLES_CUT[4], "centre of mass (cm)": G_CUT}


def paper_segments(h, u, polys, step=0.02, back=1.0, ahead=30.0):
    """The parts of the line through h with direction u that lie over paper (inside any of the polygons): a list
    of (start, end) points."""
    segs, cur, prev = [], None, None
    n = int((back + ahead) / step)
    for i in range(n + 1):
        t = -back + i * step
        p = (h[0] + t * u[0], h[1] + t * u[1])
        on = any(inside(p, poly) for poly in polys)
        if on and cur is None:
            cur = p
        if not on and cur is not None:
            segs.append((cur, prev))
            cur = None
        prev = p
    if cur is not None:
        segs.append((cur, prev))
    return segs


PATCH_POLY = [(PATCH[0], PATCH[0]), (PATCH[1], PATCH[0]), (PATCH[1], PATCH[1]), (PATCH[0], PATCH[1])]

# ------------------------------------------------------------------------------------------- the checks
CHK = {
    3: 0.39 * 5.0 / (3.6 + 0.39),                        # cm: a patch 5 cm away moves the centre about 5 mm
    4: ((6.6 + 6.4 + 6.5) / 3, (6.6 - 6.4) / 2, (6.3 + 6.5 + 6.4) / 3, (6.5 - 6.3) / 2),
    5: (G_CUT[1], G_CUT[0]),                             # the cut off the upright: (7.0, 5.0) cm by symmetry
}
assert f"{10 * CHK[3]:.0f}" == "5"
assert tuple(f1(v) for v in CHK[4]) == ("6.5", "0.1", "6.4", "0.1")
assert CHK[5] == (7.0, 5.0)

if __name__ == "__main__":
    print(f"card: area {AREA:.0f} cm2, mass {M_CARD:.2f} g at {GSM_CARD:.0f} g/m2; centre {G0[0]:.3f} cm")
    print("line directions", {k: round(v, 2) for k, v in DIRS.items()}, "angles",
          {k: round(v, 2) for k, v in ANG.items()}, f"close holes {ANG_CLOSE:.2f}")
    print(f"patch: {M_PATCH:.3f} g at {C_PATCH}, {10 * _dp:.2f} mm from the centre, shift {10 * SHIFT_PATCH:.3f} mm;"
          f" tape {M_TAPE:.3f} g, shift with tape {10 * SHIFT_ALL:.3f} mm")
    print("nuts (g)", {k: round(v, 2) for k, v in NUT.items()}, "periods (s)",
          {k: round(v, 3) for k, v in PERIOD.items()}, f"friction offset {OFF_FRICTION:.2f} mm")
    print("crossings", {k: tuple(round(v, 3) for v in p) for k, p in CROSS.items()}, "read", READ)
    print(f"mean ({MEAN[0]:.4f}, {MEAN[1]:.4f}), half range ({HALF[0]:.3f}, {HALF[1]:.3f}),"
          f" spread {10 * SPREAD:.2f} mm")
    print(f"cut corner: centre {G_CUT}, move {MOVE[0]:.3f}, {MOVE[1]:.3f} ({math.hypot(*MOVE):.3f}) cm,"
          f" angle {ANG_CUT:.2f}, crossing {tuple(round(v, 3) for v in CROSS_CUT)} read {READ_CUT}")
    print("cmo-shape start", SHAPE_START)
    print("chk:cmo-plumb-lab", CHK)
