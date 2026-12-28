"""Q1, Chapter 13, fig:sch-dyes. Two families of dyes against the box, eq:sch-dye, lambda = 8 m_e c L^2/(h (N + 1)).
(a) The symmetric cyanines of Autschbach (2007), Table 1, data/Q1/cyanine-dyes: the box length L =
sqrt(lambda h (N + 1)/(8 m_e c)) asked for by each measured band, with N = 2 n_homo pi electrons, against the number k
of extra units CH=CH, and the least-squares line. (b) The polyenes of Kuhn (1949), Table I, measured in hexane,
against the number j of double bonds, and the box with all bonds alike: N = 2j and L = (N + 1) 0.1405 nm. The program checks the four lengths, the slope 0.251 nm, and the box at j = 2 and 11.
"""

import math

from _q1_01 import H
from _q1_07 import fit_line, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: the box length in nanometres, from 0.6 to 1.8, against the number k of extra units, "
       "from 0 to 3. Four dots lie on a straight line that rises from 0.81 to 1.57. Graph b: the wavelength in "
       "nanometres, from 0 to 2000, against the number of double bonds, from 2 to 15. Eight dots for the measured "
       "polyenes rise slowly from 217 to 504 and level off. A dashed line for the box model rises steeply from 325 "
       "to about 2000.")

ME, C = 9.1093837015e-31, 299792458.0
CY = rows("cyanine-dyes", "cyanines")
PO = rows("cyanine-dyes", "polyenes")
KS = [int(r["k"]) for r in CY]
LS = [math.sqrt(float(r["lambda_exp_nm"]) * 1e-9 * H * (2 * int(r["n_homo"]) + 1) / (8 * ME * C)) * 1e9 for r in CY]
I0, SL = fit_line(KS, LS)
assert [f"{x:.3f}" for x in LS] == ["0.815", "1.066", "1.316", "1.570"] and f"{SL:.3f}" == "0.251"
JS = [int(r["double_bonds"]) for r in PO]
EX = [float(r["lambda_exp_nm"]) for r in PO]
assert JS == [2, 3, 4, 5, 6, 11, 12, 15] and EX[0] == 217 and EX[5] == 451 and EX[-1] == 504


def box(j):
    L = (2 * j + 1) * 0.1405e-9
    return 8 * ME * C * L * L / (H * (2 * j + 1)) * 1e9


assert f"{box(2):.0f}" == "325" and f"{box(11):.0f}" == "1497" and 1990 < box(15) < 2050


@figure("q1-13-dyes", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def dyes(a, b):
    g = ph.Frame(a, (-0.3, 3.3), (0.6, 1.8), box=(0, 0, 2.2, 1.7))
    g.axes("k", "L", "", "nm", xticks=(0, 1, 2, 3), yticks=(0.6, 1.0, 1.4, 1.8), grid=False, yat=-0.3)
    g.curve(lambda k: I0 + SL * k, -0.2, 3.2, color="accent", width=style.VECTOR, n=2)
    for k, L in zip(KS, LS):
        g.point(k, L, color="ink", r=1.8)
    a.caption = "cyanines"
    h = ph.Frame(b, (1, 16), (0, 2100), box=(0, 0, 2.2, 1.7))
    h.axes("", r"\lambda", "", "nm", xticks=(2, 5, 10, 15), yticks=(0, 500, 1000, 1500, 2000), grid=False, yat=1)
    b.text(h(16, 0) + (0.25, 0), "double bonds", pos="above left", size="footnotesize")
    h.curve(box, 2, 15, color="ink", width=style.VECTOR, dash="dashed", n=200)
    for j, lam in zip(JS, EX):
        h.point(j, lam, color="accent", r=1.8)
    b.text(h(11, box(11)), "box", pos="left", size="footnotesize")
    b.caption = "polyenes"
