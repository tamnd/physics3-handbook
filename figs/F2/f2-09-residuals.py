"""F2, Chapter 9, fig:lsq-residuals. The residuals of the spring about its least-squares line (sec:lsq-least-squares).

The five simulated lengths SP_L against the masses SP_M and the least-squares line (SP_A, SP_B). The residuals SP_RES
are millimetres on a plot of 0.2 m, so, as in fig:lsq-by-eye, the vertical axis is L - L_r in mm with the reference line
L_r = AR + BR m (0.250 m and 0.490 m/kg); every straight line stays straight and every vertical distance keeps its
length. A vertical segment joins each point to the line, a cross marks the centroid (SP_XM, SP_YM) on the line, and a
note gives S = SP_SUMSQ. The asserts check the numbers of the caption and that the centroid lies on the line.
"""

from _f2_09 import SP_A, SP_B, SP_B_ENDS, SP_L, SP_M, SP_RES, SP_SUMSQ, SP_XM, SP_YM

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

AR, BR = round(SP_A, 2), round(SP_B_ENDS, 2)
assert (AR, BR) == (0.25, 0.49)


def dev(m, y):
    """L - L_r in mm."""
    return 1000 * (y - AR - BR * m)


def fit(m):
    return SP_A + SP_B * m


DEV = [dev(m, y) for m, y in zip(SP_M, SP_L)]
X0, X1 = 0.05, 0.55
YC = dev(SP_XM, SP_YM)
assert abs(fit(SP_XM) - SP_YM) < 1e-12 and (f"{SP_XM:.3f}", f"{SP_YM:.4f}") == ("0.300", "0.3972")
assert f"{SP_SUMSQ * 1e6:.1f}" == "5.9" and abs(sum(r * r for r in SP_RES) - SP_SUMSQ) < 1e-18
assert [f"{1000 * r:.1f}" for r in SP_RES] == ["0.2", "0.5", "-0.2", "-1.9", "1.4"]
assert [f"{v:.1f}" for v in DEV] == ["1.0", "1.0", "0.0", "-2.0", "1.0"] and f"{YC:.1f}" == "0.2"
ARM = 0.045                                          # in, half the cross

ALT = ("A plot of L - L_r in mm, from -3 to 2.5, against the mass m in kg, from 0 to 0.6, where a note at the top "
       "gives L_r = 0.250 m + (0.490 m/kg) m. Five dots at m = 0.1, 0.2, 0.3, 0.4 and 0.5 kg, at 1.0, 1.0, 0.0, "
       "-2.0 and 1.0 mm, and a straight line that falls from 0.8 mm at m = 0.1 kg to -0.4 mm at m = 0.5 kg. A "
       "vertical segment joins each dot to the line: 0.2, 0.5, 0.2, 1.9 and 1.4 mm long, the fourth dot below the "
       "line by the longest one. A cross on the line at m = 0.3 kg, labelled centroid, sits just above the third dot. "
       "A note at the bottom left reads S = 5.9 x 10^-6 m^2, and the word simulated stands in the lower right corner.")


@figure("f2-09-residuals", size=(WIDE, 2.7), alt=ALT)
def residuals(c):
    f = ph.Frame(c, (0, 0.6), (-3, 2.5), box=(0, 0, 3.0, 2.3))
    f.axes("m", r"L - L_\mathrm{r}", "kg", "mm", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(-3, -2, -1, 0, 1, 2),
           grid=False, over=0.12)
    f.curve(lambda m: dev(m, fit(m)), X0, X1, color="accent")
    for m, y, v in zip(SP_M, SP_L, DEV):
        c.segment(f(m, v), f(m, dev(m, fit(m))), color="ink", width=style.VECTOR)
        f.point(m, v, color="ink", r=1.8)
    p = f(SP_XM, YC)
    c.segment(p + (-ARM, -ARM), p + (ARM, ARM), color="ink", width=style.VECTOR)
    c.segment(p + (-ARM, ARM), p + (ARM, -ARM), color="ink", width=style.VECTOR)
    c.label(p, r"\text{centroid}", pos="above", gap=10)
    c.label(f(0.02, 2.3), rf"L_\mathrm{{r}} = {AR:.3f}\ \mathrm{{m}} + ({BR:.3f}\ \mathrm{{m/kg}})\,m",
            pos="right", gap=0)
    c.label(f(0.02, -2.6), rf"S = {SP_SUMSQ * 1e6:.1f} \times 10^{{-6}}\ \mathrm{{m^2}}", pos="right", gap=0)
    c.label(f(0.6, -2.6), r"\text{simulated}", pos="left", gap=0, color="muted")
