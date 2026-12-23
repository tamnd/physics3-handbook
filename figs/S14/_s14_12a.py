"""S14, Chapter 12, sections index to 3 (part W1): the numbers of index.md, 01-spr-hooke, 02-spr-two-springs and
03-spr-tension, and the drawing helpers of the figures s14-12-* of these sections. Run this file to print every number
that the text gives. g is \\const{g}, 9.81 m/s^2. All values are made up but close to real ones.

TEST SPRING (fig:spr-loads, fig:spr-hooke-graph, the still of the moving figure spr-hooke): a spring of natural length
0.100 m with k = 25 N/m. Loads of 100 g each (weight 0.981 N) stretch it by 0.0392 m each, about 3.9 cm. Below the limit
of proportionality, F_P = 5.5 N (extension 0.220 m), the extension is F/k. Above it the model is
x = F/k + BEND (F - F_P)^2 with BEND = 0.03 m/N^2. The elastic limit is F_E = 6.0 N (extension 0.2475 m). Five loads
(4.905 N) stay below F_P; six loads (5.886 N) lie between F_P and F_E; seven loads (6.867 N) go past F_E, to an extension
of 0.3307 m. When the seven loads come off, the spring goes back along a line of slope k and keeps a permanent extension
of 0.0561 m (BEND times 1.367^2), about 5.6 cm.

FORCEMETER (fig:spr-forcemeter): a scale from 0 to 10 N with k = 100 N/m, so each newton stretches the spring by 1 cm
and the marks are 1 cm apart; a bag of 0.50 kg reads 4.9 N.

K FROM TWO LOADS (ex:spr-k, fig:spr-k-example): 0.200 kg gives a length of 0.150 m and 0.500 kg gives 0.210 m. The
extra weight 2.943 N gives the extra extension 0.060 m, so k = 49.05 N/m, about 49 N/m. The natural length is
0.150 m - 1.962 N / k = 0.110 m.

TWO SPRINGS (ex:spr-two, fig:spr-series-parallel, moving figure spr-series-parallel): two springs of 200 N/m under
10 N. In series each carries 10 N and stretches 0.050 m; the pair stretches 0.100 m, so k = 100 N/m. In parallel each
carries 5 N and both stretch 0.025 m, so k = 400 N/m.

CAR (fig:spr-car): four springs of 30 000 N/m share the load (in parallel: 120 000 N/m). Four people of 300 kg in all
(weight 2943 N) make the car sink by 0.0245 m, about 2.5 cm.

TUG OF WAR (fig:spr-tug): two people pull a light rope at rest with 200 N each; three forcemeters in the rope read 200 N.

PULLEY (fig:spr-pulley): a bucket of 5.0 kg hangs at rest from a rope over a light smooth pulley; a person holds the other
end. The tension is the weight of the bucket, 49.05 N, about 49 N, on both sides; with both parts of the rope
vertical, the support pulls the pulley up with 98.1 N, about 98 N.

BOX (ex:spr-box, fig:spr-box): a rope pulls a 5.0 kg box along a smooth level floor with the acceleration 2.0 m/s^2:
F_T = m a = 10 N. The weight and the normal force are 49.05 N each.

LAMP (ex:spr-lamp, fig:spr-lamp): a lamp of weight 12 N (ex:trd-lamp) hangs from two equal ropes. Each rope is
L = 0.50 m long, rises h = 0.30 m and runs d = 0.40 m (a 3, 4, 5 triangle). Each rope carries half the weight in its
vertical part, so F_T h / L = 6 N and F_T = F_g L / (2 h) = 10 N; the sideways part F_T d / L = 8 N. The scale
drawing uses 2 N per cm: the weight is 6 cm long, and each rope force comes out 5 cm, 10 N. With ropes that rise only
0.10 m over the same length, F_T = 30 N.

OPENING and PREDICT: no numbers (a guitar string is pulled by about 70 N, a usual value for a thin steel string).
"""

import math

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ 01: the test spring
K = 25.0                 # N/m
L0 = 0.100               # m, the natural length
LOAD_M = 0.100           # kg, one load
LOAD_W = LOAD_M * G      # N
F_P = 5.5                # N, the limit of proportionality
F_E = 6.0                # N, the elastic limit
BEND = 0.03              # m/N^2


