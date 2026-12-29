"""E4, Chapter 3, fig:fim-shield. A spherical shell of soft iron in a uniform field: its lines of B, and its shield
factor against the thickness of the wall.

(a) Units of the outer radius b = 1 and of B0 (upward, along +z), mu0 = 1 for the drawing; mu_r = 50 and a/b = 0.8,
so that the effect can be seen. The exact potential problem with three regions (the l = 1 terms, Sphere of _e4_03d)
gives a uniform field 1/S = 0.161 B0 in the hollow, S = 6.21 from eq:fim-shield (asserted against the solution of
the four conditions at the two surfaces). The lines of B are the level curves of the Stokes flux function psi, the
same on both sides of each surface. Far away psi = rho^2/2, so the levels psi = (0.25 k)^2/2, k = 1 to 8, are lines
that start 0.25 apart, with the same flux between neighbours. On the outer equator psi = 1/2 + E = 1.36, so the six
lines with k <= 6 enter the wall, and the two outer ones bend round the shell. On the inner equator psi = A a^2/2 =
0.052: of the six, only the line k = 1 goes on through the hollow (asserted), straight and upright at
rho = 0.25 sqrt(S) = 0.62, so the hollow holds three lines with the axis; the other five run round inside the wall.
The window is |x|, |z| <= 2.2.
(b) S against the thickness t of the wall from 0 to 5 mm, for a = 5 cm and mu_r = 1000: the exact eq:fim-shield
(accent) and the thin-wall line 1 + 2 mu_r t/3a (dashed). The dots are the walls of the text, S = 13.8 at 1 mm and
25.6 at 2 mm (asserted); the labels are computed.
"""

import math

import numpy as np

from _e4_03d import IRON, Sphere, head, shield
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MU, AB = 50, 0.8
SH = Sphere(MU, AB)
S_DRAW = 1 / SH.A
assert abs(S_DRAW - 6.21) < 0.005
W = 2.2
SP = 0.25
LEVELS = [(SP * k) ** 2 / 2 for k in range(1, 9)]
PSI_B = SH.psi(1.0 + 1e-12, 0.0)                 # psi on the outer equator, just outside
PSI_A = SH.psi(AB - 1e-12, 0.0)                  # psi on the inner equator, just inside the hollow
assert abs(PSI_B - (0.5 + SH.E)) < 1e-9 and abs(SH.psi(1.0 - 1e-12, 0.0) - PSI_B) < 1e-6
assert abs(SH.psi(AB + 1e-12, 0.0) - PSI_A) < 1e-6
assert sum(1 for v in LEVELS if v < PSI_B) == 6
assert sum(1 for v in LEVELS if v < PSI_A) == 1
RHO_IN = math.sqrt(2 * LEVELS[0] / SH.A)
assert abs(RHO_IN - SP * math.sqrt(S_DRAW)) < 1e-12 and abs(RHO_IN - 0.62) < 0.005

# (b) the iron of the text
MUR, A_CM = 1000, 5.0
T_MAX = 5.0                                      # mm


def s_exact(t):
    return shield(MUR, A_CM * 10, A_CM * 10 + t)


def s_thin(t):
    return 1 + 2 * MUR * t / (3 * A_CM * 10)


S1, S2 = s_exact(1.0), s_exact(2.0)
assert f"{S1:.1f}" == "13.8" and f"{S2:.1f}" == "25.6"
assert s_exact(T_MAX) < s_thin(T_MAX) < 70

ALT = ("(a) A thick grey ring, the cross-section of a spherical shell of iron, in a field that points up, marked"
       " B0 at the top left. Far from it the lines of B are straight, upright and evenly spaced. Near the shell "
       "they bend in toward it and crowd into the grey wall, where they run round inside it, close together, and"
       " leave it again on the far side; the two outer lines on each side bend round the shell outside. In the "
       "white hollow only three straight upright lines are left: the axis and one line on each side, far apart. "
       "The values mu r = 50 and a/b = 0.8 are written under the drawing. (b) The shield factor S against the "
       "thickness of the wall t from 0 to 5 millimetres, for an inner radius of 5 centimetres and mu r = 1000. "
       "The accent curve of the exact formula rises from 1 almost straight, and bends a little below the dashed "
       "thin-wall line 1 + 2 mu r t/3a as the wall grows. Dots on the curve mark 13.8 at 1 millimetre and 25.6 "
       "at 2 millimetres.")


@figure("e4-03-shield", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def shield_fig(a, b):
    # (a) the lines of B
    a.view(-W, W, -W, W)
    a.circle((0, 0), 1.0, color="ink", width=style.CTRL, fill=IRON, layer=0)
    a.circle((0, 0), AB, color="ink", width=style.CTRL, fill="white", layer=0)
    box = (-W, W, -W, W)
    for v in LEVELS:
        for p in ph.contour(SH.psi, box, v, n=330):
            if len(p) < 3:
                continue
            a.path(p, color="ink", width=style.VECTOR)
            for zt in (-1.75, 1.75):
                i = int(np.argmin(abs(p[:, 1] - zt)))
                i = min(max(i, 1), len(p) - 2)
                head(a, p[i], SH.B(*p[i]))
            if v < PSI_A:
                i = int(np.argmin(abs(p[:, 1])))
                head(a, p[i], (0, 1))
    a.segment((0, -W), (0, W), color="ink", width=style.VECTOR)
    for zt in (-1.75, 0.0, 1.75):
        head(a, (0, zt), (0, 1))
    a.label((-1.95, W), "\\mathbf{B}_0", pos="above", gap=3)
    a.caption = f"lines of $\\mathbf{{B}}$, $\\mu_\\mathrm{{r}} = {MU:g}$, $a/b = {AB:g}$"

    # (b) S against t
    f = ph.Frame(b, (0.0, T_MAX), (0.0, 70.0), box=(0, 0, 2.7, 2.0))
    f.axes("t", "S", "mm", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 20, 40, 60], grid=False, over=0.15)
    f.curve(s_thin, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(s_exact, color="accent")
    for t, s in ((1.0, S1), (2.0, S2)):
        b.segment(f(t, 0), f(t, s), color="muted", width=style.CONSTR, dash="dotted")
        f.point(t, s, color="accent", r=2.0)
        b.label(f(t, s), f"{s:.1f}", pos="above left", size="footnotesize", color="accent", halo=True)
    b.label(f(3.3, s_thin(3.3)), "1 + 2\\mu_\\mathrm{r}t/3a", pos="above left", size="footnotesize", halo=True)
    b.text(f(4.2, s_exact(4.2)), "exact", pos="below right", size="footnotesize", color="accent")
    b.label(f(2.6, 8.0), f"a = {A_CM:g}\\ \\mathrm{{cm}},\\ \\mu_\\mathrm{{r}} = {MUR:g}", pos="right",
            size="footnotesize")
    b.caption = "the shield factor"
