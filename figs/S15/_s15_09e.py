"""S15, Chapter 9 (Torque and equilibrium), section 07 (the lab lab:trq-ladder, a ruler ladder) and section 08 (the
misconceptions): the numbers of the text, checked, the model behind the simulated readings, and the shapes that the
figures of the lab share. Run this file to print the numbers. g is \\const{g} = 9.81 m/s^2.

The model of the lab (eq:trq-ruler): a rigid ruler of length L leans on the smooth face of a heavy box on a level
table. Its foot is a distance d from the face, and its top touches the face at the height h, so tan(theta) = h/d,
with theta the angle of the ruler to the table. Its weight (ruler and coins) acts at a distance fL from the foot.
Torques about the foot: F_W h = F_g f d; the force balance gives F_N = F_g and F_{f,s} = F_W. The ruler stays while
F_{f,s} <= mu_s F_N, so at the slip mu_s = f d / h (eq:trq-ruler); with no coins f = 1/2 and mu_s = 1/(2 tan(theta))
(eq:trq-ladder of section 05).

The simulated readings (the text says so, and the caption of fig:trq-lab-plot): a ruler 0.310 m long of 20 g, its
centre of gravity at its middle; two coins of 5 g taped one on the other, their centre 0.040 m (coins low) or 0.270 m
(coins high) from the foot end. For each run the computer drew mu_s from a normal spread about 0.40 with a standard
deviation of 0.015 (the draws are kept below as plain numbers). The foot moves out in steps of 2 mm; the reading d is
the last step at which the ruler stood. h was read with a scatter of about 0.7 mm, to 1 mm. The reader finds f from
the balance point of the ruler on a pencil, read to 1 mm (no kitchen scale is in the kit).
"""

import math
from decimal import ROUND_HALF_UP, Decimal

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

G = 9.81                                                                       # \const{g}

# ------------------------------------------------------------------------------------------- the model
L = 0.310            # m, the ruler from end to end
M_R = 0.020          # kg, the ruler
M_C = 0.010          # kg, two coins of 5 g
A_LOW, A_HIGH = 0.040, 0.270                                                   # m, the coins from the foot end
STEP = 0.002         # m, the foot moves out by 2 mm at a time
MU_MODEL = 0.40
CASES = ("none", "low", "high")
NAMES = {"none": "no coins", "low": "coins low", "high": "coins high"}


def f_true(case):
    """The centre of gravity of ruler and coins, as a fraction of L from the foot."""
    if case == "none":
        return 0.5
    a = A_LOW if case == "low" else A_HIGH
    return (M_R * L / 2 + M_C * a) / (M_R + M_C) / L


def ratio(f, d, h):
    """eq:trq-ruler: the least mu_s that holds the ruler with its foot at d and its top at h."""
    return f * d / h


def height(d):
    return math.sqrt(L * L - d * d)


# the draws of mu_s, one for each run (normal about 0.40, sd 0.015, seed 9150; kept as numbers)
DRAWS = {"none": (0.404, 0.392, 0.406, 0.394, 0.371),
         "low": (0.403, 0.414, 0.403, 0.406, 0.361),
         "high": (0.385, 0.408, 0.393, 0.379, 0.420)}
# the balance points (m from the foot end), read to 1 mm, and the printed f
BALANCE = {"none": 0.155, "low": 0.117, "high": 0.193}
F_PRINT = {k: f"{BALANCE[k] / L:.3f}" for k in CASES}
assert F_PRINT == {"none": "0.500", "low": "0.377", "high": "0.623"}
for k in CASES:
    assert abs(BALANCE[k] - f_true(k) * L) < 0.0005                          # read to the nearest mm
assert f"{f_true('low'):.4f}" == "0.3763" and f"{f_true('high'):.4f}" == "0.6237"
assert f"{100 * f_true('low') * L:.2f}" == "11.67" and f"{100 * f_true('high') * L:.2f}" == "19.33"

# the readings: d and h in m, to 1 mm
READ = {"none": ((0.194, 0.242), (0.190, 0.245), (0.194, 0.242), (0.190, 0.245), (0.184, 0.250)),
        "low": ((0.226, 0.213), (0.228, 0.210), (0.226, 0.213), (0.226, 0.212), (0.214, 0.225)),
        "high": ((0.162, 0.264), (0.168, 0.262), (0.164, 0.264), (0.160, 0.264), (0.172, 0.258))}

# each reading follows from the model: d is the last 2 mm step that holds with the drawn mu_s, h is within 2 mm
for k in CASES:
    f = f_true(k)
    for mu, (d, h) in zip(DRAWS[k], READ[k]):
        n = round(d / STEP)
        assert abs(n * STEP - d) < 1e-9
        assert ratio(f, d, height(d)) <= mu < ratio(f, d + STEP, height(d + STEP))
        assert abs(h - height(d)) <= 0.002
        assert abs(math.hypot(d, h) - L) <= 0.002                            # the check of step 5

