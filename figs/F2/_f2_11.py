"""F2, Chapter 11: the numbers of the chapter on Monte Carlo propagation, shared by its figures.

Every trial of the chapter is simulated, as the text and the captions say. The uniform numbers are those of Python,
random.Random(seed).random(), the generator MT19937; numpy's RandomState([seed]) gives the same numbers in blocks, and
uniforms() draws them so. A normal draw takes two uniform numbers U1, U2 in turn and gives the pair
cos(2 pi U1) sqrt(-2 ln(1 - U2)) and sin(2 pi U1) sqrt(-2 ln(1 - U2)), the Box-Muller rule in the order of Python's
random.gauss(); normals() draws them so. The moving figures of the chapter draw the same streams in JavaScript.

summary() gives the estimate, the standard uncertainty and the two 95 percent coverage intervals of JCGM 101 from M
model values. Each figure checks its own numbers; run this file to check the numbers that the text prints.
"""

import functools
import math
import os

import numpy as np

_VOL = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
P95 = 0.95
DEG = math.pi / 180


# ---- the streams ----
@functools.lru_cache(maxsize=None)
def uniforms(seed, n):
    """The first n numbers of random.Random(seed).random()."""
    return np.random.RandomState([seed]).random_sample(n)


@functools.lru_cache(maxsize=None)
def normals(seed, n):
    """n standard normal draws from the first n uniform numbers of the seed, two from each pair, as random.gauss()."""
    u = uniforms(seed, n)
    a, g = 2 * math.pi * u[0::2], np.sqrt(-2 * np.log(1 - u[1::2]))
    z = np.empty(n)
    z[0::2], z[1::2] = np.cos(a) * g, np.sin(a) * g
    return z


def coverage(s, p=P95):
    """The indices of JCGM 101, 7.7.2, for M sorted values: q, and r of the probabilistically symmetric interval."""
    m = len(s)
    q = int(p * m + 0.5)
    r = (m - q) // 2 if (m - q) % 2 == 0 else (m - q + 1) // 2
    return q, r


def summary(y, p=P95):
    """The estimate (the mean), the standard uncertainty (the standard deviation, with M - 1), the probabilistically
    symmetric and the shortest 100p percent coverage intervals of the values y, as in JCGM 101, 7.5 to 7.7."""
    s = np.sort(np.asarray(y, dtype=float))
    m = len(s)
    q, r = coverage(s, p)
    j = int(np.argmin(s[q:] - s[:m - q]))
    return {"M": m, "mean": float(s.mean()), "sd": float(s.std(ddof=1)), "q": q, "r": r,
            "sym": (float(s[r - 1]), float(s[r + q - 1])), "short": (float(s[j]), float(s[j + q])),
            "median": float(np.median(s)), "sorted": s}


def tolerance(u, ndig=2):
    """The numerical tolerance of JCGM 101, 7.9.2: write u as c 10^l with c of ndig digits, and take 10^l / 2."""
    ell = math.floor(math.log10(abs(u))) - (ndig - 1)
    if round(u / 10 ** ell) >= 10 ** ndig:
        ell += 1
    return 0.5 * 10 ** ell


def hist(y, lo, hi, nbins):
    """The histogram of y as a density over nbins equal cells from lo to hi (values outside are counted in M)."""
    c, _ = np.histogram(y, bins=nbins, range=(lo, hi))
    w = (hi - lo) / nbins
    return [float(v) / (len(y) * w) for v in c]


def gauss_pdf(x, mu, s):
    return math.exp(-0.5 * ((x - mu) / s) ** 2) / (s * math.sqrt(2 * math.pi))


# ---- the tower (opening, sec:mcp-coverage, sec:mcp-nonlinear) ----
TW_D, TW_UD = 10.00, 0.02        # the distance to the foot, in m, and its u (normal)
TW_UTH = 1.0                     # u of the angle of sight, in degrees (normal)
TW_SEED = 1101
M6 = 10 ** 6


def tower_law(theta):
    """The height, its u by the law of propagation, and the 95 percent interval y -+ 1.96 u (k for the normal)."""
    t = theta * DEG
    h = TW_D * math.tan(t)
    cd, ct = math.tan(t), TW_D / math.cos(t) ** 2
    u = math.hypot(cd * TW_UD, ct * TW_UTH * DEG)
    return {"h": h, "u": u, "ud": cd * TW_UD, "ut": ct * TW_UTH * DEG, "int": (h - 1.959964 * u, h + 1.959964 * u)}