def extension(F, k=K, fp=F_P, bend=BEND):
    """The extension of the test spring under the load F (going up): F/k to the limit of proportionality, then more."""
    return F / k + (bend * (F - fp) ** 2 if F > fp else 0.0)


X_P = extension(F_P)
X_E = extension(F_E)
LOADS = [n * LOAD_W for n in range(8)]
X_LOADS = [extension(F) for F in LOADS]
X_SEVEN = X_LOADS[7]
X_SET = X_SEVEN - LOADS[7] / K           # the permanent extension after seven loads come off
assert LOADS[5] < F_P < LOADS[6] < F_E < LOADS[7]
assert abs(X_P - 0.220) < 1e-12 and abs(X_E - 0.2475) < 1e-12
assert abs(X_LOADS[1] - 0.03924) < 1e-9

# ------------------------------------------------------------------------------------------------ 01: a forcemeter
FM_K = 100.0             # N/m
FM_MAX = 10.0            # N
FM_BAG = 0.50            # kg
FM_READ = FM_BAG * G
assert abs(1.0 / FM_K - 0.01) < 1e-12 and round(FM_READ, 1) == 4.9

# ------------------------------------------------------------------------------------------------ 01: k from two loads
KX_M = (0.200, 0.500)    # kg
KX_L = (0.150, 0.210)    # m
KX_W = tuple(m * G for m in KX_M)
KX_K = (KX_W[1] - KX_W[0]) / (KX_L[1] - KX_L[0])
KX_L0 = KX_L[0] - KX_W[0] / KX_K
assert round(KX_K) == 49 and abs(KX_L0 - 0.110) < 1e-9
assert abs(KX_L[1] - KX_W[1] / KX_K - KX_L0) < 1e-12

# ------------------------------------------------------------------------------------------------ 02: two springs
TW_K = 200.0             # N/m, each spring
TW_F = 10.0              # N
SER_X1 = TW_F / TW_K
SER_X = 2 * SER_X1
SER_K = TW_F / SER_X
PAR_F1 = TW_F / 2
PAR_X = PAR_F1 / TW_K
PAR_K = TW_F / PAR_X
assert abs(1 / SER_K - (1 / TW_K + 1 / TW_K)) < 1e-12 and PAR_K == 2 * TW_K
assert (round(SER_X, 3), round(PAR_X, 3), SER_K, PAR_K) == (0.1, 0.025, 100.0, 400.0)

CAR_K1 = 30000.0         # N/m, one spring of a car
CAR_KALL = 4 * CAR_K1
CAR_PEOPLE = 300.0       # kg
CAR_SINK = CAR_PEOPLE * G / CAR_KALL

# ------------------------------------------------------------------------------------------------ 03: ropes
TUG_F = 200.0            # N
BUCKET_M = 5.0           # kg
BUCKET_T = BUCKET_M * G
BUCKET_SUPPORT = 2 * BUCKET_T
BOX_M = 5.0              # kg
BOX_A = 2.0              # m/s^2
BOX_T = BOX_M * BOX_A
BOX_W = BOX_M * G
LAMP_W = 12.0            # N, as ex:trd-lamp
ROPE_L, ROPE_H, ROPE_D = 0.50, 0.30, 0.40   # m
assert abs(ROPE_L ** 2 - ROPE_H ** 2 - ROPE_D ** 2) < 1e-12
LAMP_T = LAMP_W * ROPE_L / (2 * ROPE_H)
LAMP_SIDE = LAMP_T * ROPE_D / ROPE_L
LAMP_SCALE = 2.0         # N for each cm of the scale drawing
FLAT_H = 0.10            # m, a flatter rope of the same length
FLAT_T = LAMP_W * ROPE_L / (2 * FLAT_H)
assert abs(LAMP_T - 10.0) < 1e-12 and abs(LAMP_SIDE - 8.0) < 1e-12 and abs(FLAT_T - 30.0) < 1e-12

STRING_T = 70.0          # N, a thin steel guitar string, about


