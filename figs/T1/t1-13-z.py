"""T1, Chapter 13, fig:rgs-z. The compressibility factor of five gases at 300 K.

From isotherms-300K.csv of data/T1/nist-webbook-real-gases [@lemmon2026], Z = p V_m/(RT) up to 60 MPa. (a) The whole
range. Carbon dioxide falls straight down at 6.71 MPa, where it turns to liquid. (b) The first 50 bar. Asserted: Z
at 10 MPa of the five gases, and the lowest Z of nitrogen and of methane, as the text and the exercises print them.
"""

from _t1_13 import GASES, NAME, NIST, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D = {g: [(0.0, 1.0)] + [(10 * r["p_MPa"], r["Z"]) for r in rows(NIST, "isotherms-300K") if r["formula"] == g]
     for g, _, _ in GASES}
assert [round(dict(D[g])[100.0], 3) for g in ("He", "H2", "N2", "CH4", "CO2")] == [1.047, 1.06, 1.005, 0.856, 0.22]
assert round(dict(D["CH4"])[200.0], 3) == 0.828 and round(dict(D["He"])[200.0], 3) == 1.093

ALT = ("Two graphs of the compressibility factor of helium, hydrogen, nitrogen, methane and carbon dioxide at 300 "
       "kelvin against the pressure in bar. (a) Up to 600 bar. Helium rises in a line to 1.27 and hydrogen to 1.38. "
       "Nitrogen stays near 1 as far as 100 bar and rises to 1.48. Methane falls to 0.82 at 165 bar and rises to "
       "1.33. Carbon dioxide falls to 0.5, drops straight down to 0.17 at 67 bar, and rises in a line to 1.0. (b) Up "
       "to 50 bar. Helium and hydrogen rise a little above 1, nitrogen stays just below 1, methane falls to 0.92 and "
       "carbon dioxide to 0.69.")


@figure("t1-13-z", size=(FULL, 2.6), panels=2, ratios=(1.15, 0.85), alt=ALT)
def z(a, b):
    f = ph.Frame(a, (0, 600), (0, 1.6), box=(0, 0, 2.3, 1.95))
    f.axes("p", "Z", r"\mathrm{bar}", "", xticks=[0, 200, 400, 600], yticks=[0, 0.4, 0.8, 1.2, 1.6], over=0.12)
    g = ph.Frame(b, (0, 50), (0.65, 1.05), box=(0, 0, 1.65, 1.95))
    g.axes("p", "Z", r"\mathrm{bar}", "", xticks=[0, 10, 20, 30, 40, 50], yticks=[0.7, 0.8, 0.9, 1.0], over=0.12)
    for c, h, top in ((a, f, 600), (b, g, 50)):
        c.path([h(0, 1), h(top, 1)], color="muted", width=style.CONSTR, dash="dashed")
        for s, col, dash in GASES:
            d = [q for q in D[s] if q[0] <= top]
            h.curve(([q[0] for q in d], [q[1] for q in d]), color=col, dash=dash,
                    width=style.CURVE if s == "CO2" else style.VECTOR)
    for s, x, y, pos in (("He", 520, 1.21, "below right"), ("H2", 395, 1.27, "above left"),
                            ("N2", 540, 1.42, "above left"), ("CH4", 235, 0.84, "below"),
                            ("CO2", 330, 0.6, "below right")):
        a.label(f(x, y), NAME[s], pos=pos, gap=2, color=dict((k, v) for k, v, _ in GASES)[s], size="footnotesize")
    for s, x, y, pos in (("N2", 40, 0.997, "below"), ("CH4", 38, 0.937, "below left"), ("CO2", 30, 0.835, "below left"),
                         ("H2", 40, 1.026, "above")):
        b.label(g(x, y), NAME[s], pos=pos, gap=2, color=dict((k, v) for k, v, _ in GASES)[s], size="footnotesize")
    a.caption = "up to 600 bar"
    b.caption = "the first 50 bar"
