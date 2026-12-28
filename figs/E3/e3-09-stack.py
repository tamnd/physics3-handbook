"""E3, Chapter 9, fig:fpi-stack. A quarter-wave stack of titanium dioxide (nH = 2.35) and silica (nL = 1.46) on glass
(ns = 1.52), made for lambda_0 = 550 nm.

(a) A sketch: two pairs of films, H outside, drawn with the thicknesses in their true ratio, 58.5 : 94.2 nm
(lambda_0 / 4n, asserted), on glass, with air above. The light comes from the upper left at 40 degrees (slanted so
that the beams stay apart; the text takes it along the normal) and is refracted at each boundary by Snell's law with
the drawn indices. At each of the five boundaries a part is reflected; it goes back up along the mirror image of the
path down and leaves the top face parallel to the first reflection. The reflected beams are drawn as waves in air,
all with the same phase along each wavefront across them (one wavefront dotted): at lambda_0, along the normal, each
reflection leaves with a half turn, so all the beams are in step (der:fpi-quarter). The phases on the slanted
sketch show this result; they are not computed for 40 degrees.

(b) The reflectance at 550 nm, along the normal, against the number of pairs N from 0 (bare glass) to 10, computed
with the matrices of _e3_09b (the same as calc.py) and equal to eq:fpi-stack: 0.043, 0.354, 0.675, 0.978 and 0.9998
for N = 0, 1, 2, 5 and 10 (asserted in _e3_09b), with 0.860, 0.943, 0.991, 0.997, 0.999 and 0.9995 between. Each
value is a dot; the values of the caption are written beside their dots, since those near 1 are too close to read
off the axis.
"""

import math

import numpy as np

from _e3_09b import N_H, N_L, N_S, R_PAIRS, W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

DH = 0.36                                    # the drawn thickness of an H film
DLL = DH * N_H / N_L                         # and of an L film, in the true ratio
assert abs(DLL / DH - 94.2 / 58.5) < 0.01
FILMS = [(N_H, DH), (N_L, DLL)] * 2
T_AIR = 40.0
X_IN = 0.4
X1 = 3.6                                     # the right end of the layers
TOP = 1.25
WL, AMP = 0.3, 0.035


def path_down():
    """The points where the light meets the boundaries, and the slant of each film (tan of the angle)."""
    s = math.sin(math.radians(T_AIR))
    pts = [np.array([X_IN, 0.0])]
    tans = []
    for n, d in FILMS:
        t = math.tan(math.asin(s / n))
        tans.append(t)
        pts.append(pts[-1] + (d * t, -d))
    return pts, tans


PTS, TANS = path_down()
EXITS = [PTS[0][0] + 2 * sum(d * t for (_, d), t in zip(FILMS[:k], TANS[:k])) for k in range(len(PTS))]

ALT = ("Two panels. (a) A sketch of four thin films on glass, with air above: titanium dioxide 58.5 nanometres "
       "thick, silica 94.2 nanometres thick, then again titanium dioxide and silica. A ray comes down from the upper "
       "left and is bent at each boundary. At each of the five boundaries part of the light is reflected and leaves "
       "the top face, so five parallel beams go up to the right. They are drawn as waves, and their crests line up "
       "across all five beams along a dotted line: they leave in step. (b) The reflectance at 550 nanometres, from 0 "
       "to 1, against the number of pairs N from 0 to 10, as dots: 0.043 for bare glass at N = 0, then 0.354, "
       "0.675, 0.86, 0.94, and 0.978 at N = 5, rising to 0.9998 at N = 10, close to the line R = 1.")


def wave(c, p0, u, ref, q0, q1):
    """A sine wave along the ray from p0 in the direction u; its phase is measured along u from the point ref."""
    nrm = np.array([-u[1], u[0]])
    s0 = float(np.dot(p0 - ref, u))
    qs = np.linspace(q0, q1, 121)
    c.path([p0 + (q - s0) * u + AMP * math.sin(2 * math.pi * q / WL) * nrm for q in qs], color="accent",
           width=style.VECTOR)


