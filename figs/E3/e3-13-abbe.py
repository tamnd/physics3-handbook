"""E3, Chapter 13, fig:lim-abbe. The Abbe diagram of the 26 glasses of SCHOTT of the data set (_e3_13b).

(a) n_d against V_d, both from the SPECS of the files (extract/glasses.csv), with V_d growing to the left: the data
x is -V_d, and the ticks carry V_d. A dashed line at V_d = 50 parts the crown glasses (left) from the flint glasses
(right). Named: N-BK7 (in the accent), N-LAK33B, N-SF11 and N-SF66.
(b) The resonance lambda0 of one term fitted through the F and C indices of each glass (one_term, eq:lim-straight)
against V_d on the same axis, with the curve V_d lambda0^2 = 0.617 um^2, the mean of the 26 glasses.
Asserted (der:lim-cauchy and the text after eq:lim-abbe-resonance): lambda0 runs from 85 nm (N-FK51A) to 172 nm
(N-SF66); V_d lambda0^2 lies between 0.606 and 0.640 um^2 with the mean 0.617; the factor 2 n_d/(n_d + 1) runs from
1.20 to 1.32; eq:lim-abbe-resonance gives V_d from 3 % to 12 % higher than the catalogue, with
Delta_FC = 1.910 um^-2; N-LAK33B has n_d = 1.755 and V_d = 52.3; N-BK7 has lambda0 = 97.5 nm.
"""

import numpy as np

from _e3_13 import W
from _e3_13b import C_NM, F_NM, GLASSES, one_term
from phb.figlib import figure, style
from phb.figlib import physics as ph

DFC = 1e6 / F_NM ** 2 - 1e6 / C_NM ** 2
assert round(DFC, 3) == 1.910
ROWS = []
for _g, _d in GLASSES.items():
    _b, _l0 = one_term(_g)
    ROWS.append((_g, _d["nd"], _d["Vd"], _l0))
L0 = {g: l0 for g, _, _, l0 in ROWS}
VL2 = [v * (l0 / 1000) ** 2 for _, _, v, l0 in ROWS]
MEAN = sum(VL2) / len(VL2)
FAC = [2 * n / (n + 1) for _, n, _, _ in ROWS]
RATIO = [2 * n / (n + 1) / ((l0 / 1000) ** 2 * DFC) / v for _, n, v, l0 in ROWS]
assert min(L0, key=L0.get) == "N-FK51A" and round(L0["N-FK51A"]) == 85
assert max(L0, key=L0.get) == "N-SF66" and round(L0["N-SF66"]) == 172
assert round(min(VL2), 3) == 0.606 and round(max(VL2), 3) == 0.640 and round(MEAN, 3) == 0.617
assert round(min(FAC), 2) == 1.20 and round(max(FAC), 2) == 1.32
assert round(100 * (min(RATIO) - 1)) == 3 and round(100 * (max(RATIO) - 1)) == 12
assert GLASSES["N-LAK33B"]["nd"] == 1.755 and GLASSES["N-LAK33B"]["Vd"] == 52.3
assert round(L0["N-BK7"], 1) == 97.5
NAMED = {"N-BK7": "above left", "N-LAK33B": "left", "N-SF11": "left", "N-SF66": "left"}
NAMED_B = {"N-FK51A": "below right", "N-BK7": "below right", "N-SF11": "below right", "N-SF66": "left"}
X0, X1 = -92.0, -15.0
VT = [90, 70, 50, 30]
BOX = (0.0, 0.0, 2.2, 1.65)

ALT = ("Two graphs of 26 optical glasses, with the Abbe number on the horizontal axis growing to the left, from 90 at "
       "the left to 20 at the right. (a) The index n d against the Abbe number. A dashed vertical line at 50 parts "
       "the crown glasses on the left from the flint glasses on the right. The points rise to the right, from "
       "N-FK51A with index 1.49 and Abbe number 84 to N-SF66 with index 1.92 and Abbe number 21; N-BK7 lies at "
       "1.517 and 64, and the lanthanum glass N-LAK33B lies high, at 1.755, but on the crown side, at 52. (b) The "
       "wavelength of one fitted resonance against the Abbe number. The points rise from 85 nanometres at the left "
       "to 172 nanometres at the right and lie on the curve V d times lambda 0 squared equals 0.617 square "
       "micrometres.")


@figure("e3-13-abbe", size=(W(1.0), 2.1), panels=2, share=False, alt=ALT)
def abbe(a, b):
    f = ph.Frame(a, (X0, X1), (1.45, 1.95), box=BOX)
    f.axes("V_\\mathrm{d}", "n_\\mathrm{d}", xticks=[-v for v in VT], xticklabels=[str(v) for v in VT],
           yticks=[1.5, 1.6, 1.7, 1.8, 1.9], yticklabels=["1.5", "1.6", "1.7", "1.8", "1.9"], grid=False,
           over=(0.15, 0.1))
    a.segment(f(-50, 1.45), f(-50, 1.95), color="muted", width=style.CTRL, dash="dashed")
    a.text(f(-71, 1.88), "crown", pos="center")
    a.text(f(-29, 1.52), "flint", pos="center")
    for g, nd, v, _ in ROWS:
        f.point(-v, nd, r=1.6, color="accent" if g == "N-BK7" else "ink")
    for g, pos in NAMED.items():
        d = GLASSES[g]
        a.text(f(-d["Vd"], d["nd"]), g, pos=pos, gap=3.5)

    h = ph.Frame(b, (X0, X1), (70, 190), box=BOX)
    h.axes("V_\\mathrm{d}", r"\lambda_0\;(\mathrm{nm})", xticks=[-v for v in VT], xticklabels=[str(v) for v in VT],
           yticks=[80, 120, 160], grid=False, over=(0.15, 0.1))
    vs = np.linspace(18.0, 92.0, 400)
    h.curve((-vs, 1000 * np.sqrt(MEAN / vs)), color="ink", width=style.VECTOR, dash="dashed")
    for g, nd, v, l0 in ROWS:
        h.point(-v, l0, r=1.6, color="accent" if g == "N-BK7" else "ink")
    for g, pos in NAMED_B.items():
        b.text(h(-GLASSES[g]["Vd"], L0[g]), g, pos=pos, gap=3.5)
    b.label(h(-40, 1000 * (MEAN / 40) ** 0.5), "V_\\mathrm{d}\\lambda_0^2 = 0.617\\ \\mu\\mathrm{m}^2",
            pos="below right", gap=4)
