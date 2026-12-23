"""F2, Chapter 10, fig:gof-exr-knee. The simulated glass with two modes and the residuals of a line (exr:gof-knee).

(a) The 31 simulated levels KN_L of _f2_10 against KN_T, from 0 to 3.0 s, with the weighted line KN_FIT (u = GL_U for
each level, a bar hidden by its dot at this scale). (b) The normalized residuals KN_FIT.nres against time, with a grey
band from -1 to +1. The asserts check the numbers of the caption.
"""

from _f2_10 import GL_U, KN_FIT, KN_L, KN_T

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

N = len(KN_T)
assert N == len(KN_L) == 31 and (KN_T[0], KN_T[-1]) == (0.0, 3.0) and KN_FIT.nu == 29
assert all(abs(a - d / GL_U) < 1e-12 for a, d in zip(KN_FIT.nres, KN_FIT.res))
EARLY = (KN_L[10] - KN_L[0]) / (KN_T[10] - KN_T[0])        # dB/s, from 0 to 1 s
LATE = (KN_L[30] - KN_L[10]) / (KN_T[30] - KN_T[10])       # dB/s, from 1 to 3 s
assert EARLY < 2 * LATE < 0                                 # steep until about 1 s, then more slowly
R = KN_FIT.nres
K = R.index(min(R))
assert (f"{R[0]:+.0f}", f"{min(R):.0f}", f"{R[-1]:+.0f}") == ("+14", "-9", "+10") and abs(KN_T[K] - 1.2) < 1e-9
assert (f"{KN_L[0]:.0f}", f"{KN_L[10]:.0f}", f"{KN_L[-1]:.0f}") == ("-10", "-31", "-48")
assert -55 < KN_FIT.at(3.0) < -50                          # the line stays in the frame
assert R[0] == max(R) and min(R[:3]) > 8 and min(R[-2:]) > 8 and max(R[8:20]) < -2   # a bow: high, low, high

ALT = ("Two panels. (a) A plot of the level L_p in dB, from -55 to -5, against the time t in s, from 0 to 3.1: 31 "
       "dots fall steeply from -10 at 0 s to about -31 at 1 s, then more slowly to about -48 at 3.0 s, bending away "
       "from a straight line drawn through them: the dots lie above the line at both ends and below it in the "
       "middle. The word simulated stands in the upper right. (b) The normalized residuals d/u of the line, from "
       "-12 to 18, against t, with a thin grey band from -1 to +1: the dots start at +14 at 0 s, fall to about -9 "
       "near 1.2 s, and rise to +10 at 3.0 s.")


def level(c):
    f = ph.Frame(c, (0, 3.1), (-55, -5), box=(0, 0, 2.2, 1.9))
    f.axes("t", "L_p", "s", "dB", xticks=(0, 1, 2, 3), yticks=(-50, -40, -30, -20, -10), grid=False, over=0.12)
    f.curve(KN_FIT.at, 0, 3.0, color="accent", width=style.VECTOR)
    for t, v in zip(KN_T, KN_L):
        f.point(t, v, color="ink", r=1.5)
    c.label(f(3.1, -5), r"\text{simulated}", pos="below left", gap=2, color="muted")


def residuals(c):
    f = ph.Frame(c, (0, 3.1), (-12, 18), box=(0, 0, 2.0, 1.9))
    f.axes("t", "d/u", "s", "", xticks=(0, 1, 2, 3), yticks=(-10, -5, 0, 5, 10, 15), grid=False, over=0.12)
    c.polygon([f(0, -1), f(3.1, -1), f(3.1, 1), f(0, 1)], color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(3.1, 0), color="muted", width=style.CONSTR)
    for t, v in zip(KN_T, R):
        f.point(t, v, color="accent", r=1.6)


@figure("f2-10-exr-knee", size=(5.3, 2.4), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def exr_knee(a, b):
    level(a)
    residuals(b)
