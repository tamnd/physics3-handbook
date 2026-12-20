"""M2, Chapter 12, fig:itf-phased-array. The worked example: the line of N = 8 speakers d = 0.20 m apart at 1.00 kHz,
steered to theta_0 = 30 deg. Each speaker is driven a time Delta t = d sin(theta_0)/v = 292 us after the one below it,
a phase step phi_0 = k d sin(theta_0) = 1.832 rad. (a) To scale: the delays as bars, the wavelets of the eight speakers
at one time (radius R0 - j d sin(theta_0) for speaker j from the bottom, R0 = 3 lambda), their envelope (the tilted
wavefront, the accent), and the direction theta_0.
(b) The intensity far away, I/(N^2 I_1) with phi = k d sin(theta) - phi_0, as a polar plot of the front half plane
(the accent), and the same line in phase (grey dashed). The moving figure itf-phased-array turns phi_0 with a
slider."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _m2_12e import V, array_theta, polar, polar_grid, unit

ALT = ("Two panels. Left: eight speakers in a vertical column. A bar beside each speaker shows its delay, which grows "
       "from zero at the bottom speaker to seven steps at the top. Circular wavelets round the speakers are smaller "
       "toward the top, and a straight red line touches all of them: the wavefront, tilted so that an arrow at "
       "right angles to it points 30 degrees above the horizontal. Right: a polar plot. A red lobe points at 30 degrees; a grey dashed lobe for the same speakers "
       "in phase points straight out at 0 degrees.")

N, D, F, TH0 = 8, 0.20, 1000.0, 30.0
LAM = V / F
K = 2 * math.pi / LAM
PHI0 = K * D * math.sin(math.radians(TH0))
DT = D * math.sin(math.radians(TH0)) / V
assert abs(PHI0 - 1.832) < 5e-4 and abs(DT * 1e6 - 292) < 0.5


@figure("m2-12-phased-array", size=(FULL, 2.9), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def phased(a, b):
    n = unit(TH0)
    s = [np.array([0.0, j * D]) for j in range(N)]
    R0 = 3 * LAM
    r = [R0 - j * D * math.sin(math.radians(TH0)) for j in range(N)]
    for j in range(N):
        a.arc(s[j], r[j], -90, 90, color="muted", width=style.CONSTR)
        a.point(s[j], color="ink", r=2.0)
        if j:
            w = 0.085 * j
            a.path([(-0.12 - w, s[j][1] - 0.03), (-0.12, s[j][1] - 0.03), (-0.12, s[j][1] + 0.03),
                    (-0.12 - w, s[j][1] + 0.03)], color="ink", width=style.CTRL, closed=True, fill="light")
    a.label((-0.12 - 0.085, s[1][1]), "\\Delta t", pos="left", gap=2)
    a.label((-0.12 - 0.085 * 7, s[7][1]), "7\\Delta t", pos="left", gap=2)
    a.text((-0.12 - 0.3, -0.12), "delay", pos="center", color="mutedtext")
    p0 = s[0] + r[0] * n
    p1 = s[N - 1] + r[N - 1] * n
    t = (p1 - p0) / np.linalg.norm(p1 - p0)
    a.path([p0 - 0.12 * t, p1 + 0.12 * t], color="accent", width=style.CURVE)
    mid = s[4] + r[4] * n
    a.arrow(mid, mid + 0.5 * n, color="accent", width=style.VECTOR)
    o = np.array([0.0, (N - 1) * D / 2])
    a.path([o, o + np.array([0.75, 0.0])], color="muted", width=style.CTRL, dash="dashed")
    a.path([o, o + 0.75 * n], color="ink", width=style.CTRL)
    a.angle(o, o + np.array([1.0, 0.0]), o + n, label="\\theta_0", r=22)
    a.caption = "delays and wavefronts"
    R = 1.0
    polar_grid(b, (0, 0), R, rings=(0.5, 1.0), lab_r=1.13)
    polar(b, (0, 0), R, lambda th: array_theta(th, N, D, LAM), color="muted", width=style.CTRL, dash="dashed")
    polar(b, (0, 0), R, lambda th: array_theta(th, N, D, LAM, PHI0), color="accent", width=style.CURVE)
    b.caption = "the beam far away"
