"""T1, Chapter 13, fig:rgs-virial. The second virial coefficient of five gases against the temperature.

From second-virial.csv of data/T1/nist-webbook-real-gases, worked out from the densities of the NIST WebBook at a low
pressure [@lemmon2026]. A dot marks the Boyle temperature of a gas, found by a straight line between two rows.
Asserted: 24, 107, 326 and 509 K for helium, hydrogen, nitrogen and methane, and B at 300 K of the five gases.
"""

from _t1_13 import GASES, NAME, NIST, rows

from phb.figlib import figure, style
from phb.figlib import physics as ph

D = {g: [(r["T_K"], r["B_cm3_mol"]) for r in rows(NIST, "second-virial") if r["formula"] == g] for g, _, _ in GASES}


def boyle(d):
    for (t1, b1), (t2, b2) in zip(d, d[1:], strict=False):
        if b1 < 0 <= b2:
            return t1 - b1 * (t2 - t1) / (b2 - b1)
    return None


TB = {g: boyle(d) for g, d in D.items()}
assert [round(TB[g]) for g in ("He", "H2", "N2", "CH4")] == [24, 107, 326, 509] and TB["CO2"] is None
assert [round(dict(D[g])[300.0], 1) for g in ("He", "H2", "N2", "CH4", "CO2")] == [11.8, 14.6, -4.6, -42.2, -121.2]

ALT = ("The second virial coefficient of helium, hydrogen, nitrogen, methane and carbon dioxide in cubic centimetres "
       "for each mole, from minus 200 to 40, against the temperature from 0 to 700 kelvin. Each line rises steeply "
       "from a large negative value and then flattens. Helium crosses zero at 24 kelvin, hydrogen at 107, nitrogen "
       "at 326 and methane at 509, each marked by a dot. Carbon dioxide reaches minus 2 at 700 kelvin.")


@figure("t1-13-virial", size=(4.8, 2.7), alt=ALT)
def virial(c):
    f = ph.Frame(c, (0, 700), (-200, 50), box=(0, 0, 3.6, 2.1))
    f.axes("T", "B", r"\mathrm{K}", r"\mathrm{cm^3/mol}", xticks=[0, 100, 200, 300, 400, 500, 600, 700],
           yticks=[-200, -150, -100, -50, 0, 50], over=0.12)
    c.path([f(0, 0), f(700, 0)], color="ink", width=style.CTRL)
    for g, col, dash in GASES:
        d = [q for q in D[g] if q[1] >= -200]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, dash=dash,
                width=style.CURVE if g == "CO2" else style.VECTOR)
        if TB[g]:
            f.point(TB[g], 0, color=col, r=2.0)
    for g, x, y, pos in (("He", 150, 12.0, "above"), ("H2", 73, -30, "right"), ("N2", 118, -112, "right"),
                         ("CH4", 185, -122, "right"), ("CO2", 300, -121, "right")):
        c.label(f(x, y), NAME[g], pos=pos, gap=3, color=dict((k, v) for k, v, _ in GASES)[g], size="footnotesize")
