"""F2, Chapter 9, fig:lsq-band. The band of the weighted pendulum line (sec:lsq-parameter-uncertainty).

(a) The six points PE_L, PE_T2 and the line of P = _f2_09.PE_FIT from L = 0 to 2 m, with the band
P.at(x) +- 50 P.u_at(x) shaded: fifty times wider than the band itself, so that it can be seen. (b) P.u_at(x) against
x from 0 to 2 m (solid), with dots at x = 0, at the weighted centroid P.xm, where it is least, P_UYM = 1/sqrt(W), and at
x = P_X0 = 2; the dashed curve is P.u_at(x, cov=False), the same without the covariance. The asserts check the printed
numbers of the caption and that the dashed curve lies above the solid one for every x > 0.
"""

from _f2_09 import P, P_UY0, P_UY_0, P_UYM, P_X0, PE_L, PE_T2

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

K = 50                                               # the band is drawn K times wider
assert (f"{P_UYM:.4f}", f"{P.xm:.3f}", f"{P_UY_0:.4f}", f"{P_UY0:.4f}") == ("0.0029", "0.737", "0.0060", "0.0096")
assert P_X0 == 2.0 and abs(P.u_at(P.xm) - P_UYM) < 1e-15
assert abs(P.u_at(0.0) - P_UY_0) < 1e-15 and abs(P.u_at(P_X0) - P_UY0) < 1e-15
XS = [k / 100 for k in range(201)]
assert all(P.u_at(x, cov=False) > P.u_at(x) for x in XS[1:])
assert min(XS, key=P.u_at) == round(P.xm, 2)
YMAX = 0.020
assert P.u_at(2.0, cov=False) < YMAX

ALT = ("Two panels. (a) A plot of T^2 in s^2, from 0 to 9, against L in m, from 0 to 2. Six dots at L = 0.30 to "
       "1.50 m lie on a straight line that runs from 0.33 at L = 0 to 8.37 at L = 2. A thin shaded band along the "
       "line, labelled band times 50, is narrowest among the dots and widens toward both ends. (b) A plot of u(y_0) "
       "in s^2, from 0 to 0.020, against L from 0 to 2. A solid curve starts at 0.0060 at L = 0, falls to its "
       "lowest point, 0.0029, at L = 0.737 m, and rises to 0.0096 at L = 2; the three points are marked with dots "
       "and labelled with these values. A dashed curve, labelled without covariance at the top left, starts at "
       "the same 0.0060 at L = 0 and lies above the solid curve everywhere else, reaching 0.0156 at L = 2.")


def band(c):
    f = ph.Frame(c, (0, 2), (0, 9), box=(0, 0, 2.2, 1.9))
    f.axes("L", "T^2", "m", "s^2", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 2, 4, 6, 8), grid=False, over=0.12)
    up = f.pts(XS, [P.at(x) + K * P.u_at(x) for x in XS])
    lo = f.pts(XS, [P.at(x) - K * P.u_at(x) for x in XS])
    c.polygon(list(up) + list(lo[::-1]), color="accent", width=style.CONSTR, fill=tint("accent", 0.6))
    f.curve(P.at, 0, 2, color="accent", width=style.VECTOR)
    for x, y in zip(PE_L, PE_T2):
        f.point(x, y, color="ink", r=1.8)
    c.label(f(1.6, P.at(1.6)), rf"\text{{band}} \times {K}", pos="below right", gap=12, color="accent")


def u_curve(c):
    f = ph.Frame(c, (0, 2), (0, YMAX), box=(0, 0, 2.2, 1.9))
    f.axes("L", "u(y_0)", "m", "s^2", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 0.005, 0.010, 0.015, 0.020),
           yticklabels=["0", "0.005", "0.010", "0.015", "0.020"], grid=False, over=0.12)
    f.curve(lambda x: P.u_at(x, cov=False), 0, 2, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(P.u_at, 0, 2, color="accent")
    for x, v, pos, gap in ((0.0, P_UY_0, "above right", 20), (P.xm, P_UYM, "below", 5), (P_X0, P_UY0, "right", 4)):
        f.point(x, v, color="accent", r=2.0)
        c.label(f(x, v), f"{v:.4f}", pos=pos, gap=gap, color="accent")
    # above the whole dashed curve and clear of the ticks, since the vi words are long
    c.label(f(0.08, 0.0178), r"\text{without covariance}", pos="right", gap=0)
    assert P.u_at(2.0, cov=False) < 0.0178 - 0.0018


@figure("f2-09-band", size=(5.2, 2.3), panels=2, share=False, ratios=(1, 1), alt=ALT)
def band_fig(a, b):
    band(a)
    u_curve(b)