# ------------------------------------------------------------------------------------------------ drawing helpers
def hanger(c, hook, n=1, w=0.16, h=0.055, fill="muted!45"):
    """A stack of n slotted masses on a hanger that hangs from the point `hook`: a short stem, a hook curl and the
    discs, each w wide and h high. Gives back the middle of the stack and its lowest point."""
    hook = np.asarray(hook, float)
    t = np.radians(np.linspace(90, 400, 24))
    r = 0.018
    hc = hook - (0, r)
    c.path([tuple(hc + r * np.array([math.cos(x), math.sin(x)])) for x in t], color="ink", width=style.CTRL)
    top = hook[1] - 2 * r
    stem_end = top - 0.05
    c.path([(hook[0], top), (hook[0], stem_end)], color="ink", width=style.CTRL)
    y = stem_end
    for _ in range(max(n, 1)):
        c.path([(hook[0] - w / 2, y), (hook[0] + w / 2, y), (hook[0] + w / 2, y - h), (hook[0] - w / 2, y - h)],
               color="ink", width=style.CTRL, closed=True, fill=fill)
        y -= h
    return np.array([hook[0], 0.5 * (stem_end + y)]), np.array([hook[0], y])


def bag(c, hook, w=0.22, h=0.24, fill="muted!35"):
    """A shopping bag that hangs from the point `hook` by its handle. Gives back its middle and its lowest point."""
    x, y = hook
    top = y - 0.07
    c.path([(x - 0.06, top), (x - 0.04, y), (x + 0.04, y), (x + 0.06, top)], color="ink", width=style.CTRL)
    c.path([(x - w / 2, top), (x + w / 2, top), (x + 0.45 * w, top - h), (x - 0.45 * w, top - h)], color="ink",
           width=style.VECTOR, closed=True, fill=fill)
    return np.array([x, top - h / 2]), np.array([x, top - h])


def bucket(c, hook, w=0.26, h=0.24, fill="muted!35"):
    """A bucket that hangs from the point `hook` by a curved handle. Gives back its middle and its lowest point."""
    x, y = hook
    top = y - 0.09
    t = np.radians(np.linspace(0, 180, 19))
    c.path([(x + 0.5 * w * math.cos(u), top + 0.09 * math.sin(u)) for u in t], color="ink", width=style.CTRL)
    c.path([(x - w / 2, top), (x + w / 2, top), (x + 0.38 * w, top - h), (x - 0.38 * w, top - h)], color="ink",
           width=style.VECTOR, closed=True, fill=fill)
    return np.array([x, top - h / 2]), np.array([x, top - h])


def forcemeter(c, top, length=0.9, ext=0.3, w=0.16, marks=10, labels=(0, 5, 10), cut=True):
    """A forcemeter (a spring balance) that hangs from a ring at `top`: a tube `length` long and w wide with a scale
    of `marks` equal steps on its right side, a spring inside (when cut is True), a pointer at `ext` of the scale
    (0 to 1), and a rod with a hook that comes out at the bottom. Gives back the point of the hook and the pointer."""
    x, y = top
    r = 0.03
    c.circle((x, y - r), r, color="ink", width=style.CTRL)
    y0 = y - 2 * r
    y1 = y0 - length
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!15")
    s0, s1 = y0 - 0.34, y1 + 0.14          # the scale: zero at s0 (under the unstretched spring), full at s1
    for i in range(marks + 1):
        yy = s0 + (s1 - s0) * i / marks
        big = i % 5 == 0
        c.path([(x + w / 2 - (0.06 if big else 0.035), yy), (x + w / 2, yy)], color="ink", width=style.CONSTR)
    for v in labels:
        yy = s0 + (s1 - s0) * v / marks
        c.label((x + w / 2, yy), f"{v}", pos="right", gap=2, size="footnotesize")
    yp = s0 + (s1 - s0) * ext
    if cut:
        ph.spring(c, (x - 0.01, y0), (x - 0.01, yp), coils=6, width=0.08, lead=0.02)
    c.path([(x - 0.05, yp), (x + w / 2, yp)], color="accent", width=style.VECTOR)
    rod_end = y1 - 0.12
    c.path([(x - 0.01, yp), (x - 0.01, rod_end)], color="ink", width=style.CTRL)
    t = np.radians(np.linspace(90, 400, 24))
    hc = np.array([x - 0.01, rod_end - 0.025])
    c.path([tuple(hc + 0.025 * np.array([math.cos(u), math.sin(u)])) for u in t], color="ink", width=style.CTRL)
    return np.array([x - 0.01, rod_end - 0.05]), np.array([x + w / 2, yp])


