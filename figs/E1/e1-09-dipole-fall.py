"""E1, Chapter 9, fig:mmt-dipole-fall. (a) The field lines r = L sin^2(theta) of a point dipole m along the axis,
with a small magnet at the centre, and the field at a point P at the distance r and the angle theta from the axis:
B_r = (mu_0 m / 4 pi r^3) 2 cos(theta) and B_theta = (mu_0 m / 4 pi r^3) sin(theta), drawn to scale. (b) The size of
the field on the axis and in the middle plane of a current loop of radius a, against the distance in units of a,
on log-log axes, in units of the field mu_0 I/(2a) at the centre of the loop. Solid: the exact field of the loop
(the axis formula of Chapter 8, and psi_loop in the middle plane). Dashed: the dipole fields 1/(z/a)^3 and
1/(2 (rho/a)^3), two straight lines of slope -3. The exact field comes within 3 percent of the dipole field on the
axis from z = 7a on (assert)."""

import math

import numpy as np
from _e1_03 import Frame
from _e1_09 import b_of, magnet, psi_loop

from phb.figlib import FULL, figure, style

TH = math.radians(50)
RP = 2.0

ZS = np.logspace(0, math.log10(30), 80)
AX_EX = 1.0 / (1 + ZS**2) ** 1.5
AX_DP = 1.0 / ZS**3
RS = np.logspace(math.log10(1.25), math.log10(30), 80)
EQ_EX = np.array([abs(b_of(lambda r, z: psi_loop(r, z), float(r), 0.0)[1]) for r in RS]) * 2  # units mu0 I/(2a)
EQ_DP = 0.5 / RS**3
assert all(abs(AX_EX[i] / AX_DP[i] - 1) < 0.03 for i in range(len(ZS)) if ZS[i] >= 7)
assert abs(AX_EX[np.argmin(abs(ZS - 5))] / AX_DP[np.argmin(abs(ZS - 5))] - 1) > 0.03
assert all(abs(EQ_EX[i] / EQ_DP[i] - 1) < 0.03 for i in range(len(RS)) if RS[i] >= 7)

ALT = ("(a) The field lines of a small magnet at the centre, with a point P at a distance r and at an angle theta "
       "from the axis. At P the field has a part along r and a part across it, and their sum is drawn as an arrow. "
       "(b) A log-log graph of the field against distance from 1 to 30 loop radii, on the axis and in the middle "
       "plane of a current loop. Far from the loop both exact curves lie on straight dashed lines of slope minus "
       "three; near the loop they bend away from them.")


@figure("e1-09-dipole-fall", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), share=False, alt=ALT)
def fall(a, b):
    a.view(-2.7, 2.7, -2.5, 2.6)
    th = np.linspace(0.02, math.pi - 0.02, 240)
    for L in (1.3, 2.2, 3.6, 6.5):
        x = L * np.sin(th) ** 3
        y = L * np.sin(th) ** 2 * np.cos(th)
        keep = (np.abs(x) <= 2.7) & (np.abs(y) <= 2.5) & (np.hypot(x, y) > 0.38)
        for sgn in (1, -1):
            pts = np.column_stack([sgn * x, y])
            seg = []
            for p, k in zip(pts, keep):
                if k:
                    seg.append(p)
                elif seg:
                    if len(seg) > 1:
                        a.path(seg, color="accent", width=style.CTRL)
                    seg = []
            if len(seg) > 1:
                a.path(seg, color="accent", width=style.CTRL)
            mid = pts[len(pts) // 2]
            if abs(mid[0]) <= 2.6:
                # B points down in the middle plane (the return field)
                a.arrow(mid + (0, 0.07), mid - (0, 0.07), color="accent", width=style.CTRL)
    magnet(a, -0.12, -0.3, 0.12, 0.3, north_up=True, labels=False, layer=3)
    a.label((0.15, 0.2), r"\mathbf{m}", pos="right")
    p = RP * np.array([math.sin(TH), math.cos(TH)])
    rh = np.array([math.sin(TH), math.cos(TH)])
    thh = np.array([math.cos(TH), -math.sin(TH)])
    br, bt = 2 * math.cos(TH) / RP**3, math.sin(TH) / RP**3
    k = 5.0
    a.segment((0, 0.35), (0, 2.3), color="muted", width=style.CTRL, dash="dashed")
    a.segment((0, 0), p, color="muted", width=style.CTRL, dash="dashed")
    a.label(0.55 * p, "r", pos="below right")
    a.angle((0, 0), p, (0, 1), label=r"\theta", r=20)
    a.arrow(p, p + k * br * rh, color="ink", width=style.VECTOR)
    a.label(p + k * br * rh, r"B_r", pos="above left")
    a.arrow(p, p + k * bt * thh, color="ink", width=style.VECTOR)
    a.label(p + k * bt * thh, r"B_\theta", pos="below")
    a.arrow(p, p + k * (br * rh + bt * thh), color="accent", width=style.CURVE)
    a.label(p + k * (br * rh + bt * thh), r"\mathbf{B}", pos="right", color="accent")
    a.point(p, label="P", pos="left", color="ink")
    a.caption = "the field of a dipole"

    lx = lambda v: math.log10(v)
    f = Frame(b, (0, lx(30)), (-5, 0.2), (0, 0, 3.9, 2.4))
    f.axes(r"r/a", r"B\,/\,(\mu_0 I/2a)", xticks=[lx(v) for v in (1, 3, 10, 30)], xticklabels=["1", "3", "10", "30"],
           yticks=(-5, -4, -3, -2, -1, 0), yticklabels=["10^{-5}", "10^{-4}", "10^{-3}", "10^{-2}", "0.1", "1"])
    f.curve(np.log10(ZS), np.log10(AX_DP), color="muted", width=style.CTRL, dash="dashed")
    f.curve(np.log10(RS), np.log10(EQ_DP), color="muted", width=style.CTRL, dash="dashed")
    f.curve(np.log10(ZS), np.log10(AX_EX), color="accent")
    f.curve(np.log10(RS), np.log10(EQ_EX), color="ink")
    b.text(f(0.45, -1.2), "axis", pos="above right", color="accent")
    b.text(f(0.9, -3.25), "middle plane", pos="below left", color="ink")
    b.text(f(1.1, -2.2), "slope $-3$", pos="right", color="ink")
    b.caption = "the fall of the field of a loop"