@functools.lru_cache(maxsize=None)
def tower_values(theta, m=M6):
    z = normals(TW_SEED, 2 * m)
    return TW_D + TW_UD * z[0::2], (theta + TW_UTH * z[1::2]) * DEG


@functools.lru_cache(maxsize=None)
def tower(theta, m=M6):
    d, t = tower_values(theta, m)
    return summary(d * np.tan(t))


def tower_y(theta, m=M6):
    d, t = tower_values(theta, m)
    return d * np.tan(t)


def adaptive(y, batch=10 ** 4, ndig=2):
    """The adaptive procedure of JCGM 101, 7.9.4, on consecutive batches of y: the number h of batches at the stop,
    the standard deviations of the four averages, and the tolerance."""
    stats, hist = [], []
    for h in range(1, len(y) // batch + 1):
        s = summary(y[(h - 1) * batch:h * batch])
        stats.append((s["mean"], s["sd"], s["sym"][0], s["sym"][1]))
        if h == 1:
            continue
        a = np.array(stats)
        sdev = a.std(axis=0, ddof=1) / math.sqrt(h)
        delta = tolerance(float(np.std(y[:h * batch], ddof=1)), ndig)
        hist.append((h, float(a[:, 0].mean()), [float(2 * v) for v in sdev], delta))
        if np.all(2 * sdev <= delta):
            return {"h": h, "M": h * batch, "s": [float(v) for v in sdev], "delta": delta, "stats": a,
                    "hist": hist}
    raise ValueError("not stable")


# ---- two resistors in series (sec:mcp-idea) ----
RS_LO, RS_HI = 99.0, 101.0       # each resistor lies in this range, rectangular, in ohm
RS_SEED = 1102


@functools.lru_cache(maxsize=None)
def resistors(m=M6):
    u = uniforms(RS_SEED, 2 * m)
    r1, r2 = RS_LO + (RS_HI - RS_LO) * u[0::2], RS_LO + (RS_HI - RS_LO) * u[1::2]
    return summary(r1 + r2), r1, r2


RS_U = math.sqrt(2) * (RS_HI - RS_LO) / 2 / math.sqrt(3)       # the law: u of the sum
RS_HALF = (RS_HI - RS_LO) * (1 - math.sqrt(0.05))            # the exact half-width of the 95 percent interval


# ---- random numbers into draws (sec:mcp-method) ----
DR_N = 10 ** 5
DR_SEEDS = (1103, 1104, 1105)


@functools.lru_cache(maxsize=None)
def draws():
    """10^5 draws each: a rectangle on [-1, 1], a triangle on [-1, 1] from two uniforms, a standard normal."""
    rect = -1 + 2 * uniforms(DR_SEEDS[0], DR_N)
    u = uniforms(DR_SEEDS[1], 2 * DR_N)
    tri = -1 + (u[0::2] + u[1::2])
    nrm = normals(DR_SEEDS[2], DR_N)
    return rect, tri, nrm


EX_U = 0.731                      # the uniform number of the rectangular draw of the worked example
EX_U1, EX_U2 = 0.120, 0.731       # the two uniform numbers of its normal draws


def box_muller(u1, u2):
    a, g = 2 * math.pi * u1, math.sqrt(-2 * math.log(1 - u2))
    return math.cos(a) * g, math.sin(a) * g


# ---- the sound intensity from a level (sec:mcp-coverage, moving figure mcp-two-intervals) ----
SI_UL = 3.0                       # u of the level difference, in dB
SI_SEED, SI_M = 1131, 10 ** 5


@functools.lru_cache(maxsize=None)
def intensity_z():
    return normals(SI_SEED, SI_M)


@functools.lru_cache(maxsize=None)
def intensity(ul=SI_UL):
    return summary(10 ** (ul * intensity_z() / 10))


# ---- the speed of the ball of Chapter 6, from a short time (sec:mcp-nonlinear) ----
SP_S, SP_T, SP_UT = 1.00, 0.050, 0.010        # the path in m, taken as exact, and the time in s with its u (normal)
SP_SEEDS = (1140, 1141, 1142, 1143, 1144, 1145)


@functools.lru_cache(maxsize=None)
def speed_values(seed=SP_SEEDS[0], m=M6):
    return SP_S / (SP_T + SP_UT * normals(seed, m))


@functools.lru_cache(maxsize=None)
def speed(seed=SP_SEEDS[0], m=M6):
    return summary(speed_values(seed, m))


SP_V = SP_S / SP_T
SP_U = SP_S * SP_UT / SP_T ** 2


# ---- the coin of Chapter 7 (sec:mcp-correlated) ----
CN_D, CN_H, CN_M = 21.21, 1.95, 5.000          # mm, mm, g
CN_U0 = 0.02 / math.sqrt(3)                     # the zero of the caliper, shared, mm
CN_UR = 0.005 / math.sqrt(3)                    # the display, each reading, mm
CN_UL = math.hypot(CN_U0, CN_UR)                # u(D) = u(H)
CN_COV = CN_U0 ** 2
CN_R = CN_COV / CN_UL ** 2
CN_UM = 0.005


def coin_rho(m, d, h):
    return 4 * m / (math.pi * d ** 2 * h) * 1000       # g/cm^3 from g and mm


CN_RHO = coin_rho(CN_M, CN_D, CN_H)


def coin_law(r):
    ur2 = (CN_UM / CN_M) ** 2 + (2 * CN_UL / CN_D) ** 2 + (CN_UL / CN_H) ** 2 + 2 * 2 * r * CN_UL ** 2 / (CN_D * CN_H)
    return CN_RHO * math.sqrt(ur2)


@functools.lru_cache(maxsize=None)
def coin_pairs(r, m=M6):
    """D, H and m from normal draws, D and H with the correlation r, by eq:mcp-pairs."""
    z = normals(1150, 4 * m).reshape(m, 4)
    d = CN_D + CN_UL * z[:, 0]
    h = CN_H + CN_UL * (r * z[:, 0] + math.sqrt(1 - r * r) * z[:, 1])
    mm = CN_M + CN_UM * z[:, 2]
    return d, h, mm


@functools.lru_cache(maxsize=None)
def coin(r, m=M6):
    d, h, mm = coin_pairs(r, m)
    return summary(4 * mm / (math.pi * d ** 2 * h) * 1000)


@functools.lru_cache(maxsize=None)
def coin_shared_values(m=M6):
    """The shared zero of the caliper as an input of its own: three rectangles, and the mass normal."""
    u = uniforms(1151, 3 * m).reshape(m, 3)
    z0 = -0.02 + 0.04 * u[:, 0]
    d = CN_D - z0 - (-0.005 + 0.01 * u[:, 1])
    h = CN_H - z0 - (-0.005 + 0.01 * u[:, 2])
    mm = CN_M + CN_UM * normals(1152, m)
    return d, h, mm


@functools.lru_cache(maxsize=None)
def coin_shared(m=M6):
    d, h, mm = coin_shared_values(m)
    return summary(4 * mm / (math.pi * d ** 2 * h) * 1000)


# ---- validation (sec:mcp-validation): the additive examples of JCGM 101, 9.2, run again here ----
@functools.lru_cache(maxsize=None)
def additive(wide, m=M6):
    """Y = X1 + X2 + X3 + X4, each X rectangular with the standard deviation 1, or 10 for X4 when wide."""
    u = uniforms(1162 if wide else 1161, 4 * m).reshape(m, 4)
    x = math.sqrt(3) * (2 * u - 1)
    if wide:
        x[:, 3] *= 10
    return summary(x.sum(axis=1))


AD_EXACT = 2 * math.sqrt(3) * (2 - 0.6 ** 0.25)      # JCGM 101, 9.2.3.2: the exact half-width, same widths
# the published results of JCGM 101, tables 3 and 4, and table 8 (comparison loss, x1 = 0), in units of 10^-6
JC_RECT = {"guf": (-3.92, 3.92), "mcm": (-3.88, 3.88), "u": 2.00, "delta": 0.05}
JC_WIDE = {"guf": (-19.9, 19.9), "mcm": (-17.0, 17.0), "u": 10.1, "delta": 0.5}
JC_LOSS = {"y_guf": 0, "u_guf": 0, "y_mcm": 50, "u_mcm": 50, "short": (0, 150)}


def validate(y, u, lo, hi, ndig=2, k=1.959964):
    """d_low and d_high of JCGM 101, 8.1.3, and the tolerance; the law's interval is y -+ k u."""
    delta = tolerance(u, ndig)
    dl, dh = abs(y - k * u - lo), abs(y + k * u - hi)
    return {"delta": delta, "dlow": dl, "dhigh": dh, "ok": dl <= delta and dh <= delta}


# ---- the pendulum of Chapter 5 with the covariance of Chapter 7 (sec:mcp-milestone-lab) ----
PN = {"l": 0.7040, "d": 0.0960, "T": 1.800226, "th": 0.120, "rg2": 0.002602, "cb": 1.000606}
PN_HALF = {"end": 0.0005, "tape": 0.0005, "bal": 0.002, "clock": 1.800 * 50e-6, "th": 0.010,
           "rg2": math.sqrt(3) * 0.2 * 0.002602, "cb": math.sqrt(3) * 0.000303}
PN_ST = 0.1109e-3          # s of the mean period, Type A with 4 degrees of freedom
PN_NU = 4


def pendulum_g(l, d, T, th, rg2, cb):
    L = l + d
    return 4 * math.pi ** 2 * L / T ** 2 * (1 + rg2 / L ** 2) * (1 + th ** 2 / 16) ** 2 * cb


PN_G = pendulum_g(**PN)
PN_U = {"l": math.sqrt(2 * PN_HALF["end"] ** 2 / 3 + PN_HALF["tape"] ** 2 / 3),
        "d": math.sqrt(PN_HALF["bal"] ** 2 / 3 + 2 * PN_HALF["end"] ** 2 / 3 + PN_HALF["tape"] ** 2 / 3),
        "T": math.hypot(PN_ST, PN_HALF["clock"] / math.sqrt(3)), "th": PN_HALF["th"] / math.sqrt(3),
        "rg2": 0.2 * PN["rg2"], "cb": 0.000303}


def _partial(k, h=1e-7):
    a, b = dict(PN), dict(PN)
    a[k] += h * max(1e-3, abs(PN[k]))
    b[k] -= h * max(1e-3, abs(PN[k]))
    return (pendulum_g(**a) - pendulum_g(**b)) / (a[k] - b[k])


PN_C = {k: _partial(k) for k in PN}
PN_COV = PN_HALF["tape"] ** 2 / 3           # u(l, d): the class of the one tape
# the law as Chapter 5 evaluated it, by a step of +u in each input (eq:bdg-step), and the cross term of Chapter 7
PN_STEP = {k: pendulum_g(**{**PN, k: PN[k] + PN_U[k]}) - PN_G for k in PN}
PN_UC0 = math.sqrt(sum(v ** 2 for v in PN_STEP.values()))
PN_UC = math.sqrt(PN_UC0 ** 2 + 2 * PN_C["l"] * PN_C["d"] * PN_COV)


def pendulum_values(m=M6, rg2_shape="rect"):
    """The m simulated values of g: the first m trials of the streams 1171 to 1178."""
    tape = -PN_HALF["tape"] + 2 * PN_HALF["tape"] * uniforms(1171, m)
    e = uniforms(1172, 2 * m).reshape(m, 2)
    l = PN["l"] + (2 * e - 1).sum(axis=1) * PN_HALF["end"] + tape
    b = uniforms(1173, 3 * m).reshape(m, 3)
    d = PN["d"] + (2 * b[:, 0] - 1) * PN_HALF["bal"] + (2 * b[:, 1:] - 1).sum(axis=1) * PN_HALF["end"] + tape
    z = normals(1174, 6 * m).reshape(m, 6)
    t4 = z[:, 0] / np.sqrt((z[:, 1:5] ** 2).sum(axis=1) / PN_NU)
    T = PN["T"] + PN_ST * t4 + (2 * uniforms(1175, m) - 1) * PN_HALF["clock"]
    th = PN["th"] + (2 * uniforms(1176, m) - 1) * PN_HALF["th"]
    if rg2_shape == "rect":
        rg2 = PN["rg2"] + (2 * uniforms(1177, m) - 1) * PN_HALF["rg2"]
    else:
        rg2 = PN["rg2"] + PN_U["rg2"] * normals(1177, m)
    cb = PN["cb"] + (2 * uniforms(1178, m) - 1) * PN_HALF["cb"]
    L = l + d
    return 4 * math.pi ** 2 * L / T ** 2 * (1 + rg2 / L ** 2) * (1 + th ** 2 / 16) ** 2 * cb


@functools.lru_cache(maxsize=None)
def pendulum(m=M6, rg2_shape="rect"):
    return summary(pendulum_values(m, rg2_shape))


# ---- exercises ----
SPH_D, SPH_UD, SPH_SEED, SPH_M = 10.0, 1.0, 1180, 10 ** 4


@functools.lru_cache(maxsize=None)
def sphere():
    return summary(math.pi * (SPH_D + SPH_UD * normals(SPH_SEED, SPH_M)) ** 3 / 6)


SPH_V = math.pi * SPH_D ** 3 / 6
SPH_U = 3 * SPH_V * SPH_UD / SPH_D

SPN_L, SPN_UL, SPN_T, SPN_UT = 0.250, 0.002, 1.00, 0.05


@functools.lru_cache(maxsize=None)
def short_pendulum(m=M6):
    z = normals(1181, 2 * m)
    return summary(4 * math.pi ** 2 * (SPN_L + SPN_UL * z[0::2]) / (SPN_T + SPN_UT * z[1::2]) ** 2)


SPN_G = 4 * math.pi ** 2 * SPN_L / SPN_T ** 2
SPN_U = SPN_G * math.hypot(SPN_UL / SPN_L, 2 * SPN_UT / SPN_T)


@functools.lru_cache(maxsize=None)
def square(m=M6):
    return summary(normals(1182, m) ** 2)


def lcg(a=5, c=1, mod=256, x0=0):
    x, out = x0, []
    for _ in range(mod):
        out.append(x)
        x = (a * x + c) % mod
    return out


def randu_planes(n=30000, x0=1):
    """The whole numbers (x_{k+2} - 6 x_{k+1} + 9 x_k) / 2^31 over n triples of RANDU, x_{k+1} = 65539 x_k mod 2^31:
    each triple lies on the plane of its number."""
    xs, x = [], x0
    for _ in range(n + 2):
        xs.append(x)
        x = 65539 * x % 2 ** 31
    v = [xs[k + 2] - 6 * xs[k + 1] + 9 * xs[k] for k in range(n)]
    assert all(t % 2 ** 31 == 0 for t in v)
    return sorted({t // 2 ** 31 for t in v})


ANG = list(range(10, 90, 5))


def angle_rel():
    """The relative u of the height against the angle, by the law and by 10^5 trials of the tower stream."""
    law = [tower_law(a)["u"] / tower_law(a)["h"] for a in ANG]
    mc = [tower(a, 10 ** 5)["sd"] / tower(a, 10 ** 5)["mean"] for a in ANG]
    return law, mc


# ---- drawing, shared by the figures ----
K95 = 1.959964


def steps(c, f, dens, lo, w, color="accent", k=0.65, dash="solid"):
    """A histogram drawn as a density in the frame f: the outline of the cells of width w from lo, filled with a
    tint of the colour, or only the outline when k is None."""
    from phb.figlib import style, tint
    pts = [f(lo, 0)]
    for i, h in enumerate(dens):
        pts += [f(lo + i * w, h), f(lo + (i + 1) * w, h)]
    pts.append(f(lo + len(dens) * w, 0))
    if k is None:
        c.polyline(pts, color=color, width=style.VECTOR, dash=dash)
    else:
        c.polygon(pts, color=color, width=style.CONSTR, fill=tint(color, k), dash=dash)


def law_curve(f, mu, s, lo, hi):
    """The normal density of the law of propagation, mean mu and standard deviation s, from lo to hi."""
    from phb.figlib import style
    f.curve(lambda x: gauss_pdf(x, mu, s), lo, hi, color="ink", width=style.CURVE, n=300)


def ibar(c, f, lo, hi, row, text, color="ink", step=0.17, top=0.27):
    """A coverage interval from lo to hi as a bar with end marks under the frame f, below the numbers of its x axis;
    row 0 is the first. The name of the interval stands at the right end."""
    from phb.figlib import style
    y = f.box[1] - top - step * row
    p, q = (float(f(lo, 0)[0]), y), (float(f(hi, 0)[0]), y)
    c.segment(p, q, color=color, width=style.VECTOR)
    for x in (p[0], q[0]):
        c.segment((x, y - 0.04), (x, y + 0.04), color=color, width=style.VECTOR)
    c.label(q, text, pos="right", gap=3)


def logticks(c, f, ticks, axis):
    """Ticks with their numbers on a logarithmic axis of a frame whose data are log10 values."""
    for t in ticks:
        lab = f"{t:g}"
        if axis == "x":
            p = f(math.log10(t), f.yr[0])
            c.tick(p, (0, 1))
            c.label(p, lab, pos="below", size="footnotesize", gap=2.6, tick=True)
        else:
            p = f(f.xr[0], math.log10(t))
            c.tick(p, (1, 0))
            c.label(p, lab, pos="left", size="footnotesize", gap=2.6, tick=True)


if __name__ == "__main__":
    import json

    def show(name, s):
        print(name, json.dumps({k: v for k, v in s.items() if k != "sorted"}))

    print("tower law 80", tower_law(80))
    for a in (30, 60, 80):
        show(f"tower {a}", tower(a))
        print("  law", tower_law(a), "validate", validate(tower_law(a)["h"], tower_law(a)["u"], *tower(a)["sym"]))
    ad = adaptive(tower_y(80))
    print("adaptive", ad["h"], ad["M"], ad["s"], ad["delta"])
    for m in (100, 10 ** 4):
        show(f"tower 80 M={m}", summary(tower_y(80)[:m]))
    s, r1, r2 = resistors()
    show("resistors", s)
    print("  law u", RS_U, "1.96u", 1.959964 * RS_U, "exact half", RS_HALF, "r1 mean sd", r1.mean(), r1.std(ddof=1))
    rect, tri, nrm = draws()
    print("draws", [(float(v.mean()), float(v.std(ddof=1))) for v in (rect, tri, nrm)])
    print("example rect", 99 + 2 * EX_U, "normal", box_muller(EX_U1, EX_U2))
    show("intensity 3 dB", intensity())
    print("  law u", math.log(10) / 10 * SI_UL)
    for ul in (0.2, 1.0, 2.0, 4.0):
        show(f"intensity {ul}", intensity(ul))
    for sd in SP_SEEDS:
        show(f"speed {sd}", speed(sd))
    print("  law", SP_V, SP_U)
    print("coin law", CN_RHO, coin_law(CN_R), coin_law(0), "r", CN_R)
    show("coin r", coin(CN_R))
    show("coin 0", coin(0.0))
    show("coin shared", coin_shared())
    show("additive same", additive(False))
    print("  validate", validate(0, 2.0, *additive(False)["sym"]))
    show("additive wide", additive(True))
    wsym = additive(True)["sym"]
    print("  validate", validate(0, math.sqrt(103), *wsym), validate(0, math.sqrt(103), *wsym, ndig=1))
    print("  exact", AD_EXACT, "law wide u", math.sqrt(3 + 100), 1.959964 * math.sqrt(103))
    print("pendulum", PN_G, PN_U, PN_C, PN_STEP, "uc0", PN_UC0, "uc", PN_UC)
    p = pendulum()
    show("pendulum mc", p)
    print("  validate", validate(PN_G, PN_UC, *p["sym"]), validate(PN_G, PN_UC, *p["sym"], ndig=1))
    show("pendulum gauss rg2", pendulum(rg2_shape="normal"))
    show("sphere", sphere())
    print("  law", SPH_V, SPH_U)
    show("short pendulum", short_pendulum())
    print("  law", SPN_G, SPN_U)
    show("square", square())
    xs = lcg()
    print("lcg lines", sorted({(5 * x + 1 - y) // 256 for x, y in zip(xs, xs[1:] + xs[:1])}))
    print("randu", randu_planes())
    law, mc = angle_rel()
    print("angle", [(a, round(l, 5), round(m, 5)) for a, l, m in zip(ANG, law, mc)])
