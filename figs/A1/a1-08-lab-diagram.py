"""A1, Chapter 8, fig:hrd-lab-diagram. The diagram of the lab lab:hrd-gaia from the random sample of the stars within
100 pc (data/A1/gaia-dr3-100pc, sample-100pc.csv), with the cut of the simulation hrdiagram: a star is kept when its
parallax is known to better than 10 percent.

The figure draws one star in six of the 11 011 stars of the sample that have G and BP-RP (every sixth in the order
of source_id, 1836 stars): the 1302 of them that the cut keeps as dark dots, the 534 it removes as light dots. Each
kept star with an error of M_G above 0.05 mag has a bar of plus and minus one error, (5 / ln 10) sigma_parallax /
parallax; 297 have one. The counts of the caption are those of all 11 011 stars, from
sims/A1/hrdiagram/out/cuts.csv: the cut keeps 7765, 1218 of them below the white-dwarf line M_G = 10 + 2.5 (BP-RP),
which is drawn dashed.

The Sun is the G2 V star of Pecaut and Mamajek (2013), BP-RP = 0.823 and M_G = 4.635. It is the still of the moving
figure hrd-gaia-cut at its start, the cut of 10 percent.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_08_gaia as g

XR, YR = (-0.8, 5.4), (22.0, -2.0)
BOX = (0.0, 0.0, 7.4, 4.8)
CUT = 0.1
BAR = 0.05

ST = g.stars()
g.check(ST)
SUB = g.subset(ST)
KEPT = [s for s in SUB if s["err"] < CUT * s["plx"]]
OUT = [s for s in SUB if not s["err"] < CUT * s["plx"]]
BARS = [s for s in KEPT if s["sig"] > BAR]
assert (len(SUB), len(KEPT), len(OUT), len(BARS)) == (1836, 1302, 534, 297)
assert all(XR[0] < s["bprp"] < XR[1] and YR[1] < s["mg"] < YR[0] for s in SUB)
assert max(s["sig"] for s in KEPT) < 0.2172
FULLCUT = g.summary(ST, CUT)
assert (FULLCUT["n"], FULLCUT["wd"]) == (7765, 1218)

ALT = ("A diagram of absolute magnitude in the Gaia G band, from minus 2 at the top to 22 at the bottom, against the "
       "colour BP minus RP from minus 0.8 to 5.4, with one star in six of a random sample of stars within 100 "
       "parsecs. Dark dots are the stars whose parallax is known to better than 10 percent; light grey dots are the "
       "stars that this cut removes. The dark dots form a narrow main sequence from colour 0 and magnitude 1 down to "
       "colour 4.5 and magnitude 15, two giants near colour 1.3 and magnitudes minus 0.5 and 0.4, and a thin band "
       "of white dwarfs below a dashed line, from colour minus 0.4 at magnitude 10 to colour 1.5 at magnitude 15. "
       "More dark dots, with short vertical error bars up to about 0.2 magnitudes each way, fill a patch between the "
       "white dwarfs and the main sequence, from colour 1 to 3 near magnitude 15. The light grey dots lie in the "
       "same patch and a little below it, from magnitude 14 to 18. A ring on the main sequence at colour 0.82 and "
       "magnitude 4.6 marks the Sun.")


@figure("a1-08-lab-diagram", size=(FULL, 3.6), aspect="auto", alt=ALT)
def lab_diagram(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    for s in OUT:
        c.point(f(s["bprp"], s["mg"]), color=tint("muted", 0.55), r=0.75)
    c.segment(f(-0.8, 8.0), f(4.8, 22.0), color="muted", width=style.CTRL, dash="dashed")
    for s in KEPT:
        c.point(f(s["bprp"], s["mg"]), color="ink", r=0.75)
    for s in BARS:
        c.segment(f(s["bprp"], s["mg"] - s["sig"]), f(s["bprp"], s["mg"] + s["sig"]), color="accent",
                  width=style.CTRL)
    f.axes(r"G_\mathrm{BP} - G_\mathrm{RP}", r"M_G", "", "", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 4, 8, 12, 16, 20], grid=False, over=(0.2, 0.15))
    c.circle(f(*g.SUN), 0.09, color="accent", width=style.VECTOR)
    c.segment(f(*g.SUN) + (-0.09, 0), f(0.15, g.SUN[1]), color="accent", width=style.CTRL)
    c.text(f(0.15, g.SUN[1]), "Sun", pos="left", gap=1, color="accent", size="footnotesize")
    c.text(f(2.5, 7.0), "main sequence", pos="right", gap=2, size="footnotesize", halo=True)
    c.text(f(1.45, 0.0), "giants", pos="right", gap=2, size="footnotesize", halo=True)
    c.text(f(-0.7, 17.2), "white dwarfs", pos="right", gap=0, size="footnotesize", halo=True)
    c.point(f(3.2, -0.6), color="ink", r=1.2)
    c.text(f(3.2, -0.6), r"kept, $\sigma_\varpi/\varpi < 0.1$", pos="right", gap=3, size="footnotesize")
    c.point(f(3.2, 0.6), color=tint("muted", 0.55), r=1.2)
    c.text(f(3.2, 0.6), "removed by the cut", pos="right", gap=3, size="footnotesize")
    c.segment(f(3.2, 1.55), f(3.2, 2.05), color="accent", width=style.CTRL)
    c.text(f(3.2, 1.8), r"$\pm\sigma_{M_G}$ where it is above 0.05", pos="right", gap=3, size="footnotesize")
