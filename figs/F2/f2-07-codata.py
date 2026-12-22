"""F2, Chapter 7, fig:cov-codata. Correlated constants from data/F2/codata-correlations (ex:cov-codata, _f2_07).

(a) The ellipse of one standard uncertainty of the relative errors of m_e and m_p, in parts in 1e10, for r = 0.99845:
a thin ellipse along the diagonal. Dashed lines of constant m_p/m_e, delta_p - delta_e = const, two parts in 1e10
apart, run parallel to it; the ellipse crosses only the one through its centre. (b) The relative standard uncertainty
of four ratios on a log scale: as published by CODATA (bars) and as it would be from the two masses taken as
independent (open circles): m_p/m_e, m_n/m_p, A_r(e) = m_e/m_u and A_r(p) = m_p/m_u. Every number comes from the
extract of the data set. The asserts check the numbers of the text.
"""

import csv
import math
from pathlib import Path

import numpy as np

from _f2_07 import R_ME_MP, UR_ME, UR_MP

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

_EXT = Path(__file__).resolve().parents[2] / "data" / "F2" / "codata-correlations" / "extract"
with open(_EXT / "constants.csv", encoding="utf-8") as fh:
    _C = {r["code"]: r for r in csv.DictReader(fh)}


def ur(code):
    return float(_C[code]["standard_uncertainty"]) / float(_C[code]["value"])


# (name, published constant, the two masses)
RATIOS = ((r"m_\mathrm{p}/m_\mathrm{e}", "mpsme", "mp", "me"), (r"m_\mathrm{n}/m_\mathrm{p}", "mnsmp", "mn", "mp"),
          (r"A_\mathrm{r}(\mathrm{e})", "are", "me", "u"), (r"A_\mathrm{r}(\mathrm{p})", "mpu", "mp", "u"))
PUB = [ur(p) for _, p, _, _ in RATIOS]
IND = [math.hypot(ur(a), ur(b)) for _, _, a, b in RATIOS]
assert abs(ur("me") - UR_ME) < 1e-22 and abs(ur("mp") - UR_MP) < 1e-22
assert [f"{v:.2e}" for v in PUB] == ["1.74e-11", "3.99e-10", "1.77e-11", "8.24e-12"]
assert [f"{v:.2e}" for v in IND] == ["4.37e-10", "5.95e-10", "4.39e-10", "4.41e-10"]
A, B = 1e10 * UR_ME, 1e10 * UR_MP
COV = np.array([[A * A, R_ME_MP * A * B], [R_ME_MP * A * B, B * B]])
HALF = math.sqrt(A * A + B * B - 2 * R_ME_MP * A * B)          # the reach of the ellipse across the lines
assert f"{HALF:.4f}" == "0.1757" and HALF < 0.5

ALT = ("Two panels. (a) Axes of the relative error of m_e and of m_p, each in parts in 10^10, from -4 to 4. A thin "
       "ellipse lies along the diagonal through the origin. Dashed lines at 45 degrees, two parts apart along "
       "each axis, run parallel to it; the ellipse is centred on the line through the origin and crosses no other. (b) Four rows, m_p/m_e, m_n/m_p, "
       "A_r(e) and A_r(p), against a log axis of u_r from 10^-12 to 10^-9. Each row has a bar, the published value, and "
       "an open circle, the value for independent constants. The bars end near 1.7 x 10^-11, 4.0 x 10^-10, "
       "1.8 x 10^-11 and 8.2 x 10^-12; the circles lie between 4.4 x 10^-10 and 6.0 x 10^-10. Only for m_n/m_p does "
       "the bar end near its circle.")


def ellipse(c):
    m = 4.0
    f = ph.Frame(c, (-m, m), (-m, m), box=(0, 0, 2.1, 2.1))
    f.axes(r"\delta_\mathrm{e}", r"\delta_\mathrm{p}", r"10^{-10}", r"10^{-10}", xticks=(-4, -2, 0, 2, 4),
           yticks=(-4, -2, 0, 2, 4), grid=False, over=0.12)
    for s in range(-6, 7, 2):                    # delta_p - delta_e = s, a constant m_p/m_e
        xa, xb = max(-m, -m - s), min(m, m - s)
        c.segment(f(xa, xa + s), f(xb, xb + s), color="muted", width=style.CONSTR, dash="dashed")
    w, vec = np.linalg.eigh(COV)
    ang = math.degrees(math.atan2(vec[1, 1], vec[0, 1]))
    assert abs(ang - 45) < 1 or abs(ang + 135) < 1
    ph.ellipse(c, f(0, 0), math.sqrt(w[1]) * f.kx, math.sqrt(w[0]) * f.kx, angle=ang, color="accent",
               width=style.CURVE, fill=tint("accent", 0.8))


def bars(c):
    f = ph.Frame(c, (-12, -9), (0, 4), box=(0, 0, 2.6, 2.1))
    f.axes(r"u_\mathrm{r}", "", "", "", xticks=(-12, -11, -10, -9),
           xticklabels=[rf"10^{{{k}}}" for k in (-12, -11, -10, -9)], yticks=(), grid=False, over=(0.12, 0.0))
    h = 0.24
    for i, ((name, _, _, _), p, q) in enumerate(zip(RATIOS, PUB, IND, strict=True)):
        y, x = 3.5 - i, math.log10(p)
        c.polygon([f(-12, y - h), f(x, y - h), f(x, y + h), f(-12, y + h)], color="ink", width=style.CTRL,
                  fill="muted")
        c.point(f(math.log10(q), y), color="accent", hollow=True, r=2.4)
        c.label(f(-12, y), name, pos="left", gap=4)


@figure("f2-07-codata", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def codata(a, b):
    ellipse(a)
    bars(b)
