"""F6, Chapter 7, fig:hyp-opening. The local p-value of a window slid across the four-lepton masses.

The p-value of the count in a window 9 GeV wide, on the background from sidebands 15 GeV wide that start 7.5 GeV
from each side of the centre, for centres from 110 to 160 GeV in steps of 0.5 GeV, from the 278 CMS events of the
open data (sims/F6/higgs4l/out/scan.csv). The scale is logarithmic, from 1 down to 10^-10. The dashed lines are the
one-sided p-values of 1 to 5 sigma. The dot is the window from 121 to 130 GeV of Chapter 1, 12 events on 4.2. The
two crosses are the smallest local p-values that ATLAS and CMS published in July 2012 from all their channels:
1.7e-9 (5.9 sigma) for ATLAS, at its mass 126.0 GeV, and 5.0 sigma for CMS near 125 GeV [@aad2012;
@chatrchyan2012].
"""
import math

from _f6_07 import SCAN, WINDOW, pval, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("scan.csv")
KEEP = [(m, p) for m, p in zip(T["m"], T["p"]) if 110 <= m <= 160]
assert len(KEEP) == 101 and abs(min(p for _, p in KEEP) - SCAN["p"]) < 1e-7
AT = {m: p for m, p in KEEP}
assert abs(AT[125.5] - WINDOW["p"]) < 1e-7 and abs(AT[123.0] - SCAN["p"]) < 1e-7
assert all(p > 0.02 for m, p in KEEP if m < 119 or m > 131)
ATLAS, CMS = (126.0, 1.7e-9), (125.0, pval(5.0))

ALT = ("A graph of the local p-value on a log scale from 1 down to 10 to the minus 10, against the mass from 110 to "
       "160 GeV. Dashed horizontal lines mark one to five sigma. A jagged line stays near 1 except for a dip "
       "between 119 and 131 GeV, where it falls to about 2 times 10 to the minus 4, between the 3 and 4 sigma "
       "lines. A dot on the dip at 125.5 GeV marks 12 events on 4.2. Two crosses lie lower: CMS at 5 sigma near "
       "125 GeV and ATLAS at 5.9 sigma at 126 GeV.")


@figure("f6-07-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (110, 160), (-10, 0), box=(0, 0, 4.3, 2.2))
    f.axes("m_{4\\ell}", "p", "GeV", "", xticks=[110, 120, 130, 140, 150, 160],
           yticks=[-10, -8, -6, -4, -2, 0], yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"],
           grid=False, over=0.1)
    for z in range(1, 6):
        y = math.log10(pval(z))
        c.segment(f(110, y), f(160, y), color="muted", width=style.GRID, dash="dashed")
        c.label(f(160, y), "%d\\sigma" % z, pos="right", size="footnotesize", color="muted")
    f.curve(([m for m, _ in KEEP], [math.log10(p) for _, p in KEEP]), color="accent", width=style.VECTOR)
    f.point(125.5, math.log10(WINDOW["p"]), r=1.6, color="ink")
    c.text(f(131, math.log10(WINDOW["p"])), "12 on 4.2", pos="right", size="footnotesize")
    for (m, p), name, side in ((ATLAS, "ATLAS", "right"), (CMS, "CMS", "left")):
        x, y = f(m, math.log10(p))
        c.segment((x - 0.05, y - 0.05), (x + 0.05, y + 0.05), color="ink", width=style.VECTOR)
        c.segment((x - 0.05, y + 0.05), (x + 0.05, y - 0.05), color="ink", width=style.VECTOR)
        c.text((x + (0.08 if side == "right" else -0.08), y), name, pos=side, size="footnotesize")
