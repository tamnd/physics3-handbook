"""A1, Chapter 11, fig:hub-snia-curves. The light curves in B of the 11 normal type Ia supernovae of data/A1/csp-snia
(Carnegie Supernova Project, krisciunas2017), night by night, as absolute magnitudes. The distance modulus of each
comes from its redshift and the Hubble law with H0 = 70 km/s/Mpc, and the time is the time at the supernova,
t / (1 + z). (a) As measured: the peaks spread over 0.52 mag, with a standard deviation of 0.142 mag. (b) After the
correction of Phillips: each curve moves by -0.592 (dm15 - 1.1), the slope of the straight line through the peaks
against the decline dm15, and its time is divided by the colour stretch s_BV. The spread of the peaks falls to 0.087
mag. The legend names the curves that fall slowly (dm15 below 1.1 mag) and those that fall fast.

The program fits the line M = a + b (dm15 - 1.1) through the 11 peaks and checks the numbers of the text: the peaks
from -19.17 to -18.65, a = -18.950, b = 0.592, the spread 0.142 before and 0.087 after (n - 2 in the mean square),
and the 244 nights.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_04 import legend
from _a1_11 import C_KMS, csp, csp_nights

H0 = 70.0
SN = {r["sn"]: r for r in csp()}
MU = {k: 5 * math.log10(C_KMS * r["z"] / H0 * 1e5) for k, r in SN.items()}
M = np.array([r["bmax"] - MU[k] for k, r in SN.items()])
DM = np.array([r["dm15_b"] for r in SN.values()])
B, A = np.polyfit(DM - 1.1, M, 1)
RES = M - A - B * (DM - 1.1)
NIGHTS = csp_nights()
assert len(SN) == 11 and len(NIGHTS) == 244 and {r["sn"] for r in NIGHTS} == set(SN)
assert (round(M.min(), 2), round(M.max(), 2), round(A, 3), round(B, 3)) == (-19.17, -18.65, -18.95, 0.592)
assert round(float(M.std(ddof=1)), 3) == 0.142
assert round(math.sqrt(float((RES ** 2).sum()) / (len(M) - 2)), 3) == 0.087
SLOW = sum(1 for d in DM if d < 1.1)


def curve(k: str, fixed: bool):
    """The nights of supernova k as (time, M) sorted by time, within the frame; fixed applies the width correction."""
    r, out = SN[k], []
    for n in NIGHTS:
        if n["sn"] != k:
            continue
        t = n["t_days"] / (1 + r["z"])
        m = n["b"] - MU[k]
        if fixed:
            t, m = t / r["s_bv"], m - B * (r["dm15_b"] - 1.1)
        if -20 <= t <= 60 and m <= -15.5:
            out.append((t, m))
    return sorted(out)


ALT = ("Two graphs of absolute magnitude in the blue, from minus 15.5 at the bottom to minus 19.5 at the top, "
       "against time from 20 days before to 60 days after the maximum, each with 11 curves. (a) As measured: the "
       "curves rise to peaks between minus 18.65 and minus 19.17 and then fall by about 3 magnitudes, the slow "
       "curves higher and broader than the fast ones, fanning out after the peak. (b) After the "
       "correction for the width: the 11 curves lie close on top of each other, with peaks within about a tenth of "
       "a magnitude of minus 18.95.")


@figure("a1-11-snia-curves", size=(4.25, 2.4), aspect="auto", alt=ALT)
def plot(c):
    for j, fixed in enumerate((False, True)):
        x0 = 2.25 * j
        f = ph.Frame(c, (-20.0, 60.0), (-15.5, -19.5), box=(x0, 0.0, x0 + 1.75, 2.0))
        f.axes("t", "M_B" if j == 0 else "", "d", "", xticks=[-20, 0, 20, 40, 60], yticks=[-16, -17, -18, -19],
               yticklabels=["-16", "-17", "-18", "-19"], grid=False, over=(0.1, 0.1))
        for k, r in SN.items():
            pts = curve(k, fixed)
            col = "series1" if r["dm15_b"] < 1.1 else "series2"
            c.path(f.pts([p[0] for p in pts], [p[1] for p in pts]), color=col, width=style.CTRL)
        c.text(f(-20, -19.5) + (0.0, 0.25), "(a)" if j == 0 else "(b)", pos="right", gap=0, size="footnotesize")
    legend(c, (3.25, 1.85), [("slow decline", "series1", "solid", style.CTRL),
                            ("fast decline", "series2", "solid", style.CTRL)], step=0.18, length=0.25)
