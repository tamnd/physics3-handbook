"""F2, Chapter 9, fig:lsq-exr-seconds (exr:lsq-seconds). The line of the lab near the seconds pendulum.

The fitted line F of _f2_09 (the weighted fit with the effective variances), T^2 = A + B L for L from 0.8 m to
1.0 m, with its band of +-F.u_at(L) drawn to scale: about 0.003 s^2, which at this scale is thinner than the line.
A dashed horizontal line at T^2 = PE_TS^2 = 4 s^2 meets the line at L = PE_LS, and a dashed vertical line drops from
there to the axis of L, where PE_LS is marked L_s. The asserts check the numbers of the exercise and the frame.
"""

from _f2_09 import PE_LS, PE_TS, F

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert (f"{F.A:.6f}", f"{F.B:.6f}", f"{F.uA:.7f}", f"{F.uB:.7f}") == ("0.327035", "4.022173", "0.0064064",
                                                                       "0.0075298")
assert f"{F.cAB:.4e}" == "-4.2515e-05"
Y4 = PE_TS ** 2
assert Y4 == 4.0 and abs(F.at(PE_LS) - Y4) < 1e-12 and 0.90 < PE_LS < 0.92
X0, X1, Y0, Y1 = 0.78, 1.02, 3.45, 4.45
LS = [0.8 + 0.2 * k / 100 for k in range(101)]
assert Y0 < F.at(0.8) - F.u_at(0.8) and F.at(1.0) + F.u_at(1.0) < Y1
assert max(F.u_at(x) for x in LS) < 0.004       # s^2: the band is far thinner than the frame
XT = (0.80, 0.85, 0.90, 0.95, 1.00)

ALT = ("A plot of T^2 in s^2, from 3.6 to 4.4, against L in m, from 0.80 to 1.00. A straight line, labelled fit "
       "(simulated), rises from about 3.54 at 0.80 m to about 4.35 at 1.00 m; its band of plus or minus u(y0), "
       "about 0.003 s^2, is thinner than the line. A dashed horizontal line labelled T^2 = 4 s^2 runs from the axis "
       "of T^2 to the line, and from there a dashed vertical line drops to the axis of L at the mark L_s, a little "
       "past 0.90 m.")


@figure("f2-09-exr-seconds", size=(WIDE, 2.6), alt=ALT)
def exr_seconds(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 3.0, 2.2))
    f.axes("L", "T^2", "m", "s^2", xticks=XT, xticklabels=["0.80", "0.85", "", "0.95", "1.00"],
           yticks=(3.6, 3.8, 4.0, 4.2, 4.4), yticklabels=["3.6", "3.8", "4.0", "4.2", "4.4"], grid=False, over=0.12)
    band = [f(x, F.at(x) + F.u_at(x)) for x in LS] + [f(x, F.at(x) - F.u_at(x)) for x in reversed(LS)]
    c.region(band, color="accent")
    f.curve(F.at, 0.8, 1.0, color="accent", width=style.CURVE)
    c.segment(f(X0, Y4), f(PE_LS, Y4), color="ink", width=style.CTRL, dash="dashed")
    c.segment(f(PE_LS, Y4), f(PE_LS, Y0), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(0.80, Y4), r"T^2 = 4\;\mathrm{s^2}", pos="above right", gap=3)
    c.label(f(PE_LS, Y0), r"L_\mathrm{s}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.tick(f(PE_LS, Y0), (0, 1))
    c.label(f(0.99, F.at(0.99)), r"\text{fit (simulated)}", pos="above left", gap=4)
