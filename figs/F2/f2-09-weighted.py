"""F2, Chapter 9, fig:lsq-weighted. Equal weights and weights 1/u^2 for the spring (sec:lsq-weighted).

The five simulated lengths SP_L against the masses SP_M with bars of SP_U_W: the fourth point 6 mm, the others 1.5 mm.
As in fig:lsq-by-eye the vertical axis is L - L_r in mm with the reference line L_r = AR + BR m (0.250 m, 0.490 m/kg),
so that millimetres show; straight lines stay straight and vertical distances keep their lengths. The dashed line is
the fit with equal weights SP_FIT, the solid line the weighted fit SP_WFIT; a double arrow beside the fourth point
marks its residual SP_WFIT.res[3] from the weighted line. A legend gives both slopes. The asserts check the numbers of
the caption, that the weighted line passes closer to the four points with small bars, and the layout of the labels.
"""

from _f2_09 import SP_A, SP_B, SP_B_ENDS, SP_FIT, SP_L, SP_M, SP_U_W, SP_WFIT

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

AR, BR = round(SP_A, 2), round(SP_B_ENDS, 2)
assert (AR, BR) == (0.25, 0.49) and abs(SP_FIT.A - SP_A) < 1e-12 and abs(SP_FIT.B - SP_B) < 1e-12


def dev(m, y):
    """L - L_r in mm."""
    return 1000 * (y - AR - BR * m)


DEV = [dev(m, y) for m, y in zip(SP_M, SP_L)]
X0, X1 = 0.05, 0.55
D4 = SP_WFIT.res[3]
assert [f"{1000 * u:.1f}" for u in SP_U_W] == ["1.5", "1.5", "1.5", "6.0", "1.5"]
assert (f"{SP_FIT.B:.3f}", f"{SP_WFIT.B:.4f}", f"{1000 * D4:.1f}") == ("0.487", "0.4895", "-2.6")
small = [0, 1, 2, 4]
assert sum(SP_WFIT.res[i] ** 2 for i in small) < sum(SP_FIT.res[i] ** 2 for i in small)
assert [f"{v:.1f}" for v in DEV] == ["1.0", "1.0", "0.0", "-2.0", "1.0"]
assert [f"{dev(m, SP_WFIT.at(m)):.1f}" for m in (0.1, 0.5)] == ["0.8", "0.6"]
assert [f"{dev(m, SP_FIT.at(m)):.1f}" for m in (0.1, 0.5)] == ["0.8", "-0.4"]

ALT = ("A plot of L - L_r in mm, from -9 to 9, against the mass m in kg, from 0 to 0.6, where a note at the top gives "
       "L_r = 0.250 m + (0.490 m/kg) m. Five dots at m = 0.1, 0.2, 0.3, 0.4 and 0.5 kg, at 1.0, 1.0, 0.0, -2.0 and "
       "1.0 mm. The fourth dot has an error bar of 6 mm, from -8 to 4 mm, and the others bars of 1.5 mm. A dashed "
       "line falls from 0.8 mm at m = 0.1 kg to -0.4 mm at m = 0.5 kg; a solid line falls only from 0.8 to 0.6 mm and "
       "passes close to the four dots with small bars. A double arrow beside the fourth dot, labelled d_4 = -2.6 mm, "
       "runs from the dot up to the solid line. A legend at the top reads: dashed, equal weights, B = 0.487 m/kg; "
       "solid, weighted, B = 0.4895 m/kg. The word simulated stands in the lower right corner.")


@figure("f2-09-weighted", size=(WIDE, 2.9), alt=ALT)
def weighted(c):
    f = ph.Frame(c, (0, 0.6), (-9, 9), box=(0, 0, 3.0, 2.6))
    f.axes("m", r"L - L_\mathrm{r}", "kg", "mm", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           yticks=(-8, -6, -4, -2, 0, 2, 4, 6, 8), yticklabels=["-8", "", "-4", "", "0", "", "4", "", "8"],
           grid=False, over=0.12)
    f.curve(lambda m: dev(m, SP_FIT.at(m)), X0, X1, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda m: dev(m, SP_WFIT.at(m)), X0, X1, color="accent")
    f.errorbars(SP_M, DEV, yerr=[1000 * u for u in SP_U_W], color="ink", r=1.8, cap=3.0)
    x4 = SP_M[3] + 0.035
    c.segment(f(x4, DEV[3]), f(x4, DEV[3] - 1000 * D4), color="accent", width=style.CTRL, arrow="<->")
    c.label(f(x4, DEV[3] - 0.6), rf"d_4 = {1000 * D4:.1f}\ \mathrm{{mm}}", pos="right", gap=2, color="accent")
    for k, (name, b, nd, col, dash, w) in enumerate(((r"\text{equal weights}", SP_FIT.B, 3, "ink", "dashed",
                                                      style.VECTOR),
                                                     (r"\text{weighted}", SP_WFIT.B, 4, "accent", "solid",
                                                      style.CURVE))):
        y = 7.5 - 1.3 * k
        c.segment(f(0.02, y), f(0.08, y), color=col, width=w, dash=dash)
        c.label(f(0.09, y), rf"{name},\ B = {b:.{nd}f}\ \mathrm{{m/kg}}", pos="right", gap=0)
    c.label(f(0.02, 4.9), rf"L_\mathrm{{r}} = {AR:.3f}\ \mathrm{{m}} + ({BR:.3f}\ \mathrm{{m/kg}})\,m",
            pos="right", gap=0)
    c.label(f(0.6, -7.6), r"\text{simulated}", pos="left", gap=0, color="muted")
