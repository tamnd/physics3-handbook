"""Q1, Chapter 6, fig:rth-charge-radii. The equivalent radii R = sqrt(5/3) r_rms (eq:rth-equivalent-radius) of the
908 nuclei of the charge radii of Angeli and Marinova (2013), against A^(1/3), with the line of eq:rth-radius-law
fitted through the origin to the 834 nuclei with A >= 40."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import fit_origin, rows  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the radius R in femtometres, from 0 to 8, against the cube root of the mass number, from 0 to 7. "
       "About nine hundred small dots form a narrow band that rises from about 1 at the left to about 7.6 at the "
       "right. A straight line from the origin with the slope 1.2248 runs through the band. Labels mark the dots of "
       "helium 4, carbon 12, calcium 40, lead 208 and uranium 238. The dots of helium 4 and carbon 12 lie a little "
       "above the line.")

ROWS = rows("charge-radii", "charge-radii")
PTS = [(int(r["A"]), int(r["Z"]), math.sqrt(5 / 3) * float(r["R_fm"])) for r in ROWS]
HEAVY = [(a ** (1 / 3), rr) for a, _, rr in PTS if a >= 40]
R0 = fit_origin([x for x, _ in HEAVY], [y for _, y in HEAVY])
NAMED = {(4, 2): (r"^{4}\mathrm{He}", "below right"), (12, 6): (r"^{12}\mathrm{C}", "above left"),
         (40, 20): (r"^{40}\mathrm{Ca}", "above left"), (208, 82): (r"^{208}\mathrm{Pb}", "above left"),
         (238, 92): (r"^{238}\mathrm{U}", "below right")}
assert len(PTS) == 908 and len(HEAVY) == 834 and f"{R0:.4f}" == "1.2248"
RN = {(a, z): rr for a, z, rr in PTS if (a, z) in NAMED}
assert [f"{RN[k]:.4f}" for k in NAMED] == ["2.1631", "3.1890", "4.4896", "7.1020", "7.5615"]


@figure("q1-06-charge-radii", size=(FULL, 2.7), alt=ALT)
def charge_radii(c):
    g = ph.Frame(c, (0, 7), (0, 8), box=(0, 0, 6.0, 3.0))
    g.axes(r"A^{1/3}", "R", "", r"\mathrm{fm}", xticks=range(8), yticks=[0, 2, 4, 6, 8])
    for a, z, rr in PTS:
        g.point(a ** (1 / 3), rr, r=0.7, color="muted")
    g.curve(lambda x: R0 * x, 0, 6.5, label=r"R = 1.2248\,A^{1/3}\ \mathrm{fm}", at=0.55, pos="below right")
    for (a, z), (name, pos) in NAMED.items():
        g.point(a ** (1 / 3), RN[(a, z)], r=1.8)
        c.label(g(a ** (1 / 3), RN[(a, z)]), name, pos=pos, gap=7 if a == 4 else 4)
