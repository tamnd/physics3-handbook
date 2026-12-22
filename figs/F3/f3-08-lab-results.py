"""F3, Chapter 8, fig:ith-lab-results. The simulated readings of @lab:ith-magnet-box: the flux out of each face.

The readings are made here, as in the program of the lab (seed 2025, numpy default_rng): a point dipole of the moment m
= 0.25 A m^2, tilted 30 degrees from +z toward +x, at r0 = (1.5, 0.5, -1.0) cm in a cube of side 10 cm; the sensor 4 mm
outside each face, on the 5 x 5 centres of cells of 2 cm (Delta A = 4 cm^2); the field of the Earth 50 uT at 60 degrees
below the horizontal, so that a phone lying flat reads B_up = -43.30 uT; a noise of 0.5 uT per reading; an error of the
place of 2 mm in each coordinate along the face; 20 background readings per face with the magnet away; readings rounded
to 0.1 uT. The random numbers are drawn face by face, +x, -x, +y, -y, +z, -z: the 20 background readings, then the
shifts du and dv (5 x 5 each), then the noise (5 x 5). The analysis is that of the text: the mean of the 20 readings of
each face is taken away; sigma = 0.570 uT is the sample deviation of the 20 readings of +z; F5 is the sum of B_n Delta A
on the full grid, F3 the sum on every second point with strips of 3, 4 and 3 cm; u_noise = sqrt((5 sigma Delta A)^2 +
(sigma/sqrt(20) L^2)^2), u_pos = Delta A (2 mm) sqrt(sum |grad B_n|^2) with the gradient from the neighbours, u_grid =
|F5 - F3|/3, and u their sum in quadrature; the net adds the parts of the six faces in quadrature. Asserted, in
microwebers: the face table of the text (F5, F3, u_noise, u_pos, u_grid and u of each face and of the net, to 3
decimals), the net -0.0133 and u = 0.0611, so -0.013(61); sigma, the six backgrounds, the -z readings (16.1 to -496.0
uT, sum -3181.8 uT), the gradient near the middle of -z (about 110 uT/cm), out 1.542 and in -1.555, -z at 35
uncertainties, -2.609 without the background, the model fluxes on the sensor squares (0.930 ... -1.263, net 0.010), each
measured flux within two uncertainties of them and about ten percent below the fluxes on the faces (1.025 ... -1.406,
those of fig:ith-opening), the largest |B| on the squares 603.7 uT (+x) and the largest |B_n| read 550.7 uT, and the
drift test of step 6, two errors of a mean, 0.3 uT. (a) The flux out of each face on the full grid (dots, error bars of
u, 0.010 to 0.039, short beside the dots) and on the coarse grid (open circles, set off to the right), and the net
(accent, its open circle too) with the label -0.013(61) uWb; the thin line is zero. (b) The three parts of the
uncertainty of the net as bars: noise 0.004, place of the sensor 0.056, grid 0.023, and the total 0.061 (accent).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

# ------------------------------------------------------------------------------ the simulation of the lab, seed 2025
SEED = 2025
MU0_4PI = 1e-7                                  # mu_0 / (4 pi), T m / A
L = 0.10                                        # the side of the box
S_DEPTH = 0.004                                 # the sensor 4 mm under the back of the phone
TILT = np.radians(30.0)                         # from +z toward +x
MVEC = 0.25 * np.array([np.sin(TILT), 0.0, np.cos(TILT)])
R0 = np.array([0.015, 0.005, -0.010])
B_UP = -50e-6 * np.sin(np.radians(60.0))        # the vertical part of the field of the Earth
SIGMA = 0.5e-6
SIG_POS = 0.002
N_BG = 20
RES = 0.1e-6
FACES = [("+x", 0, 1), ("-x", 0, -1), ("+y", 1, 1), ("-y", 1, -1), ("+z", 2, 1), ("-z", 2, -1)]
C = np.array([-0.04, -0.02, 0.0, 0.02, 0.04])
DA = 0.02 ** 2
W3 = np.array([0.03, 0.04, 0.03])


def field(p):
    d = p - R0
    r = np.linalg.norm(d, axis=-1)[..., None]
    u = d / r
    return MU0_4PI * (3 * (u @ MVEC)[..., None] * u - MVEC) / r ** 3


def points(ax, sg, u, v, depth=S_DEPTH):
    other = [i for i in range(3) if i != ax]
    p = np.zeros(np.shape(u) + (3,))
    p[..., other[0]] = u
    p[..., other[1]] = v
    p[..., ax] = sg * (L / 2 + depth)
    return p


def bn(ax, sg, u, v, depth=S_DEPTH):
    return sg * field(points(ax, sg, u, v, depth))[..., ax]


def rnd(x):
    return np.round(x / RES) * RES


def simulate(seed=SEED):
    rng = np.random.default_rng(seed)
    u, v = np.meshgrid(C, C, indexing="ij")
    out = []
    for name, ax, sg in FACES:
        bg = rnd(B_UP + SIGMA * rng.standard_normal(N_BG))
        du = SIG_POS * rng.standard_normal(u.shape)
        dv = SIG_POS * rng.standard_normal(u.shape)
        raw = rnd(bn(ax, sg, u + du, v + dv) + B_UP + SIGMA * rng.standard_normal(u.shape))
        out.append(dict(name=name, bg=bg, raw=raw))
    return out


def analyse(out):
    sigma = out[4]["bg"].std(ddof=1)            # the 20 readings at the centre of +z
    res = []
    for f in out:
        b = f["bg"].mean()
        bnr = f["raw"] - b
        f5 = bnr.sum() * DA
        f3 = (bnr[::2, ::2] * np.outer(W3, W3)).sum()
        u_noise = np.hypot(sigma * 5 * DA, sigma / np.sqrt(N_BG) * L * L)
        gu = np.gradient(bnr, 0.02, axis=0)
        gv = np.gradient(bnr, 0.02, axis=1)
        u_pos = DA * SIG_POS * np.sqrt((gu ** 2 + gv ** 2).sum())
        u_grid = abs(f5 - f3) / 3
        res.append(dict(name=f["name"], bg=b, Bn=bnr, g=np.hypot(gu, gv), F5=f5, F3=f3, u_noise=u_noise,
                        u_pos=u_pos, u_grid=u_grid, u=np.sqrt(u_noise ** 2 + u_pos ** 2 + u_grid ** 2)))
    return res, sigma


def model(ax, sg, depth=S_DEPTH, n=500):
    """The flux of the model through the square of side L at `depth` outside the face, by the midpoint rule."""
    cc = (np.arange(n) + 0.5) / n * L - L / 2
    uu, vv = np.meshgrid(cc, cc, indexing="ij")
    return bn(ax, sg, uu, vv, depth).sum() * (L / n) ** 2


OUT = simulate()
RES_, SIG = analyse(OUT)
UW = 1e6                                        # weber to microweber, tesla to microtesla
F5 = np.array([r["F5"] for r in RES_]) * UW
F3 = np.array([r["F3"] for r in RES_]) * UW
PARTS = {k: np.array([r[k] for r in RES_]) * UW for k in ("u_noise", "u_pos", "u_grid", "u")}
NET, NET3 = F5.sum(), F3.sum()
NETU = {k: float(np.sqrt((v ** 2).sum())) for k, v in PARTS.items()}

TABLE = {"+x": (0.932, 0.942, 0.002, 0.039, 0.003, 0.039), "-x": (-0.278, -0.256, 0.002, 0.006, 0.007, 0.010),
         "+y": (0.015, 0.003, 0.002, 0.016, 0.004, 0.016), "-y": (-0.005, 0.004, 0.002, 0.009, 0.003, 0.010),
         "+z": (0.594, 0.542, 0.002, 0.010, 0.018, 0.020), "-z": (-1.273, -1.236, 0.002, 0.034, 0.012, 0.036),
         "net": (-0.013, -0.002, 0.004, 0.056, 0.023, 0.061)}
for i, (name, _, _) in enumerate(FACES):
    got = (F5[i], F3[i], PARTS["u_noise"][i], PARTS["u_pos"][i], PARTS["u_grid"][i], PARTS["u"][i])
    assert all(round(float(g), 3) == t for g, t in zip(got, TABLE[name])), (name, got)
got = (NET, NET3, NETU["u_noise"], NETU["u_pos"], NETU["u_grid"], NETU["u"])
assert all(round(float(g), 3) == t for g, t in zip(got, TABLE["net"])), got
assert abs(NET + 0.0130) < 0.001 and abs(NET3 + 0.002) < 0.001
assert abs(NETU["u_noise"] - 0.0042) < 5e-4 and abs(NETU["u_pos"] - 0.0563) < 5e-4
assert abs(NETU["u_grid"] - 0.0234) < 5e-4 and abs(NETU["u"] - 0.0611) < 5e-4
assert round(abs(NET / NETU["u"]), 1) == 0.2                    # a fifth of an uncertainty from zero
assert abs(SIG * UW - 0.570) < 0.001 and round(float(OUT[4]["bg"].mean()) * UW, 2) == -43.18
assert round(B_UP * UW, 2) == -43.30
BG = [-43.37, -43.40, -43.14, -43.29, -43.18, -43.20]
assert all(abs(r["bg"] * UW - b) < 0.01 for r, b in zip(RES_, BG))
assert round(SIG / np.sqrt(N_BG) * UW, 2) == 0.13 and round(2 * SIG / np.sqrt(N_BG) * UW, 1) == 0.3
assert round(5 * SIG * DA * UW, 4) == 0.0011 and round(SIG / np.sqrt(N_BG) * L * L * UW, 4) == 0.0013
BZM = RES_[5]["Bn"] * UW                                         # the -z readings less the background
assert round(float(BZM[4, 0]), 1) == 16.1 and round(float(BZM.min()), 1) == -496.0
assert round(float(BZM.max()), 1) == 16.1 and round(float(BZM.sum()), 1) == -3181.8
GMID = RES_[5]["g"][1:4, 1:4].max() * UW / 100                    # uT per cm, the inner points of -z
assert 100 < GMID < 120 and round(GMID, -1) == 110 and round(GMID * 0.2, -1) == 20
assert round(float(F5[F5 > 0].sum()), 3) == 1.542 and round(float(F5[F5 < 0].sum()), 3) == -1.555
assert abs(NET) / F5[F5 > 0].sum() < 0.01
assert round(float(F5[5] / PARTS["u"][5])) == -35 and round(float(PARTS["u"][5]), 3) == 0.036
RAW_NET = sum(f["raw"].sum() * DA for f in OUT) * UW
assert abs(RAW_NET + 2.609) < 0.001 and round(RAW_NET, 2) == -2.61
MODEL = np.array([model(ax, sg) for _, ax, sg in FACES]) * UW
assert np.allclose(MODEL, [0.9301, -0.2625, 0.0149, 0.0122, 0.5782, -1.2627], atol=5e-4)
assert abs(MODEL.sum() - 0.0102) < 5e-4 and round(float(MODEL.sum()), 3) == 0.010
assert np.all(np.abs(F5 - MODEL) < 2 * PARTS["u"])                # each face within two uncertainties
ONFACE = np.array([model(ax, sg, depth=0.0) for _, ax, sg in FACES]) * UW
assert np.allclose(ONFACE, [1.025, -0.290, 0.016, 0.013, 0.642, -1.406], atol=5e-4)
assert np.all(np.abs(MODEL / ONFACE - 0.9)[[0, 1, 4, 5]] < 0.015)  # about ten percent smaller on the four big ones
assert np.all((MODEL / ONFACE > 0.88) & (MODEL / ONFACE < 0.96))
CC = np.linspace(-L / 2, L / 2, 201)
UU, VV = np.meshgrid(CC, CC, indexing="ij")
BMAX = [float(np.linalg.norm(field(points(ax, sg, UU, VV)), axis=-1).max()) * UW for _, ax, sg in FACES]
assert round(max(BMAX), 1) == 603.7 and int(np.argmax(BMAX)) == 0 and round(max(BMAX)) == 604
assert round(max(float(np.abs(r["Bn"]).max()) for r in RES_) * UW, 1) == 550.7

ALT = ("Simulated readings, two graphs. (a) The flux out of each face of the box, in microwebers from minus 1.5 to "
       "1, at seven places along the bottom: the faces plus x, minus x, plus y, minus y, plus z and minus z, and the "
       "net. For each face a dot gives the flux on the full grid of 25 points, with a short error bar of its total "
       "uncertainty, at most 0.039, and an open circle just to its right the flux on the coarse grid of 9 points: "
       "plus x about "
       "0.93, minus x minus 0.28, plus y and minus y near zero, plus z 0.59 and minus z minus 1.27. The net, in the "
       "accent colour, is minus 0.013 with an error bar of 0.061 that crosses the thin line of zero; its label reads "
       "minus 0.013(61) microwebers. (b) Four horizontal bars, the parts of the uncertainty of the net flux in "
       "microwebers: the noise 0.004, the place of the sensor 0.056, the grid 0.023, and the total 0.061 in the "
       "accent colour.")

XS = [0, 1, 2, 3, 4, 5, 6.4]                    # the faces and the net


@figure("f3-08-lab-results", size=(FULL, 2.8), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def lab_results(a, b):
    f = ph.Frame(a, (-0.6, 7.0), (-1.5, 1.0), box=(0, 0, 4.6, 3.6))
    f.axes("", "", xticks=XS, yticks=[-1.5, -1.0, -0.5, 0.0, 0.5, 1.0], xticklabels=[""] * 7, grid=False, over=0.2)
    for x, (name, _, _) in zip(XS, FACES):
        a.label(f(x, -1.5), name, pos="below", gap=3.5)
    a.text(f(XS[6], -1.5), "net", pos="below", gap=3.5, color="accent")
    a.path([f(-0.6, 0), f(7.0, 0)], color="muted", width=style.CONSTR)
    f.errorbars(XS[:6], F5, yerr=PARTS["u"], cap=3.0, r=1.6)
    for x, v in zip(XS[:6], F3):
        f.point(x + 0.3, v, r=1.8, hollow=True)
    f.errorbars([XS[6]], [NET], yerr=[NETU["u"]], cap=2.5, r=2.0, color="accent")
    f.point(XS[6] + 0.3, NET3, r=2.0, hollow=True, color="accent")
    a.label(f(XS[6], NET + NETU["u"]), "-0.013(61)\\ \\mu\\mathrm{Wb}", pos="above left", gap=3, color="accent",
            size="footnotesize")
    a.text(f(-0.6, 1.0) + (0, 0.2), "flux out ($\\mu$Wb)", pos="right", gap=4)
    a.caption = "the flux out of each face"

    parts = [("noise", NETU["u_noise"]), ("place of the sensor", NETU["u_pos"]), ("grid", NETU["u_grid"]),
             ("total", NETU["u"])]
    assert [round(v, 3) for _, v in parts] == [0.004, 0.056, 0.023, 0.061]
    g = ph.Frame(b, (0, 0.07), (-0.4, 3.6), box=(0, 0, 4.4, 3.6))
    g.axes("", "", xticks=[0, 0.02, 0.04, 0.06], yticks=(), grid=False, over=0.2)
    for k, (word, v) in enumerate(parts):
        y = 3 - k
        col = "accent" if word == "total" else "muted"
        b.polygon([g(0, y - 0.3), g(v, y - 0.3), g(v, y + 0.05), g(0, y + 0.05)], fill=tint(col, 0.55), color=col,
                  width=style.CONSTR)
        b.label(g(v, y - 0.125), f"{v:.3f}", pos="right", gap=3, size="footnotesize",
                color=col if col == "accent" else "ink")
        b.text(g(0, y + 0.05), word, pos="above right", gap=1.5, color="accent" if word == "total" else "ink")
    b.text(g(0.035, -0.4) + (0, -0.62), "uncertainty of the net flux ($\\mu$Wb)", pos="center")
    b.caption = "the parts of the uncertainty"
