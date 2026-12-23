"""B1, Chapter 3, fig:bnc-exr-best-point, exr:bnc-best-point. The speed of the ball after the hit,
v_out = ((e - r) v_b + (1 + e) Omega z)/(1 + r) with r = m_ball / m_eff(z), against the point of impact z from the
knob, on a uniform bat of L = 0.84 m and M = 0.885 kg that turns about its knob at Omega = 50 rad/s; the ball of
0.145 kg comes at v_b = 40 m/s, and e = 0.5. The effective mass is m_eff = M / (1 + M s^2 / I_cm) with s = z - L/2
and I_cm = M L^2 / 12 (eq:bnc-effective-mass). The marks are the centre of mass, z = 0.42 m (38.62 m/s), the point
2L/3 = 0.56 m (43.71 m/s) and the fastest ball, at z = 0.5806 m (43.79 m/s). The tip gives 34.30 m/s. The dotted
lines take the marks down to the z axis; the label 2L/3 is on its dotted line."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

L, M, MB, VB, OMEGA, E = 0.84, 0.885, 0.145, 40.0, 50.0, 0.5
ICM = M * L * L / 12


def vout(z):
    s = z - L / 2
    r = MB * (1 + M * s * s / ICM) / M
    return ((E - r) * VB + (1 + E) * OMEGA * z) / (1 + r)


ZS = np.linspace(0, L, 840001)
VS = vout(ZS)
ZMAX = float(ZS[VS.argmax()])
assert round(vout(L / 2), 2) == 38.62 and round(vout(2 * L / 3), 2) == 43.71 and round(vout(L), 2) == 34.30
assert round(ZMAX, 4) == 0.5806 and round(float(VS.max()), 2) == 43.79 and round(2 * L / 3, 2) == 0.56
assert vout(0) < 0

MARKS = [(L / 2, r"\text{centre of mass}", "above left"), (2 * L / 3, None, None),
         (ZMAX, r"\text{fastest}", "above right")]
ALT = ("A graph of v out in metres per second, from minus 10 to 50, against z in metres, from 0 to 0.84. A curve "
       "starts near minus 4 at 0, rises to a broad top near 44 at about 0.58 and falls to about 34 at the right end. "
       "Three dots on the curve have dotted lines down to the z axis: one at 0.42, near 39, labelled centre of mass; "
       "one at 0.56, with the label 2L/3 on its dotted line; and one a little to the right of it at the top of the "
       "curve, labelled fastest.")


@figure("b1-03-exr-best-point", size=(3.8, 2.4), aspect="auto", alt=ALT)
def best_point(c):
    ph.plot_frame(c, 0, L, -10, 50, x="z", xunit="m", y=r"v_\mathrm{out}", yunit="m/s",
                  xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[-10, 0, 10, 20, 30, 40, 50])
    zs = np.linspace(0, L, 337)
    c.curve(list(zip(zs, vout(zs))), color="accent")
    for z, name, pos in MARKS:
        c.segment((z, vout(z)), (z, -10), color="ink", width=0.5, dash="dotted")
        c.point((z, vout(z)), name, pos=pos, color="ink", r=2.0)
    c.label((2 * L / 3, 15), r"2L/3", pos="left")
