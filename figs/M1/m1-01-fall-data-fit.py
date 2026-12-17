"""M1, Chapter 1, fig:fall-data-fit. H against t^2 for the falls of Harnsoongnoen et al. 2024, with a straight fit.

An unweighted least-squares fit of H = (g/2) t^2 + H0 gives g = 9.81 +- 0.37 m/s^2 and H0 = 5.0 +- 3.8 cm. The dashed
line is H = (g/2) t^2 with the local g = 9.784 m/s^2; the points lie 2 to 7 cm above it.
"""

from _m1_01 import FALL_H, FALL_T, Frame, fall_stats, lfit

from phb.figlib import WIDE, figure, style

G_LOCAL = 9.784
st, T2, ST2 = fall_stats()
M, C, SM, SC = lfit(T2, FALL_H)
assert abs(2 * M - 9.81) < 0.005 and abs(2 * SM - 0.37) < 0.005 and abs(C - 0.050) < 0.0005
GAPS = [h - G_LOCAL * t2 / 2 for h, t2 in zip(FALL_H, T2)]
assert 0.015 < min(GAPS) and max(GAPS) < 0.07

ALT = ("A graph of the height H in metres against the square of the time in seconds squared, from 0 to 0.3. Five "
       "points with short horizontal bars lie close to a solid straight line with slope 4.91 that meets the H axis a "
       "little above zero. A dashed line from the origin lies a few centimetres below the points.")


@figure("m1-01-fall-data-fit", size=(WIDE, 2.5), alt=ALT)
def fit(c):
    f = Frame(c, (0, 0.3), (0, 1.55), (0, 0, 8.0, 4.4))
    f.axes(xlabel="t^2\\,(\\mathrm{s^2})", ylabel="H\\,(\\mathrm{m})", xticks=[0.1, 0.2, 0.3], yticks=[0.5, 1.0, 1.5],
           xticklabels=["0.1", "0.2", "0.3"], yticklabels=["0.5", "1", "1.5"])
    c.path([f(0, 0), f(0.3, G_LOCAL * 0.3 / 2)], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(0, C), f(0.3, M * 0.3 + C)], color="accent", width=style.CURVE)
    for x, y, sx in zip(T2, FALL_H, ST2):
        f.errbar(x, y, sx=sx)
        c.point(f(x, y), color="ink", r=1.6)