# mu_s of each run, from the printed f, d and h, printed to 3 places
MU = {k: tuple(float(f"{ratio(float(F_PRINT[k]), d, h):.3f}") for d, h in READ[k]) for k in CASES}
assert MU == {"none": (0.401, 0.388, 0.401, 0.388, 0.368),
              "low": (0.400, 0.409, 0.400, 0.402, 0.359),
              "high": (0.382, 0.399, 0.387, 0.378, 0.415)}


def result(k):
    """The mean of the five printed values, half their range, and both rounded (half range to one figure)."""
    r = MU[k]
    mean = sum(r) / len(r)
    half = (max(r) - min(r)) / 2
    q = Decimal(f"{max(r):.3f}") - Decimal(f"{min(r):.3f}")                  # exact, from the printed values
    u = float((q / 2).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))    # 0.025 rounds up to 0.03
    return mean, half, round(mean, 2), u


RES = {k: result(k) for k in CASES}
assert [f"{RES[k][0]:.4f}" for k in CASES] == ["0.3892", "0.3940", "0.3922"]
assert [f"{RES[k][1]:.4f}" for k in CASES] == ["0.0165", "0.0250", "0.0185"]
assert [f"{RES[k][2]:.2f} +- {RES[k][3]:.2f}" for k in CASES] == ["0.39 +- 0.02", "0.39 +- 0.03", "0.39 +- 0.02"]
assert f"{sum(MU['none']):.3f}" == "1.946" and f"{sum(MU['low']):.3f}" == "1.970" and f"{sum(MU['high']):.3f}" == "1.961"
assert f"{1.946 / 5:.3f}" == "0.389"

# the slip angles of the means: tan(theta) = f / mu_s
ANG = {k: math.degrees(math.atan(float(F_PRINT[k]) / RES[k][0])) for k in CASES}
assert [f"{ANG[k]:.0f}" for k in CASES] == ["52", "44", "58"]
# the same from the readings h/d
for k, lo, hi in (("none", 51, 54), ("low", 42, 47), ("high", 56, 60)):
    for d, h in READ[k]:
        assert lo <= math.degrees(math.atan(h / d)) <= hi

# the plain-ruler example of the text: the first run
assert f"{0.194 / (2 * 0.242):.3f}" == "0.401" and f"{math.degrees(math.atan(0.242 / 0.194)):.1f}" == "51.3"

# ------------------------------------------------------------------------------------------- the errors
# reading the angle: a protractor to 1 degree, against h and d to 1 mm (the first plain run)
D1, H1 = 0.194, 0.242
TH1 = math.atan(H1 / D1)
MU1 = D1 / (2 * H1)
DMU_ANGLE = MU1 / (math.sin(TH1) * math.cos(TH1)) * math.radians(1.0)
DMU_MM = MU1 * math.hypot(0.001 / D1, 0.001 / H1)
assert f"{DMU_ANGLE:.3f}" == "0.014"
assert f"{DMU_MM:.3f}" == "0.003"

# the steps of 2 mm: the slip lies on average 1 mm beyond the reading, so mu_s reads low by about
DMU_STEP = (L * L / (2 * H1 ** 3)) * 0.001                                      # d(d/2h)/dd = L^2/(2 h^3), times 1 mm
assert f"{DMU_STEP:.3f}" == "0.003"

# the push of the ruler on the box is at most mu_s times the weight of ruler and coins: far too small to slide a
# box of books
F_PUSH = MU_MODEL * (M_R + M_C) * G
assert f"{F_PUSH:.2f}" == "0.12"

# friction at the wall, mu_w: at the slip both ends slide, so F_N + mu_w F_W = F_g, F_{f,s} = F_W = mu_s F_N, and
# F_W (h + mu_w d) = F_g f d. Then the value f d/h that the lab computes is mu_s / (1 + mu_s mu_w (1 - 1/f)).
def with_wall(mu_s, mu_w, f):
    return mu_s / (1 + mu_s * mu_w * (1 - 1 / f))


MU_W = 0.20
WALL = {k: with_wall(MU_MODEL, MU_W, f_true(k)) for k in CASES}
assert [f"{WALL[k]:.2f}" for k in CASES] == ["0.43", "0.46", "0.42"]
assert WALL["low"] > WALL["none"] > WALL["high"] > MU_MODEL
# the plastic sheet is not perfectly smooth either: with mu_w = 0.10 the lab reads a little high
WALL_PLASTIC = {k: with_wall(MU_MODEL, 0.10, f_true(k)) for k in CASES}
assert [f"{WALL_PLASTIC[k]:.2f}" for k in CASES] == ["0.42", "0.43", "0.41"]
# the slip lies up to 2 mm beyond the reading (h falls as d grows), about half of that on average
assert f"{2 * DMU_STEP:.3f}" == "0.007" and f"{0.192 / (2 * height(0.192)):.3f}" == "0.394"
# check the formula against the force and torque balance directly
for k in CASES:
    f, m = f_true(k), WALL[k]
    th = math.atan(f / m)                                                     # f d/h = m at the slip
    d, h = L * math.cos(th), L * math.sin(th)
    fw = 1.0 * f * d / (h + MU_W * d)                                         # F_g = 1
    fn = 1.0 - MU_W * fw
    assert abs(fw - MU_MODEL * fn) < 1e-12

