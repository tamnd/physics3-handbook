"""E4, Chapter 3, fig:fim-second-quadrant. The second quadrant of the loops of a magnet of neodymium, iron and boron.

H in MA/m from -2 to 0 across, B and mu0 M in T from 0 to 1.45 up, with the axis of B at H = 0 on the right. The
numbers are those of _e4_03c. The line of B (ink) is eq:fim-recoil, B = B_r + mu0 mu_rec H with B_r = 1.3 T and
mu_rec = 1.05: it falls with the slope mu0 mu_rec from B_r at H = 0 to zero at H_cB = -B_r/(mu0 mu_rec) =
-9.85e5 A/m. The loop of mu0 M (accent) is B - mu0 H = B_r + mu0 (mu_rec - 1) H, a line of the small slope
0.05 mu0, almost flat (it is 1.24 T at -1e6 A/m), times a factor that turns it over at the knee and takes it to
zero at H_cJ = -1.5e6 A/m, a value in the middle of the 1 to 2e6 A/m of the common grades. The point on the line of B
where |BH| is largest is its middle, B = B_r/2 = 0.65 T at H = -4.93e5 A/m, where |BH| = B_r^2/(4 mu0 mu_rec) =
320 kJ/m^3; dashed guides join it to the two axes. Asserted: these numbers (in _e4_03c), and that the loop of mu0 M
lies above the line of B everywhere in the quadrant, by mu0 |H|.
"""

import numpy as np

from _e4_03c import B_BHMAX, BHMAX, BR, H_BHMAX, HCB, HCJ, KNEE, MU0, MUREC, Quad, b_line, mu0m
from phb.figlib import FULL, figure, style

H0, B1 = -2.0, 1.45
for h in np.linspace(HCB, 0, 21):
    assert mu0m(h) - b_line(h) >= MU0 * -h - 1e-6
ALT = ("A plot of the second quadrant: H in MA/m across, from minus 2 on the left to 0 on the right, and B and mu "
       "zero M in tesla up, from 0 to 1.45, with the vertical axis on the right at H = 0. An accent curve, the loop "
       "of mu zero M, starts at B r = 1.3 on the vertical axis and runs to the left almost flat, sinking only "
       "slowly, until near minus 1.5 MA/m, marked H cJ, where it turns down at a knee and drops steeply to the "
       "horizontal axis. A straight ink line, the line of B, starts at the same point 1.3 and falls to the left to "
       "the horizontal axis at minus 0.985 MA/m, marked H cB. A dot at the middle of the line, at B = 0.65 T, has "
       "dashed guides to the two axes and a short line up and to the left to its label, BH max = 320 kilojoules per "
       "cubic metre.")


@figure("e4-03-second-quadrant", size=(FULL, 2.6), alt=ALT)
def second_quadrant(c):
    q = Quad(c, H0, B1, 4.0, 2.0)
    q.axes((-2, -1.5, -1, -0.5), (0.5, 1.0), "B,\\ \\mu_0M\\;(\\mathrm{T})")
    # the loop of mu0 M, to its zero at H_cJ
    hs = np.concatenate([np.linspace(HCJ, HCJ + 7 * KNEE, 120), np.linspace(HCJ + 7 * KNEE, 0, 60)[1:]])
    c.path(np.array([q(h, mu0m(h)) for h in hs]), color="accent", width=style.CURVE)
    c.label(q(-0.6e6, mu0m(-0.6e6)), "\\mu_0M", pos="above", color="accent", gap=3)
    c.text(q(HCJ + 0.12e6, mu0m(HCJ + 0.12e6)), "knee", pos="above left", gap=3)
    # the line of B
    c.path([q(HCB, 0), q(0, BR)], color="ink", width=style.CURVE)
    c.label(q(-0.75e6, b_line(-0.75e6)), "B", pos="below right", gap=4)
    c.label(q(0, BR), f"B_\\mathrm{{r}} = {BR:g}", pos="right", gap=3, tick=True)
    c.point(q(0, BR), r=1.7)
    c.point(q(HCB, 0), r=1.7)
    c.label(q(HCB, 0), "H_\\mathrm{cB}", pos="above left", gap=3)
    c.point(q(HCJ, 0), r=1.7, color="accent")
    c.label(q(HCJ, 0), "H_\\mathrm{cJ}", pos="above left", gap=3, color="accent")
    # (BH)max at the middle of the line
    p = q(H_BHMAX, B_BHMAX)
    c.segment(p, q(0, B_BHMAX), color="muted", width=style.CTRL, dash="dashed")
    c.segment(p, q(H_BHMAX, 0), color="muted", width=style.CTRL, dash="dashed")
    c.point(p, r=2.0)
    c.label(q(0, B_BHMAX), f"{B_BHMAX:.2f}", pos="right", size="footnotesize", gap=2.6, tick=True)
    c.label(p + (-0.3, 0.3), f"(BH)_\\mathrm{{max}} = {BHMAX / 1e3:.0f}\\ \\mathrm{{kJ/m^3}}", pos="left", gap=0)
    c.segment(p + (-0.04, 0.04), p + (-0.28, 0.28), color="muted", width=style.CONSTR)
    assert f"{B_BHMAX:.2f}" == "0.65" and f"{BHMAX / 1e3:.0f}" == "320" and MUREC == 1.05
