"""A1, Chapter 8, fig:hrd-lab-hyades. The Hyades on the diagram of the lab lab:hrd-gaia: the 510 members of the
cluster with G and BP-RP (sims/A1/hrdiagram/out/hyades.csv, from data/A1/gaia-dr3-hyades, the members of Gaia
Collaboration, Babusiaux and others 2018 with their Gaia DR3 values), over the field stars of fig:hrd-lab-diagram (one
star in six of the random sample within 100 pc, those with the parallax known to better than 10 percent).

Each member has its own parallax, so its M_G does not depend on where it sits in the depth of the cluster. The members
form a sequence narrower than the field: about a running median of their own, the 16th and 84th percentiles of M_G
are 0.19 mag above and 0.12 mag below, against about 0.4 mag each way for the field. The cluster has 9 white dwarfs,
between BP-RP = -0.39 and -0.09 and M_G = 10.4 and 12.1, and 2 giants near BP-RP = 1.2 and M_G = 0.1. Its brightest
main-sequence stars lie near M_G = 0.8 to 1, with one at M_G = 0.07. The Sun is the G2 V star of Pecaut and Mamajek
(2013).
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_08_gaia as g

XR, YR = (-0.8, 5.4), (22.0, -2.0)
BOX = (0.0, 0.0, 7.4, 4.8)

ST = g.stars()
g.check(ST)
FIELD = [s for s in g.subset(ST) if s["err"] < 0.1 * s["plx"]]
HY = [(float(r["bp_rp"]), float(r["mg"]), r["group"]) for r in g.sim_hyades()]
assert len(FIELD) == 1302 and len(HY) == 510
assert sum(k == "WD" for *_, k in HY) == 9 and sum(k == "G" for *_, k in HY) == 2
WD = [(x, y) for x, y, k in HY if k == "WD"]
assert -0.40 < min(x for x, _ in WD) and max(x for x, _ in WD) < -0.08
assert 10.3 < min(y for _, y in WD) and max(y for _, y in WD) < 12.1
assert all(XR[0] < x < XR[1] and YR[1] < y < YR[0] for x, y, _ in HY)

ALT = ("The diagram of absolute magnitude in the Gaia G band against the colour BP minus RP of the lab, with the "
       "field stars within 100 parsecs as light grey dots and the 510 members of the Hyades cluster as dark red "
       "dots. The Hyades lie on a main sequence that runs from colour 0.2 and magnitude 1 down to colour 4.4 and "
       "magnitude 14.5, narrower than the band of the field stars and along its upper edge. Two members sit apart as "
       "giants near colour 1.2 and magnitude 0.1, and nine sit far below as white dwarfs, near colour minus 0.4 to "
       "minus 0.1 and magnitude 10.4 to 12. A ring on the main sequence at colour 0.82 and magnitude 4.6 marks the "
       "Sun.")


@figure("a1-08-lab-hyades", size=(FULL, 3.6), aspect="auto", alt=ALT)
def lab_hyades(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    for s in FIELD:
        c.point(f(s["bprp"], s["mg"]), color=tint("muted", 0.55), r=0.75)
    for x, y, _ in HY:
        c.point(f(x, y), color="accent", r=0.9)
    f.axes(r"G_\mathrm{BP} - G_\mathrm{RP}", r"M_G", "", "", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 4, 8, 12, 16, 20], grid=False, over=(0.2, 0.15))
    c.circle(f(*g.SUN), 0.09, color="ink", width=style.VECTOR)
    c.segment(f(*g.SUN) + (-0.09, 0), f(0.15, g.SUN[1]), color="ink", width=style.CTRL)
    c.text(f(0.15, g.SUN[1]), "Sun", pos="left", gap=1, size="footnotesize")
    c.text(f(1.35, 0.1), "giants of the Hyades", pos="right", gap=2, size="footnotesize", halo=True)
    c.text(f(0.0, 11.2), "white dwarfs of the Hyades", pos="right", gap=4, size="footnotesize", halo=True)
    c.point(f(3.2, -0.6), color="accent", r=1.2)
    c.text(f(3.2, -0.6), "members of the Hyades", pos="right", gap=3, size="footnotesize")
    c.point(f(3.2, 0.6), color=tint("muted", 0.55), r=1.2)
    c.text(f(3.2, 0.6), "field stars within 100 pc", pos="right", gap=3, size="footnotesize")
