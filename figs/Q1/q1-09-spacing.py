"""Q1, Chapter 9, fig:frh-spacing. The data of lab:frh-spacing. (a) The spacing Delta V_k of the dips k - 1 and k of
a mercury tube against k at four temperatures, from Fig. 7 of Rapior, Sengstock and Baev (2006) (data/Q1/rapior2006),
with the least-squares line of each temperature drawn back to k = 0.5 (eq:frh-spacing). (b) The mean free path from
the slope of each line, l = L S/(2 E_x) with L = 7 mm and E_x = 4.67 eV (dots), against the temperature, with the
curve k_B T/(p sigma) for the sigma of the fit through the four dots, 2.49e-19 m^2 (solid), and for the 2.1e-19 m^2
of the paper (dashed). p is the vapour pressure of their Eq. 7.
The program checks the numbers of the lab: the slopes, Delta V(0.5), the four mean free paths and sigma.
"""

import math

from _q1_01 import K_B, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: the spacing of neighbouring dips from 4.5 to 5.1 V against the order k from 0 to 12, for "
       "four temperatures, 145, 160, 175 and 190 degrees Celsius, each with its own marks and a straight line drawn "
       "back to k equal to 0.5. The lines rise, steeply at 145 degrees and gently at 190 degrees, and all start near "
       "4.6 to 4.7 V at k equal to 0.5. Panel b: the mean free path from 0 to 0.08 mm against the temperature from "
       "140 to 200 degrees Celsius. Four dots fall from 0.067 mm to 0.015 mm. A solid curve passes close to them, "
       "and a dashed curve lies a little higher. A key at the lower right of panel a names the temperatures.")

L_MM, EX = 7.0, 4.67
SIG_PAPER = 2.1e-19
TEMPS = (145, 160, 175, 190)
COL = dict(zip(TEMPS, ("series1", "series2", "series3", "ink")))
DATA = {t: [(int(r["n"]), float(r["spacing_V"])) for r in rows("rapior2006", "fig7-spacings")
            if int(r["temperature_C"]) == t] for t in TEMPS}


def line(pts):
    n = len(pts)
    mx = sum(x for x, _ in pts) / n
    my = sum(y for _, y in pts) / n
    s = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return my - s * mx, s


def p_hg(tc: float) -> float:
    return 8.7 * 10 ** (9 - 3110 / (tc + 273.15))


FIT = {t: line(DATA[t]) for t in TEMPS}
V05 = {t: a + 0.5 * s for t, (a, s) in FIT.items()}
ELL = {t: L_MM * s / (2 * EX) for t, (a, s) in FIT.items()}
X = {t: p_hg(t) / (K_B * (t + 273.15)) for t in TEMPS}      # number density, 1/m^3
SIG = sum(X[t] * (1e3 / ELL[t]) for t in TEMPS) / sum(X[t] ** 2 for t in TEMPS)
assert [f"{FIT[t][1]:.4f}" for t in TEMPS] == ["0.0890", "0.0479", "0.0380", "0.0200"]
assert [f"{V05[t]:.3f}" for t in TEMPS] == ["4.651", "4.685", "4.585", "4.608"]
assert [f"{ELL[t]:.4f}" for t in TEMPS] == ["0.0667", "0.0359", "0.0285", "0.0150"]
assert f"{SIG:.3g}" == "2.49e-19"
MARK = {145: "circle", 160: "square", 175: "triangle", 190: "diamond"}


def mark(c, p, kind, col):
    if kind == "circle":
        c.point(p, color=col, hollow=True, r=2.3)
    elif kind == "square":
        c.polygon([p + (-0.06, -0.06), p + (0.06, -0.06), p + (0.06, 0.06), p + (-0.06, 0.06)], fill="white",
                  color=col, width=style.VECTOR)
    elif kind == "triangle":
        c.polygon([p + (-0.07, -0.05), p + (0.07, -0.05), p + (0, 0.07)], fill="white", color=col, width=style.VECTOR)
    else:
        c.polygon([p + (0, -0.08), p + (0.07, 0), p + (0, 0.08), p + (-0.07, 0)], fill="white", color=col,
                  width=style.VECTOR)


@figure("q1-09-spacing", size=(FULL, 2.8), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def spacing(a, b):
    g = ph.Frame(a, (0, 12), (4.5, 5.1), box=(0, 0, 4.4, 3.4))
    g.axes("k", "\\Delta V_k", "", "V", xticks=range(0, 13, 2), yticks=[4.5, 4.7, 4.9, 5.1], grid=False)
    for i, t in enumerate(TEMPS):
        a0, s = FIT[t]
        k1 = max(k for k, _ in DATA[t]) + 0.3
        g.curve(lambda k: a0 + s * k, 0.5, k1, color=COL[t], width=style.CTRL)
        for k, v in DATA[t]:
            mark(a, g(k, v), MARK[t], COL[t])
        p = g(6.8, 4.64 - 0.036 * i)
        mark(a, p + (0.1, 0), MARK[t], COL[t])
        a.text(p + (0.22, 0), f"{t} °C", pos="right", size="footnotesize", color=COL[t])
    a.caption = "spacings of the dips"
    h = ph.Frame(b, (140, 200), (0, 0.08), box=(0, 0, 3.6, 3.4))
    h.axes("", "", xticks=range(140, 201, 20), yticks=[0, 0.02, 0.04, 0.06, 0.08], grid=False)
    b.text(h(140, 0.08) + (0.15, 0.25), "mean free path (mm)", pos="right", size="footnotesize")
    b.text(h(170, 0) + (0, -0.45), "temperature (°C)", pos="below", size="footnotesize")
    for sig, dash in ((SIG, "solid"), (SIG_PAPER, "dashed")):
        def ell(t, sig=sig):
            return K_B * (t + 273.15) / (p_hg(t) * sig) * 1e3
        t0 = next(140 + 0.1 * i for i in range(600) if ell(140 + 0.1 * i) <= 0.08)
        h.curve(ell, t0, 200, color="muted", width=style.CTRL, dash=dash)
    for t in TEMPS:
        b.point(h(t, ELL[t]), color=COL[t], r=2.2)
    b.caption = "mean free path"