@figure("e3-09-stack", size=(W(1.0), 2.4), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def stack_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the layers
    ys = [0.0]
    for _, d in FILMS:
        ys.append(ys[-1] - d)
    yg = ys[-1] - 0.45
    a.region([(-0.2, ys[-1]), (X1, ys[-1]), (X1, yg), (-0.2, yg)], color="muted", k=0.85)
    for k, (n, _) in enumerate(FILMS):
        a.region([(-0.2, ys[k]), (X1, ys[k]), (X1, ys[k + 1]), (-0.2, ys[k + 1])], color="muted",
                 k=0.45 if n == N_H else 0.75)
    for y in ys:
        a.segment((-0.2, y), (X1, y), color="ink", width=style.CTRL)
    for k, (n, _) in enumerate(FILMS):
        a.label((X1 - 0.05, 0.5 * (ys[k] + ys[k + 1])), r"\mathrm{TiO_2}" if n == N_H else r"\mathrm{SiO_2}",
                pos="left", gap=0)
    a.text((X1 - 0.05, 0.5 * (ys[-1] + yg)), "glass", pos="left", gap=0)
    a.text((X1 - 0.05, 0.2), "air", pos="left", gap=0)
    ph.dimension(a, (-0.35, ys[1]), (-0.35, ys[0]), r"58.5\ \mathrm{nm}", ext=False)
    ph.dimension(a, (-0.35, ys[2]), (-0.35, ys[1]), r"94.2\ \mathrm{nm}", ext=False)
    # the light down, and the reflected beams up
    s, cth = math.sin(math.radians(T_AIR)), math.cos(math.radians(T_AIR))
    ln = TOP / cth
    ray(a, PTS[0] + ln * np.array([-s, cth]), PTS[0], width=style.CURVE, at=0.5)
    a.path(PTS, color="accent", width=style.VECTOR)
    a.segment(PTS[-1], PTS[-1] + (0.35 * math.tan(math.asin(s / N_S)), -0.35), color="accent", width=style.CTRL)
    up = np.array([s, cth])
    for k in range(1, len(PTS)):
        pts = [PTS[k]]
        for j in range(k - 1, -1, -1):
            pts.append(pts[-1] + (FILMS[j][1] * TANS[j], FILMS[j][1]))
        a.path(pts, color="accent", width=style.CTRL)
    ref = PTS[0]
    q0, q1 = 4 * WL, 6.5 * WL                    # the waves start at a node, on the line of the beam
    for x in EXITS:
        p0 = np.array([x, 0.0])
        a.segment(p0, p0 + (q0 - float(np.dot(p0 - ref, up))) * up, color="accent", width=style.CTRL)
        wave(a, p0, up, ref, q0, q1)
    qc = 0.25 * WL + 5 * WL                       # a crest on every beam
    assert q0 < qc < q1 and max(float(np.dot(np.array([x, 0.0]) - ref, up)) for x in EXITS) < q0
    nrm = np.array([-up[1], up[0]])
    base = ref + qc * up + AMP * nrm
    lam_end = float(np.dot(np.array([EXITS[-1], 0.0]) - ref, nrm))
    pa, pb = base + 0.12 * nrm, base + (lam_end - 0.12) * nrm
    a.segment(pa, pb, color="muted", width=style.CONSTR, dash="dotted")
    a.text(pa, "in step", pos="left", gap=3)
    a.caption = "the layers"
    # ------------------------------------------------------------------------------------- (b) R against N
    f = ph.Frame(b, (0, 10), (0, 1), box=(0, 0, 2.6, 2.0))
    f.axes("N", "R", "", "", xticks=[0, 1, 2, 5, 10], yticks=[0, 0.5, 1], grid=False, over=0.18)
    b.segment(f(0, 1), f(10, 1), color="muted", width=style.CONSTR, dash="dotted")
    for N in range(11):
        f.point(N, R_PAIRS[N], color="accent", r=2.0)
    b.text(f(0, R_PAIRS[0]), "bare glass, 0.043", pos="above right", gap=3)
    b.label(f(1, R_PAIRS[1]), "0.354", pos="right", gap=4)
    b.label(f(2, R_PAIRS[2]), "0.675", pos="right", gap=4)
    b.label(f(5, R_PAIRS[5]), "0.978", pos="below right", gap=3)
    b.label(f(10, R_PAIRS[10]), "0.9998", pos="below", gap=4)
    b.caption = r"at $550\ \mathrm{nm}$"
