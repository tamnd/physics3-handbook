"""T1, Chapter 9, fig:frg-ph. The cycle of tbl:frg-states on a chart of pressure against specific enthalpy.

The saturation curve and the states come from the NIST table of isobutane [@lemmon2026] through isobutane() and
cycle() of _t1_09, between -25 °C and 40 °C. The pressure is on a log scale, from 0.01 MPa to 4 MPa. The box from 4
to 1 lies at 0.0584 MPa and the condenser from 2 to 3 at 0.531 MPa. The saturation curve stops at the last row of
the table, 403.15 K, and is left open there: the critical point, near 407.8 K and 3.63 MPa, is not in the table. The
compression from 1 to 2 is the isentrope s = s1, drawn through the rows of the table from T_c to T_h: at each row x
= (s1 - s_l)/(s_v - s_l) and h = h_l + x (h_v - h_l) at the saturation pressure. From 1 up to about 290 K the
isentrope runs just outside the curve, with x up to 1.006, so the vapour there is a little superheated. The same
formula then reads h = h_v + T (s1 - s_v), which is dh = T ds along the isobar to first order; the error is
(T/c_p)(s1 - s_v)^2/2, below 0.01 kJ/kg. The throttle from 3 to 4 keeps h, so it is a vertical line. The double
arrows mark q_c = h1 - h4 and w = h2 - h1. Asserted: the pressures, the enthalpies of tbl:frg-states, q_c 224.71 and
w 81.71 kJ/kg, and the isentrope ending at state 2.
"""

import math

from _t1_09 import cycle, isobutane

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAB = isobutane()
ST = cycle(TAB, 248.15, 313.15)
assert [round(x["p"], 4) for x in ST] == [0.0584, 0.5312, 0.5312, 0.0584]
assert [round(x["h"], 2) for x in ST] == [520.99, 602.70, 296.28, 296.28]
QC, W = ST[0]["h"] - ST[3]["h"], ST[1]["h"] - ST[0]["h"]
assert (round(QC, 2), round(W, 2)) == (224.71, 81.71)
TS = [t for t in sorted(TAB) if TAB[t]["p_MPa"] >= 0.01]
S1 = ST[0]["s"]


def on_isentrope(t):
    """The state with s = s1 at the saturation pressure of the table row t."""
    r = TAB[t]
    x = (S1 - r["s_l"]) / (r["s_v"] - r["s_l"])
    return x, r["h_l"] + x * (r["h_v"] - r["h_l"]), r["p_MPa"]


ISE = [on_isentrope(t) for t in sorted(TAB) if 248.15 - 1e-6 <= t <= 313.15 + 1e-6]
assert len(ISE) == 14 and max(x for x, _, _ in ISE) < 1.007
assert abs(ISE[0][1] - ST[0]["h"]) < 1e-9 and abs(ISE[-1][1] - ST[1]["h"]) < 1e-9

ALT = ("A graph of the pressure, on a log scale from 0.01 to 4 megapascals, against the specific enthalpy, from 0 "
       "to 700 kilojoules per kilogram. A dome shaped curve rises from the lower left to about 3.4 "
       "megapascals, where it is left open, and comes down on the right. The cycle is a box: a level line at 0.058 "
       "megapascals from 4 at 296 kilojoules per kilogram to 1 at 521, a curve rising close to the right side of "
       "the dome to 2 at 0.53 megapascals and 603, a level line back "
       "to 3 at 296, and a vertical line down to 4. Double arrows mark the width from 4 to 1 as q c, the heat taken "
       "from the box, and the width from 1 to 2 as w, the work.")


def lg(p):
    return math.log10(p)


@figure("t1-09-ph", size=(WIDE, 2.6), alt=ALT)
def ph_chart(c):
    f = ph.Frame(c, (0, 700), (-2, lg(4)), box=(0, 0, 3.2, 2.0))
    f.axes("h", "p", r"\mathrm{kJ/kg}", r"\mathrm{MPa}", xticks=[0, 200, 400, 600], yticks=[-2, -1, 0],
           yticklabels=["0.01", "0.1", "1"], grid=True, over=0.12)
    for side in ("h_l", "h_v"):
        c.path([f(TAB[t][side], lg(TAB[t]["p_MPa"])) for t in TS], color="muted", width=style.VECTOR)
    pts = [f(x["h"], lg(x["p"])) for x in ST]
    ise = [f(h, lg(p)) for _, h, p in ISE]
    c.path(ise[:-1] + pts[1:], closed=True, color="series5", width=style.CURVE)
    for p, n, pos in zip(pts, "1234", ("below right", "above right", "above left", "below left")):
        c.point(p, color="series5", r=1.6)
        c.label(p, n, pos=pos, gap=3)
    yb, yt = lg(ST[0]["p"]) - 0.32, lg(ST[1]["p"]) + 0.3
    h1, h2, h4 = ST[0]["h"], ST[1]["h"], ST[3]["h"]
    c.path([f(h4, yb), f(h1, yb)], color="ink", width=style.VECTOR, arrow="<->")
    c.label(f(0.5 * (h1 + h4), yb), r"q_\mathrm{c}", pos="below", gap=2)
    c.path([f(h1, yt), f(h2, yt)], color="ink", width=style.VECTOR, arrow="<->")
    c.label(f(0.5 * (h1 + h2), yt), "w", pos="above", gap=2)
    for h, y0, y1 in ((h4, lg(ST[3]["p"]), yb), (h1, lg(ST[0]["p"]), yb), (h1, lg(ST[0]["p"]), yt),
                      (h2, lg(ST[1]["p"]), yt)):
        c.path([f(h, y0), f(h, y1)], color="muted", width=style.CTRL, dash="dashed")
