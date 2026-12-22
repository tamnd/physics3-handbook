"""Q1, Chapter 5, fig:xry-levels. The levels of the inner electrons of molybdenum, a scheme not to scale: the K edge
at 20.0 keV, the lines K-alpha (the mean, 17.4 keV) from L to K and K-beta 1 (19.6 keV) from M to K, and L-alpha from
M to L, with the energies of the NIST database, data/Q1/nist-xray."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import k_alpha, line  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("An energy diagram with horizontal lines. The top line, labelled free electron 0, is at zero. Below it are "
       "short lines labelled M and L, and far below a line labelled K at minus 20.0 keV. An arrow labelled K edge "
       "20.0 keV goes up from K to zero. Two downward arrows end on K: a short one from L labelled K alpha 17.4 keV "
       "and a longer one from M labelled K beta 19.6 keV. A short downward arrow from M to L is labelled L alpha.")

EDGE, KA, KB = line("Mo", "Kedge") / 1000, k_alpha("Mo") / 1000, line("Mo", "KM3") / 1000
assert [f"{x:.1f}" for x in (EDGE, KA, KB)] == ["20.0", "17.4", "19.6"]
Y0, YM, YL, YK = 0.0, -0.45, -1.0, -2.9     # the heights of the levels in the drawing, not to scale
X0, X1 = 0.0, 5.2


@figure("q1-05-levels", size=(WIDE, 2.6), alt=ALT)
def levels(c):
    c.segment((X0, Y0), (X1, Y0), color="ink", width=style.CURVE)
    c.text((X1, Y0), "free electron, 0", pos="right", gap=4)
    for y, name in ((YM, "M"), (YL, "L"), (YK, "K")):
        c.segment((X0 if name == "K" else X0 + 1.2, y), (X1, y), color="ink", width=style.CURVE)
        c.label((X1, y), rf"\mathrm{{{name}}}", pos="right", gap=4)
    c.text((X1, YK), r"$-20.0$ keV", pos="below left", gap=4)
    c.arrow((0.6, YK), (0.6, Y0), color="ink", width=style.VECTOR)
    c.text((0.6, (YK + Y0) / 2), "K edge", pos="left", gap=4)
    c.text((0.6, (YK + Y0) / 2 - 0.3), "20.0 keV", pos="left", gap=4)
    c.arrow((1.9, YL), (1.9, YK), color="accent", width=style.VECTOR)
    c.label((1.9, (YL + YK) / 2), r"\mathrm{K}\alpha", pos="right", color="accent", gap=3)
    c.text((1.9, (YL + YK) / 2 - 0.3), "17.4 keV", pos="right", color="accent", gap=3)
    c.arrow((3.4, YM), (3.4, YK), color="accent", width=style.VECTOR)
    c.label((3.4, (YM + YK) / 2), r"\mathrm{K}\beta", pos="right", color="accent", gap=3)
    c.text((3.4, (YM + YK) / 2 - 0.3), "19.6 keV", pos="right", color="accent", gap=3)
    c.arrow((4.3, YM), (4.3, YL), color="accent", width=style.VECTOR)
    c.label((4.3, (YM + YL) / 2), r"\mathrm{L}\alpha", pos="right", color="accent", gap=3)
