"""A1, Chapter 12, exercise figure fig:bbg-exr-ages. The Hubble time 1/H0 for three values of the Hubble constant,
against the age of the universe and the age of an old globular cluster, for the exercise on the age problem.

- The bars: 1/H0 in Gyr, 977.79/H0 for H0 in km/s/Mpc, for H0 = 67.4 (planck2020), 70 and 73 (about riess2022).
- The tick on each bar: the age of a universe like ours with that H0, 0.951/H0 (the ratio of the text: the age
  13.787 Gyr of planck2020 is 0.950 of 1/H0 = 14.51 Gyr; the exercise rounds it to 0.951).
- The vertical line: the age of the universe, 13.79 Gyr (planck2020).
- The last row: the cluster of the exercise, 13.3 +- 0.5 Gyr (the oldest globular clusters, valcin2020).

Numbers checked below: 1/H0 = 14.51, 13.97 and 13.39 Gyr; 0.951/H0 = 13.80, 13.28 and 12.74 Gyr; with H0 = 73 the
universe would be 12.74 Gyr old, 1.1 sigma younger than the cluster, and 1/H0 itself is only 0.09 Gyr above the
cluster's 13.3.
"""

from phb.figlib import HALF, figure, style, tint
from phb.figlib import physics as ph

GYR_KMS_MPC = 977.79                       # 1/H0 in Gyr for H0 = 1 km/s/Mpc
H0S = [67.4, 70.0, 73.0]
T_H = [GYR_KMS_MPC / h for h in H0S]
RATIO = 0.951
AGE = 13.79
STAR, STAR_ERR = 13.3, 0.5
assert [round(t, 2) for t in T_H] == [14.51, 13.97, 13.39], T_H
assert [round(RATIO * t, 2) for t in T_H] == [13.80, 13.28, 12.74]
assert abs(13.787 / T_H[0] - RATIO) < 0.001 and abs(RATIO * T_H[0] - AGE) < 0.015
assert round((STAR - RATIO * T_H[2]) / STAR_ERR, 1) == 1.1 and round(T_H[2] - STAR, 2) == 0.09

XR = (0.0, 18.0)
ROW = 0.62

ALT = ("A bar chart of the Hubble time in billions of years for three values of the Hubble constant: 14.51 for 67.4, "
       "13.97 for 70 and 13.39 for 73. A tick on each bar marks 0.951 of it, the age of the universe for that "
       "constant: 13.80, 13.28 and 12.74. A vertical line marks the age of the universe, 13.79, and the last row "
       "shows a globular cluster of 13.3 plus or minus 0.5.")


@figure("a1-12-exr-ages", size=(HALF, 2.1), aspect="auto", alt=ALT)
def exr_ages(c):
    n = len(H0S) + 1
    top = (n + 0.3) * ROW
    f = ph.Frame(c, XR, (0, top), box=(1.3, 0, 6.0, top))
    c.path([f(0, 0), f(XR[1], 0) + (0.2, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(0, 17, 4):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(8, 0) + (0, -0.3), r"\text{time}\;(\mathrm{Gyr})", pos="below", size="footnotesize")
    c.path([f(0, 0), f(0, top)], color="ink", width=style.AXIS)
    c.label(f(0, top) + (-0.1, 0.05), "H_0", pos="above left", size="footnotesize")
    half = 0.16                            # half the thickness of a bar, in cm
    for i, (h, t) in enumerate(zip(H0S, T_H, strict=True)):
        y = (n - i - 0.5) * ROW
        p, q = f(0, y), f(t, y)
        c.path([p + (0, -half), q + (0, -half), q + (0, half), p + (0, half)], closed=True,
               fill=tint("muted", 0.75), color="ink", width=style.CTRL)
        a = f(RATIO * t, y)
        c.path([a + (0, -half - 0.06), a + (0, half + 0.06)], color="ink", width=style.CONSTR)
        c.label(p + (-0.1, 0), f"{h:g}", pos="left", size="footnotesize", gap=0)
        c.label(f(14.8, y), f"{t:.2f}", pos="right", size="footnotesize", gap=0)
    y = 0.5 * ROW
    c.text(f(0, y) + (-0.1, 0), "cluster", pos="left", size="footnotesize", gap=0)
    f.errorbars([STAR], [y], None, [STAR_ERR], color="ink", r=1.8, cap=2.4)
    c.label(f(14.8, y), r"13.3 \pm 0.5", pos="right", size="footnotesize", gap=0)
    c.path([f(AGE, 0), f(AGE, top)], color="accent", width=style.CURVE)
    c.text(f(AGE, top) + (0, 0.05), "age 13.79", pos="above", size="footnotesize")
