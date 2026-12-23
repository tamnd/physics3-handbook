"""T1, Chapter 13, fig:rgs-jt-coefficient. The Joule-Thomson coefficient of four gases at 1 bar.

jt-low-pressure.csv of data/T1/nist-webbook-real-gases [@lemmon2026], from K/MPa to K/bar. A dot marks the inversion
temperature. Asserted: 45, 200 and 607 K for helium, hydrogen and nitrogen, and the values at 300 K of the text.
"""

from _t1_13 import GASES, NAME, NIST, rows

from phb.figlib import figure, style
from phb.figlib import physics as ph

SHOW = [q for q in GASES if q[0] != "CH4"]
D = {g: [(r["T_K"], r["mu_K_MPa"] / 10) for r in rows(NIST, "jt-low-pressure") if r["formula"] == g]
     for g, _, _ in SHOW}


def zero(d):
    for (t1, m1), (t2, m2) in zip(d, d[1:], strict=False):
        if m1 > 0 >= m2:
            return t1 + m1 * (t2 - t1) / (m1 - m2)
    return None


TI = {g: zero(d) for g, d in D.items()}
assert abs(TI["He"] - 45) < 1.5 and abs(TI["H2"] - 200) < 1.5 and round(TI["N2"]) == 607 and TI["CO2"] is None
assert [round(dict(D[g])[300.0], 3) for g in ("N2", "CO2", "He", "H2")] == [0.212, 1.076, -0.063, -0.03]

ALT = ("The Joule-Thomson coefficient in kelvins for each bar, from minus 0.2 to 1.6, against the temperature from 0 "
       "to 700 kelvin. All lines fall as the temperature grows. Carbon dioxide falls from 1.6 near 260 kelvin to "
       "0.14 at 700. Nitrogen falls from 1.6 at 100 kelvin to 0.21 at 300 and crosses zero at 607. Hydrogen crosses "
       "zero at 200 kelvin and helium at 45, and both stay a little below zero after that.")


@figure("t1-13-jt-coefficient", size=(4.8, 2.7), alt=ALT)
def coefficient(c):
    f = ph.Frame(c, (0, 700), (-0.2, 1.6), box=(0, 0, 3.6, 2.1))
    f.axes("T", r"\mu_\mathrm{JT}", r"\mathrm{K}", r"\mathrm{K/bar}", xticks=[0, 100, 200, 300, 400, 500, 600, 700],
           yticks=[0, 0.4, 0.8, 1.2, 1.6], over=0.12)
    c.path([f(0, 0), f(700, 0)], color="ink", width=style.CTRL)
    for g, col, dash in SHOW:
        d = [q for q in D[g] if q[1] <= 1.6]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, dash=dash,
                width=style.CURVE if g == "CO2" else style.VECTOR)
        if TI[g]:
            f.point(TI[g], 0, color=col, r=2.0)
    for g, x, y, pos in (("He", 400, -0.063, "below"), ("H2", 84, 0.19, "right"), ("N2", 150, 0.80, "right"),
                         ("CO2", 330, 0.86, "right")):
        c.label(f(x, y), NAME[g], pos=pos, gap=3, color=dict((k, v) for k, v, _ in GASES)[g], size="footnotesize")
    c.text(f(690, 0.75), "cools", pos="left", gap=0, size="footnotesize")
    c.text(f(690, -0.13), "warms", pos="left", gap=0, size="footnotesize")
