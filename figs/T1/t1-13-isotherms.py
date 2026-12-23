"""T1, Chapter 13, fig:rgs-isotherms. Isotherms of carbon dioxide, measured and from the van der Waals equation.

(a) co2-andrews.csv and coexistence.csv of data/T1/nist-webbook-real-gases [@lemmon2026] at 13.1, 21.5, 31.1 and
48.1 °C. The dashed curve joins the molar volumes of liquid and gas in equilibrium. (b) p = RT/(V - b) - a/V^2 with
a = 0.366 Pa m6/mol2 and b = 42.8 cm3/mol at the same temperatures, and the dashed curve of the Maxwell construction.
"""

from _t1_13 import A_CO2, B_CO2, CRIT, NIST, PC, TC, VC, equal_areas, pvdw, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = [(13.1, "series1"), (21.5, "series3"), (31.1, "series5"), (48.1, "series4")]
M = rows(NIST, "co2-andrews")
S = [(r["p_MPa"], 1000 / r["rho_l"], 1000 / r["rho_v"]) for r in rows(NIST, "coexistence") if r["formula"] == "CO2"]
VCM = 1000 / CRIT["CO2"]["rhoc_mol_L"]

ALT = ("Two graphs of the pressure of carbon dioxide in bar, from 30 to 120, against the volume of one mole from 0 to "
       "400 cubic centimetres, at 13.1, 21.5, 31.1 and 48.1 degrees Celsius. (a) Measured. The two lowest isotherms "
       "have level parts, at 49 and 59 bar, inside a dashed curve like a hill with its top at 74 bar. The isotherm of "
       "31.1 degrees passes the top almost level, and that of 48.1 degrees falls smoothly. (b) The van der Waals "
       "equation. The two lowest isotherms have a loop, a minimum and a maximum, inside a wider dashed hill.")


@figure("t1-13-isotherms", size=(FULL, 3.2), panels=2, alt=ALT)
def isotherms(a, b):
    f = ph.Frame(a, (0, 400), (30, 120), box=(0, 0, 2.0, 2.5))
    g = ph.Frame(b, (0, 400), (30, 120), box=(0, 0, 2.0, 2.5))
    for h in (f, g):
        h.axes(r"V_\mathrm{m}", "p", r"\mathrm{cm^3/mol}", r"\mathrm{bar}", xticks=[0, 100, 200, 300, 400],
               yticks=[40, 60, 80, 100, 120], over=0.1)
    s = [q for q in S if 10 * q[0] >= 30 and q[2] <= 400]
    hill = [(q[1], 10 * q[0]) for q in s] + [(VCM, 10 * PC)] + [(q[2], 10 * q[0]) for q in reversed(s)]
    f.curve(([q[0] for q in hill], [q[1] for q in hill]), color="muted", width=style.CTRL, dash="dashed")
    v = [equal_areas(t / TC) for t in [252 + k for k in range(52)] + [303.6, 304.0]]
    v = [q for q in v if q[2] * VC <= 400 and 10 * q[0] * PC >= 30]
    hill = [(q[1] * VC, 10 * q[0] * PC) for q in v] + [(VC, 10 * PC)]
    hill += [(q[2] * VC, 10 * q[0] * PC) for q in reversed(v)]
    g.curve(([q[0] for q in hill], [q[1] for q in hill]), color="muted", width=style.CTRL, dash="dashed")
    for t, col in TS:
        w = style.CURVE if t == 31.1 else style.VECTOR
        d = sorted((1000 / r["rho_mol_L"], 10 * r["p_MPa"]) for r in M if r["t_C"] == t)
        d = [q for q in d if q[0] <= 400 and 30 <= q[1] <= 120]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, width=w)
        xs = [55 + 0.5 * k for k in range(691)]
        d = [(x, pvdw(t + 273.15, x * 1e-6, A_CO2, B_CO2) / 1e5) for x in xs]
        d = [q for q in d if q[1] <= 120]
        g.curve(([q[0] for q in d], [q[1] for q in d]), color=col, width=w)
    for c, h, at in ((a, f, ((150, 44), (110, 54), (90, 79), (190, 90))), (b, g, ((160, 51), None, None, (190, 90)))):
        for (t, col), xy in zip(TS, at, strict=True):
            if xy:
                c.label(h(*xy), f"{t}" + (r"\ ^\circ\mathrm{C}" if t == 48.1 else ""), pos="right", gap=0, color=col,
                        size="footnotesize")
    a.caption = "measured"
    b.caption = "van der Waals"