def inline_meter(c, p, q, w=0.09, case=0.3):
    """A small forcemeter set into a rope that runs from p to q (along x): a case `case` long in the middle, with
    a dial mark. Gives back the middle of the case."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = (p + q) / 2
    a, b = m - (case / 2, 0), m + (case / 2, 0)
    c.path([tuple(a + (0, w / 2)), tuple(b + (0, w / 2)), tuple(b - (0, w / 2)), tuple(a - (0, w / 2))], color="ink",
           width=style.CTRL, closed=True, fill="muted!25")
    for k in range(1, 6):
        z = a + (k / 6 * case, 0)
        c.path([tuple(z + (0, 0.25 * w)), tuple(z - (0, 0.25 * w))], color="ink", width=style.CONSTR)
    return m


def kid(c, foot, h=1.0, facing=1, lean=0.0, hand_y=0.55):
    """A stick person who pulls on a rope, the feet at `foot`, facing right (1) or left (-1), the body leaning back by
    `lean` (a fraction of h). Both hands hold the rope at the height hand_y * h in front of the body. Gives back the
    front hand."""
    x, y = foot
    s = facing
    hr = 0.11 * h
    hip = np.array([x - s * 0.5 * lean * h, y + 0.46 * h])
    neck = np.array([x - s * lean * h, y + 0.78 * h])
    c.circle(tuple(neck + (-s * 0.02 * h, hr + 0.02 * h)), hr, color="ink", width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color="ink", width=style.CURVE)
    for q in ((x - s * 0.02 * h, y), (x + s * 0.2 * h, y)):
        c.path([tuple(hip), q], color="ink", width=style.CURVE)
    sh = neck - (0, 0.05 * h)
    hand = np.array([x + s * 0.2 * h, y + hand_y * h])
    c.path([tuple(sh), tuple(hand)], color="ink", width=style.CURVE)
    c.path([tuple(sh), tuple(hand - (s * 0.08 * h, 0))], color="ink", width=style.CURVE)
    return hand


if __name__ == "__main__":
    print(f"test spring: k {K} N/m, load {LOAD_W:.4f} N, x per load {LOAD_W / K:.5f} m; F_P {F_P} N at x {X_P:.4f}; "
          f"F_E {F_E} N at x {X_E:.4f}")
    for n, (F, x) in enumerate(zip(LOADS, X_LOADS)):
        print(f"  {n} loads: F {F:.4f} N, x {x:.5f} m, length {L0 + x:.5f} m")
    print(f"  permanent extension after seven loads: {X_SET:.5f} m")
    print(f"forcemeter: k {FM_K} N/m, {100 / FM_K:.2f} cm per newton, full scale {FM_MAX / FM_K:.3f} m; "
          f"bag {FM_BAG} kg reads {FM_READ:.4f} N")
    print(f"k example: weights {KX_W[0]:.4f} N, {KX_W[1]:.4f} N; dF {KX_W[1] - KX_W[0]:.4f} N, dx "
          f"{KX_L[1] - KX_L[0]:.4f} m; k {KX_K:.4f} N/m; L0 {KX_L0:.5f} m")
    print(f"series: each {SER_X1:.4f} m, total {SER_X:.4f} m, k {SER_K:.2f}; parallel: each {PAR_F1} N, x {PAR_X:.4f} "
          f"m, k {PAR_K:.2f}")
    print(f"car: k {CAR_KALL:.0f} N/m, load {CAR_PEOPLE * G:.2f} N, sinks {CAR_SINK:.5f} m")
    print(f"pulley: F_T {BUCKET_T:.4f} N, support {BUCKET_SUPPORT:.4f} N; box: F_T {BOX_T:.4f} N, weight {BOX_W:.4f} N")
    print(f"lamp: F_T {LAMP_T:.4f} N, side part {LAMP_SIDE:.4f} N, vertical part {LAMP_T * ROPE_H / ROPE_L:.4f} N; "
          f"drawing: weight {LAMP_W / LAMP_SCALE:.2f} cm, rope {LAMP_T / LAMP_SCALE:.2f} cm; flat rope {FLAT_T:.4f} N")
