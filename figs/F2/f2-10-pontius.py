"""F2, Chapter 10, fig:gof-pontius. The NIST data set Pontius fitted by a line and by a quadratic (sec:gof-pontius).

Real data, the NIST file Pontius read by _f2_10: 40 readings of a load cell, the 20 loads of run 1 and then the same 20
loads of run 2, in the order of the file. (a) The response PO_Y against the load PO_X, drawn in units of 10^6, with
the line PO_LIN and the quadratic PO_QUAD, which differ by less than the width of a line. (b) PO_NRES_LIN, the residuals
of the line in units of PO_S_PE, run 1 as dots and run 2 as open squares, with a dashed zero line and PO_CHI_LIN for
its nu at the top right. (c) PO_NRES_QUAD, those of the quadratic, drawn the same way, with PO_CHI_QUAD. The asserts
check the numbers of the caption.
"""

from _f2_10 import PO_CHI_LIN, PO_CHI_QUAD, PO_LIN, PO_N, PO_NRES_LIN, PO_NRES_QUAD, PO_QUAD, PO_X, PO_Y

from phb.figlib import figure, style
from phb.figlib import physics as ph

M = 1.0e6                                             # the loads are drawn in units of 10^6
RUNS = (range(0, 20), range(20, 40))                  # run 1, then run 2, in the order of the file
assert PO_N == 40 == len(PO_X) == len(PO_Y) == len(PO_NRES_LIN) == len(PO_NRES_QUAD)
assert PO_X[:20] == PO_X[20:] == sorted(set(PO_X))   # the same 20 loads in each run, rising
assert (f"{PO_X[0]:.0f}", f"{PO_X[19]:.0f}") == ("150000", "3000000")
assert f"{min(PO_NRES_LIN[0], PO_NRES_LIN[20]):.1f}" == "-19.9"    # at the lowest load
assert f"{min(PO_NRES_LIN[19], PO_NRES_LIN[39]):.1f}" == "-19.4"   # at the highest
assert f"{max(PO_NRES_LIN):.0f}" == "11"
for run in RUNS:                                      # each run traces the arch: low at both ends, high in the middle
    v = [PO_NRES_LIN[k] for k in run]
    assert v[0] < -18 and v[-1] < -18 and max(v) > 10 and 6 <= v.index(max(v)) <= 13
assert (f"{PO_CHI_LIN:.0f}", PO_LIN.nu) == ("3885", 38)
assert (f"{PO_CHI_QUAD:.1f}", PO_QUAD.nu) == ("33.8", 37)
assert 2.0 < max(abs(v) for v in PO_NRES_QUAD) < 2.1
assert max(abs(PO_LIN.at(x) - PO_QUAD.at(x)) for x in PO_X) < 0.003 * (max(PO_Y) - min(PO_Y))
assert (f"{PO_Y[0]:.2f}", f"{PO_Y[19]:.2f}") == ("0.11", "2.17") and max(PO_Y) < 2.2
SQ = 0.024                                            # half the side of a square, units of the drawing

ALT = ("Three panels, each against the load x in units of 10^6 from 0 to 3. (a) The response y, from 0 to 2.2: 40 "
       "dots on a straight line from near (0.15, 0.11) to near (3, 2.17), with a fitted line and a fitted curve on "
       "top of each other. (b) The residuals of the line in units of s_pe, from -25 to 30, with a dashed line at 0: "
       "dots for run 1 and open squares for run 2 lie on the same arch, -19.9 at the lowest load, up to about +11 in "
       "the middle and down to -19.4 at the highest. At the top right: chi^2 = 3885, nu = 38. (c) The residuals of "
       "the quadratic in units of s_pe, from -3 to 5, with a dashed line at 0: dots and open squares scattered "
       "between -2.1 and +2.0 with no pattern. At the top right: chi^2 = 33.8, nu = 37.")


def square(c, p):
    c.polygon([(p[0] - SQ, p[1] - SQ), (p[0] + SQ, p[1] - SQ), (p[0] + SQ, p[1] + SQ), (p[0] - SQ, p[1] + SQ)],
              color="ink", width=style.CTRL, fill="white")


def data(c):
    f = ph.Frame(c, (0, 3.2), (0, 2.2), box=(0, 0, 1.6, 1.9))
    f.axes("x/10^6", "y", "", "", xticks=(0, 1, 2, 3), yticks=(0, 1, 2), grid=False, over=0.12)
    f.curve(lambda x: PO_LIN.at(x * M), 0.15, 3.0, color="accent", width=style.VECTOR)
    f.curve(lambda x: PO_QUAD.at(x * M), 0.15, 3.0, color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(PO_X, PO_Y):
        f.point(x / M, y, color="ink", r=1.3)


def residuals(c, vals, yr, yticks, chi, nu):
    lo, hi = yr
    f = ph.Frame(c, (0, 3.2), yr, box=(0, 0, 1.6, 1.9))
    f.axes("x/10^6", r"d/s_\mathrm{pe}", "", "", xticks=(0, 1, 2, 3), yticks=yticks, grid=False, over=0.12)
    c.segment(f(0, 0), f(3.2, 0), color="muted", width=style.CTRL, dash="dashed")
    for k in RUNS[1]:
        square(c, f(PO_X[k] / M, vals[k]))
    for k in RUNS[0]:
        f.point(PO_X[k] / M, vals[k], color="accent", r=1.5)
    x, y = f(3.2, hi)
    c.label((x, y), chi, pos="below left", gap=1)
    c.label((x, y - 0.27), nu, pos="below left", gap=1)


@figure("f2-10-pontius", size=(5.3, 2.3), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def pontius(a, b, c):
    data(a)
    residuals(b, PO_NRES_LIN, (-25, 30), (-20, -10, 0, 10, 20), rf"\chi^2 = {PO_CHI_LIN:.0f}",
              rf"\nu = {PO_LIN.nu}")
    residuals(c, PO_NRES_QUAD, (-3, 5), (-2, -1, 0, 1, 2), rf"\chi^2 = {PO_CHI_QUAD:.1f}",
              rf"\nu = {PO_QUAD.nu}")
