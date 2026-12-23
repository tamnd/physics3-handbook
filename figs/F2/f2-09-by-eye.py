"""F2, Chapter 9, fig:lsq-by-eye. The line through the end points and the least-squares line of the spring
(sec:lsq-linear-laws).

The five simulated lengths SP_L against the masses SP_M differ from a straight line by a millimetre or two, which a
plot of L itself over 0.2 m cannot show. So the vertical axis is L - L_r in mm, with the reference line
L_r = AR + BR m (AR = 0.250 m, BR = 0.490 m/kg, the rounded intercept and slope); every straight line stays straight.
The dots carry bars of SP_SIGMA. The dashed line joins the first and the last point (SP_A_ENDS, SP_B_ENDS); the solid
line is the least-squares line (SP_A, SP_B). A legend gives both slopes. The asserts check the numbers of the caption
and that the fourth point lies below both lines.
"""

from _f2_09 import SP_A, SP_A_ENDS, SP_B, SP_B_ENDS, SP_L, SP_M, SP_SIGMA

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

AR, BR = round(SP_A, 2), round(SP_B_ENDS, 2)
assert (AR, BR) == (0.25, 0.49)


def dev(m, y):
    """L - L_r in mm."""
    return 1000 * (y - AR - BR * m)


DEV = [dev(m, y) for m, y in zip(SP_M, SP_L)]
X0, X1 = 0.05, 0.55
assert (f"{SP_SIGMA * 1000:.1f}", f"{SP_B_ENDS:.3f}", f"{SP_B:.3f}") == ("1.5", "0.490", "0.487")
assert SP_L[3] < min(SP_A + SP_B * SP_M[3], SP_A_ENDS + SP_B_ENDS * SP_M[3])
assert [f"{v:.1f}" for v in DEV] == ["1.0", "1.0", "0.0", "-2.0", "1.0"]
assert [f"{dev(m, SP_A + SP_B * m):.1f}" for m in (0.1, 0.5)] == ["0.8", "-0.4"]
assert abs(dev(0.3, SP_A_ENDS + SP_B_ENDS * 0.3) - 1.0) < 1e-9 and abs(SP_B_ENDS - BR) < 1e-12

ALT = ("A plot of L - L_r in mm, from -6 to 5, against the mass m in kg, from 0 to 0.6, where a note at the top gives "
       "L_r = 0.250 m + (0.490 m/kg) m. Five dots with error bars of 1.5 mm stand at m = 0.1, 0.2, 0.3, 0.4 and 0.5 "
       "kg, at 1.0, 1.0, 0.0, -2.0 and 1.0 mm. A dashed line, level at 1.0 mm, passes through the first and the last "
       "dot. A solid line falls from 0.8 mm at m = 0.1 kg to -0.4 mm at m = 0.5 kg. The fourth dot lies below both "
       "lines. A legend at the bottom left reads: dashed, end points, B = 0.490 m/kg; solid, least squares, "
       "B = 0.487 m/kg. The word simulated stands in the upper right corner.")


@figure("f2-09-by-eye", size=(WIDE, 2.6), alt=ALT)
def by_eye(c):
    f = ph.Frame(c, (0, 0.6), (-6, 5), box=(0, 0, 3.0, 2.2))
    f.axes("m", r"L - L_\mathrm{r}", "kg", "mm", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           yticks=(-6, -4, -2, 0, 2, 4), grid=False, over=0.12)
    ends = lambda m: dev(m, SP_A_ENDS + SP_B_ENDS * m)   # noqa: E731
    fit = lambda m: dev(m, SP_A + SP_B * m)              # noqa: E731
    f.curve(ends, X0, X1, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(fit, X0, X1, color="accent")
    f.errorbars(SP_M, DEV, yerr=1000 * SP_SIGMA, color="ink", r=1.8, cap=3.0)
    c.label(f(0.02, 4.3), rf"L_\mathrm{{r}} = {AR:.3f}\ \mathrm{{m}} + ({BR:.3f}\ \mathrm{{m/kg}})\,m",
            pos="right", gap=0)
    for k, (name, b, col, dash, w) in enumerate(((r"\text{end points}", SP_B_ENDS, "ink", "dashed", style.VECTOR),
                                                 (r"\text{least squares}", SP_B, "accent", "solid", style.CURVE))):
        y = -4.3 - 1.1 * k
        c.segment(f(0.02, y), f(0.08, y), color=col, width=w, dash=dash)
        c.label(f(0.09, y), rf"{name},\ B = {b:.3f}\ \mathrm{{m/kg}}", pos="right", gap=0)
    c.label(f(0.6, 4.3), r"\text{simulated}", pos="left", gap=0, color="muted")
