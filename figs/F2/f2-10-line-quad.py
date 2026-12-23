"""F2, Chapter 10, fig:gof-line-quad. The rubber cord fitted with a line and with a quadratic (sec:gof-model-choice).

(a) The residuals OP_F2.res of the cord from its weighted line, in mm, against OP_M, with bars of OP_U, and the
quadratic OP_Q2 minus the line as a curve; the zero level is the line. (b) The normalized residuals of the line,
OP_F2.nres. (c) The normalized residuals of the quadratic, OP_Q2.nres. (b) and (c) have a grey band from -1 to +1.
The asserts check the numbers of the caption.
"""

from _f2_10 import OP_F2, OP_M, OP_Q2, OP_U

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert (f"{OP_F2.A:.1f}", f"{OP_F2.B:.1f}", OP_U) == ("200.0", "401.7", 1.0)
assert (f"{OP_F2.chi2:.1f}", OP_F2.nu) == ("50.2", 8) and (f"{OP_Q2.chi2:.1f}", OP_Q2.nu) == ("11.3", 7)
assert max(abs(z) for z in OP_Q2.nres) < 2
Z = OP_F2.nres
assert Z[0] < 0 < max(Z) and Z[-1] < 0 and Z[-2] < 0 and all(z > 0 for z in Z[1:8])
assert [f"{v:.1f}" for v in (Z[0], max(Z), Z[-1])] == ["-4.3", "2.6", "-3.8"]
assert [f"{v:.1f}" for v in (min(OP_Q2.nres), max(OP_Q2.nres))] == ["-1.7", "1.4"]


def bend(m):
    return OP_Q2.at(m) - OP_F2.at(m)


assert [f"{bend(m):.1f}" for m in (0.05, 0.275, 0.5)] == ["-3.3", "2.2", "-3.3"] and min(Z) - 1 > -6
assert sum(z > 1 for z in Z) == 4 and Z[0] < -1 and Z[-1] < -1

ALT = ("Three panels. (a) A plot of d in mm, from -6 to 4.5, against the load m in kg, from 0 to 0.55: a line at zero,"
       " ten dots with bars of plus and minus 1 mm, from -4.3 at the first up to +2.6 and down to -3.8 at the last, "
       "and a curve that bows up through them, from -3.3 at m = 0.05 kg up to +2.2 in the middle and back down to -3.3"
       " at 0.5 kg. (b) The normalized residuals z of the line, from -5 to 4.5, against m, with a grey band from -1 to"
       " +1 and the label chi-square = 50.2: the dots form an arch, the first and the last far below the band and four"
       " in the middle above it. (c) The normalized residuals z of the quadratic on the same scale, labelled "
       "chi-square = 11.3: the dots lie between -1.7 and +1.4, with no pattern.")


def frame(c, yr, yname, yunit):
    f = ph.Frame(c, (0, 0.55), yr, box=(0, 0, 1.45, 1.85))
    f.axes("m", yname, "kg", yunit, xticks=(0, 0.25, 0.5), yticks=(-4, -2, 0, 2, 4), grid=False, over=0.1)
    return f


def band(c, f):
    c.polygon([f(0, -1), f(0.55, -1), f(0.55, 1), f(0, 1)], color="muted", width=style.CONSTR,
              fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(0.55, 0), color="muted", width=style.CONSTR)


@figure("f2-10-line-quad", size=(5.3, 2.4), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def line_quad(a, b, c):
    f = frame(a, (-6, 4.5), "d", "mm")
    a.segment(f(0, 0), f(0.55, 0), color="ink", width=style.VECTOR)
    f.curve(bend, 0.03, 0.52, color="accent", width=style.CURVE)
    f.errorbars(OP_M, OP_F2.res, yerr=OP_U, color="ink", r=1.6, cap=2.5)
    for cv, fit in ((b, OP_F2), (c, OP_Q2)):
        g = frame(cv, (-5, 4.5), "z", "")
        band(cv, g)
        for m, z in zip(OP_M, fit.nres):
            g.point(m, z, color="accent", r=1.7)
        cv.label(g(0.3, 4.5), rf"\chi^2 = {fit.chi2:.1f}", pos="below", gap=1)