# the thickness of the ruler: its weight acts about 1.5 mm (2.7 mm with coins on the outer face) off the face that
# touches the box, which shortens its lever arm by e sin(theta), so mu_s = f d/h - e/L
for e in (0.0015, 0.0027):
    assert e / L < 0.01

# ------------------------------------------------------------------------------------------- the check answers
CHK = {
    1: f"{0.180 / (2 * 0.250):.2f}",                                         # a plain ruler, d 0.180, h 0.250
    3: f"{math.degrees(math.atan(0.62 / 0.40)):.0f}",                         # f = 0.62, mu_s = 0.40
    5: None,
}
assert CHK[1] == "0.36" and CHK[3] == "57" and f"{0.62 / 0.40:.2f}" == "1.55"
C5 = (0.41, 0.37, 0.43, 0.40, 0.39)
assert f"{sum(C5) / 5:.3f}" == "0.400" and f"{(max(C5) - min(C5)) / 2:.2f}" == "0.03"


# the numbers of the text of section 07 that the lines above do not cover
assert f"{(Decimal('0.401') - Decimal('0.368')) / 2}" == "0.0165"
assert f"{((Decimal('0.401') - Decimal('0.368')) / 2).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)}" == "0.017"
assert f"{round(ANG['high']) - round(ANG['low'])}" == "14"
assert [f"{100 * d:.1f} {100 * h:.1f}" for d, h in READ["none"]][0] == "19.4 24.2"
assert f"{F_PUSH:.3f}" == "0.118"


# ------------------------------------------------------------------------------------------- the shapes
# The drawings use decimetres, so that the hatching of figlib keeps its usual size.
DM = 10.0                                                                     # dm in a metre
T_R = 0.05                                                                    # dm, the drawn thickness of the ruler


def axis_mark(c, p, r=0.05):
    """The axis of the torques: a small white circle with a dot in it (as in _s15_09b)."""
    c.circle(tuple(p), r, color="ink", width=style.CTRL, fill="white")
    c.point(tuple(p), r=1.0)


def ruler(c, foot, theta, length=L * DM, t=T_R, coins=None, ticks=True):
    """A ruler with its lower face from foot at the angle theta (degrees) to the table, thickness t on the upper side.
    coins is the distance of the centre of the coins from the foot (dm), drawn as a small block on the upper face.
    Gives back the unit vector along the ruler and the unit normal to its upper face."""
    u = np.array([math.cos(math.radians(theta)), math.sin(math.radians(theta))])
    n = np.array([-u[1], u[0]])
    a = np.asarray(foot, float)
    b = a + length * u
    c.polygon([tuple(a), tuple(b), tuple(b + t * n), tuple(a + t * n)], fill="series5!20", color="ink",
              width=style.VECTOR)
    if ticks:
        for k in range(1, 30):
            q = a + (0.05 + 0.1 * k) * u + t * n
            c.segment(tuple(q), tuple(q - (0.45 if k % 5 == 0 else 0.25) * t * n), color="ink", width=style.GRID)
    if coins is not None:
        w, tc = 0.24, 0.045
        q0 = a + (coins - w / 2) * u + t * n
        c.polygon([tuple(q0), tuple(q0 + w * u), tuple(q0 + w * u + tc * n), tuple(q0 + tc * n)], fill="series4!40",
                  color="ink", width=style.CTRL)
    return u, n


if __name__ == "__main__":
    for k in CASES:
        mean, half, m, u = RES[k]
        print(f"{NAMES[k]:10s} f_true {f_true(k):.4f} balance {BALANCE[k]} f {F_PRINT[k]} draws {DRAWS[k]}")
        print(f"           readings {READ[k]}")
        print(f"           mu {MU[k]} sum {sum(MU[k]):.3f} mean {mean:.4f} half {half:.4f} -> {m:.2f} +- {u:.2f}"
              f"; slip angle {ANG[k]:.1f} deg; with a wall of mu 0.2: {WALL[k]:.3f}")
    print(f"angle error 1 deg -> {DMU_ANGLE:.4f}; 1 mm -> {DMU_MM:.4f}; 2 mm steps -> {DMU_STEP:.4f}; push {F_PUSH:.3f} N")
    print("chk", CHK)
