"""E4, Chapter 3, fig:fim-exr-shield-pipe. A long iron pipe in a uniform field: across its axis, seen end on, and
along its axis, seen from the side.

Units of the outer radius b = 1 and of B0 (upward), mu0 = 1 for the drawing. The pipe is drawn with mu_r = 50 and
a/b = 0.8, as the shell of fig:fim-shield, so that the effect can be seen.
(a) The field across the axis, the axis out of the page. The exact potential problem with three regions in the
plane (the cos(theta) terms, Pipe of _e4_03d) gives a uniform field 1/S = 0.188 B0 in the hollow, with
S = [(mu + 1)^2 - (a/b)^2 (mu - 1)^2]/4 mu = 5.32 (asserted against the solution of the four conditions). The lines
of B are the level curves of the flux function psi (B_x = -d psi/dy, B_y = d psi/dx), the same on both sides of each
surface. Far away psi = x, so the levels psi = +-0.25 (k - 1/2), k = 1 to 9, are lines that start 0.25 apart, with
the same flux between all neighbours, across the axis too. On the outer equator psi = 1 + E = 1.85, so the seven
lines on each side with k <= 7 enter the wall and the two outer ones bend round it; on the inner equator
psi = A a = 0.150, so only the line k = 1 on each side goes on through the hollow (asserted), straight and upright
at x = +-0.125 S = +-0.665. The other six on each side run round in the wall.
(b) The field along the axis, seen from the side, the axis upright and the ends of the pipe far out of the window.
H_par is continuous across the walls, so H = H0 everywhere and B = B0 in the hollow and outside: the lines are
straight and upright, 0.25 apart, as far away. In the wall B = mu_r B0, so the lines there are mu_r = 50 times as
close, 0.005 apart: 40 lines in each wall, which merge into a dark band.
The numbers of the exercise, for mu_r = 1000, a = 5.0 cm and t = 1.0 mm, are asserted: S = 10.7 against 11.0 from
the thin-wall form 1 + mu_r t/2a, and 13.8 for the sphere.
"""

import numpy as np

from _e4_03d import IRON, Pipe, head, shield, shield_pipe
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{shield_pipe(1000, 50, 51):.1f}" == "10.7" and f"{1 + 1000 * 1 / (2 * 50):.1f}" == "11.0"
assert f"{shield(1000, 50, 51):.1f}" == "13.8"

MU, AB = 50, 0.8
PP = Pipe(MU, AB)
S_DRAW = 1 / PP.A
assert abs(S_DRAW - 5.32) < 0.005
W = 2.2
SP = 0.25
LEVELS = [SP * (k - 0.5) for k in range(1, 10)]
PSI_B = PP.psi(1.0 + 1e-12, 0.0)
PSI_A = PP.psi(AB - 1e-12, 0.0)
assert abs(PSI_B - (1 + PP.E)) < 1e-9 and abs(PP.psi(1.0 - 1e-12, 0.0) - PSI_B) < 1e-6
assert abs(PP.psi(AB + 1e-12, 0.0) - PSI_A) < 1e-6
assert sum(1 for v in LEVELS if v < PSI_B) == 7
assert sum(1 for v in LEVELS if v < PSI_A) == 1
X_IN = LEVELS[0] / PP.A
assert abs(X_IN - 0.665) < 0.0005
# (b) along the axis: lines 0.25 apart outside the wall, 0.25/mu_r apart in it
XS_B = [s * v for v in LEVELS for s in (1, -1) if not AB <= v <= 1.0]
WALL = np.arange(AB + SP / MU / 2, 1.0, SP / MU)
assert len(WALL) == 40

ALT = ("(a) The pipe seen end on: a thick grey ring, its axis out of the page, in a field that points up, marked"
       " B0 at the top left. Far from it the lines of B are straight, upright and evenly spaced. Near the pipe "
       "they bend in toward it and crowd into the grey wall, where they run round inside it, close together, and"
       " leave it on the far side; the two outer lines on each side bend round the pipe outside. Only two "
       "straight upright lines, one on each side of the centre, cross the white hollow. The values mu r = 50 and"
       " a/b = 0.8 are written under the drawing. (b) The pipe seen from the side, its axis upright and "
       "dash-dotted, its two walls two grey bands that run off the top and the bottom of the drawing. The field "
       "points up along the axis. The lines are straight and upright, evenly spaced at the same distance outside"
       " the pipe and in the hollow, marked B0; in each wall the lines are so close that they merge into a dark "
       "band, marked mu r B0.")


@figure("e4-03-exr-shield-pipe", size=(4.75, 2.35), panels=2, alt=ALT)
def pipe(a, b):
    # (a) across the axis, end on
    a.view(-W, W, -W, W)
    a.circle((0, 0), 1.0, color="ink", width=style.CTRL, fill=IRON, layer=0)
    a.circle((0, 0), AB, color="ink", width=style.CTRL, fill="white", layer=0)
    box = (-W, W, -W, W)
    for v in LEVELS:
        for lev in (v, -v):
            for p in ph.contour(PP.psi, box, lev, n=330):
                if len(p) < 3:
                    continue
                a.path(p, color="ink", width=style.VECTOR)
                for yt in (-1.75, 1.75):
                    i = int(np.argmin(abs(p[:, 1] - yt)))
                    i = min(max(i, 1), len(p) - 2)
                    head(a, p[i], PP.B(*p[i]))
                if v < PSI_A:
                    i = int(np.argmin(abs(p[:, 1])))
                    head(a, p[i], (0, 1))
    a.label((-1.95, W), "\\mathbf{B}_0", pos="above", gap=3)
    a.caption = f"across the axis, $\\mu_\\mathrm{{r}} = {MU:g}$, $a/b = {AB:g}$"

    # (b) along the axis, from the side
    b.view(-W, W, -W, W)
    for s in (1, -1):
        b.polygon([(s * AB, -W), (s * 1.0, -W), (s * 1.0, W), (s * AB, W)], fill=IRON, color=None, layer=0)
        for x in (s * AB, s * 1.0):
            b.segment((x, -W), (x, W), color="ink", width=style.CTRL)
        for x in WALL:
            b.segment((s * x, -W), (s * x, W), color="ink", width=style.CONSTR)
    for x in XS_B:
        b.segment((x, -W), (x, W), color="ink", width=style.VECTOR)
        for yt in (-1.75, 1.75):
            head(b, (x, yt), (0, 1))
    b.segment((0, -W), (0, W), color="muted", width=style.CONSTR, dash="dash dot")
    b.label((0.0, 0.0), "\\mathbf{B}_0", pos="center", size="footnotesize", halo=True)
    b.label((1.0, 0.0), "\\mu_\\mathrm{r}\\mathbf{B}_0", pos="right", size="footnotesize", halo=True)
    b.caption = "along the axis, from the side"
