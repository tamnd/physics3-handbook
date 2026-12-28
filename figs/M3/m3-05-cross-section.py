"""M3, Chapter 5, fig:orb-cross-section. Cross sections of 7.7 MeV alpha particles on gold, d = 30.15 fm. (a) The
differential cross section in b/sr against the angle in degrees, on logarithmic scales: the Rutherford formula
(d/4)^2 / sin^4(Theta/2) (solid) and the screened push U = (k/r) exp(-r/a_s) with a_s = 0.011 nm (dashed), from the
integral for the angle and d sigma/d Omega = (b / sin Theta)|db/dTheta|. (b) The cross section for an angle larger
than Theta_0, pi b(Theta_0)^2, in barns. The asserts check the numbers of the text: the two agree to half a percent
above 10 degrees, the screened one is ten percent lower at 1 degree, and beyond 0.01 degree its share is 36 times
smaller."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BS, TH, DS = k.screened_table(0.3, 1.0e5, 900)
DEG = np.degrees(TH)
RATIO = DS / k.rutherford(TH)
assert np.all(np.abs(RATIO[DEG > 10] - 1) < 0.005)
R1 = float(np.interp(math.log(1.0), np.log(DEG[::-1]), RATIO[::-1]))
assert round(1 - R1, 2) == 0.10
B001 = float(np.interp(math.log(0.01), np.log(DEG[::-1]), BS[::-1]))
S_BARE = math.pi * (k.D_AU / 2 / math.tan(math.radians(0.01) / 2)) ** 2 / 100
S_SCR = math.pi * B001**2 / 100
assert round(S_BARE / S_SCR) == 36
LO = DEG >= 0.01

ALT = ("Two graphs on logarithmic scales against the angle, from 0.01 to 180 degrees. (a) The differential cross "
       "section falls from about ten to the sixteenth barns per steradian at 0.01 degree to below one at 180 "
       "degrees. The solid Rutherford line and the dashed screened curve lie together above a few degrees; below "
       "one degree the screened curve bends down and ends far below. (b) The cross section beyond an angle, from "
       "about ten to the ninth barns at 0.01 degree down to below one barn at 150 degrees, for the bare and the "
       "screened push; the screened curve again bends down at small angles.")

XT = [-2, -1, 0, 1, 2]
XL = ["0.01", "0.1", "1", "10", "100"]


@figure("m3-05-cross-section", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def cross_section(a, b):
    f = ph.Frame(a, (-2, math.log10(180)), (-1, 17), box=(0, 0, 3.0, 2.2))
    f.axes(r"\Theta", r"\mathrm{d}\sigma/\mathrm{d}\Omega", r"^\circ", "barn/sr", xticks=XT,
           yticks=[0, 5, 10, 15], xticklabels=XL, yticklabels=["1", "10^{5}", "10^{10}", "10^{15}"])
    xs = np.linspace(-2, math.log10(180), 300)
    a.path(f.pts(xs, np.log10(k.rutherford(np.radians(10**xs)))), color="accent", width=style.CURVE)
    a.path(f.pts(np.log10(DEG[LO]), np.log10(DS[LO])), color="accent", width=style.CURVE, dash="dashed")
    xr = -0.7
    a.text(f(xr, math.log10(float(k.rutherford(math.radians(10**xr))))), "Rutherford", pos="above right", gap=3)
    xd = -1.5
    a.text(f(xd, float(np.interp(xd, np.log10(DEG[LO][::-1]), np.log10(DS[LO][::-1])))), "screened", pos="below",
           gap=4)
    a.caption = "the differential cross section"
    g = ph.Frame(b, (-2, math.log10(180)), (-1, 10), box=(0, 0, 3.0, 2.2))
    g.axes(r"\Theta_0", r"\sigma(\Theta > \Theta_0)", r"^\circ", "barn", xticks=XT, yticks=[0, 3, 6, 9],
           xticklabels=XL, yticklabels=["1", "10^{3}", "10^{6}", "10^{9}"])
    xs = np.linspace(-2, math.log10(160), 300)
    sb = math.pi * (k.D_AU / 2 / np.tan(np.radians(10**xs) / 2)) ** 2 / 100
    b.path(g.pts(xs, np.log10(sb)), color="accent", width=style.CURVE)
    m = LO & (DEG <= 160)
    b.path(g.pts(np.log10(DEG[m]), np.log10(math.pi * BS[m] ** 2 / 100)), color="accent", width=style.CURVE,
           dash="dashed")
    b.text(g(xr, math.log10(math.pi * (k.D_AU / 2 / math.tan(math.radians(10**xr) / 2)) ** 2 / 100)), "bare",
           pos="above right", gap=3)
    bd = float(np.interp(xd, np.log10(DEG[LO][::-1]), BS[LO][::-1]))
    b.text(g(xd, math.log10(math.pi * bd**2 / 100)), "screened", pos="below", gap=4)
    b.caption = "the share beyond an angle"
