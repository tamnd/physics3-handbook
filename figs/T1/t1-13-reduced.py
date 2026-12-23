"""T1, Chapter 13, fig:rgs-reduced. The coexistence curves of eight fluids, and the same points in reduced units.

coexistence.csv of data/T1/nist-webbook-real-gases [@lemmon2026] for neon, argon, krypton, xenon, nitrogen, oxygen,
carbon monoxide and methane, the eight fluids that Guggenheim used in 1945. Every third row is drawn. (b) The densities
over the critical density and the temperatures over the critical temperature, with the coexistence curve of the
van der Waals equation (dashed). Asserted: at T_r = 0.80 the reduced densities of the liquids agree within 4 %.
"""

from _t1_13 import CRIT, NIST, equal_areas, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SHOW = [("Ne", "series1", False), ("Ar", "series5", False), ("Kr", "series2", False), ("Xe", "series4", False),
        ("N2", "series3", True), ("O2", "series1", True), ("CO", "series5", True), ("CH4", "ink", True)]
ROWS = rows(NIST, "coexistence")
D = {g: [(r["T_K"], r["rho_l"], r["rho_v"]) for r in ROWS if r["formula"] == g] for g, _, _ in SHOW}


def red(g):
    t, n = CRIT[g]["Tc_K"], CRIT[g]["rhoc_mol_L"]
    return [(q[0] / t, q[1] / n, q[2] / n) for q in D[g]]


AT = [min(red(g), key=lambda q: abs(q[0] - 0.80))[1] for g, _, _ in SHOW]
assert (max(AT) - min(AT)) / min(AT) < 0.04, AT

ALT = ("(a) The temperature in kelvin against the density in moles for each litre for eight fluids. Each forms an "
       "arch, with gas on the left and liquid on the right. The arches of neon, nitrogen, carbon monoxide, argon, "
       "oxygen, methane, krypton and xenon have their tops between 44 and 290 kelvin. (b) The same points with the "
       "temperature and the density divided by the critical values. All fall on one arch with its top at 1 and 1. A "
       "dashed arch of the van der Waals equation is narrower.")


@figure("t1-13-reduced", size=(FULL, 2.8), panels=2, alt=ALT)
def reduced_units(a, b):
    f = ph.Frame(a, (0, 60), (0, 300), box=(0, 0, 2.0, 2.05))
    f.axes(r"1/V_\mathrm{m}", "T", r"\mathrm{mol/L}", r"\mathrm{K}", xticks=[0, 20, 40, 60], yticks=[0, 100, 200, 300],
           over=0.12)
    g = ph.Frame(b, (0, 3), (0.5, 1.05), box=(0, 0, 2.0, 2.05))
    g.axes(r"1/V_\mathrm{r}", r"T_\mathrm{r}", "", "", xticks=[0, 1, 2, 3], yticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
           over=0.12)
    v = [(0.55 + 0.01 * k, equal_areas(0.55 + 0.01 * k)) for k in range(45)] + [(0.996, equal_areas(0.996))]
    v = [(t, 1 / q[1], 1 / q[2]) for t, q in v]
    arch = [(q[2], q[0]) for q in v] + [(1.0, 1.0)] + [(q[1], q[0]) for q in reversed(v)]
    arch = [q for q in arch if q[0] <= 3]
    g.curve(([q[0] for q in arch], [q[1] for q in arch]), color="muted", width=style.VECTOR, dash="dashed")
    for s, col, hollow in SHOW:
        for h, d in ((f, D[s]), (g, red(s))):
            for t, x, y in d[::3]:
                if h is g and t < 0.5:
                    continue
                h.point(x, t, color=col, r=1.5, hollow=hollow)
                h.point(y, t, color=col, r=1.5, hollow=hollow)
    for s, x, y, pos in (("Xe", 13, 284, "right"), ("Kr", 15, 206, "right"), ("CH4", 24, 160, "right"),
                         ("Ar", 32, 118, "right"), ("Ne", 48, 40, "right")):
        a.label(f(x, y), r"\mathrm{CH_4}" if s == "CH4" else r"\mathrm{%s}" % s, pos=pos, gap=3, size="footnotesize",
                color=dict((k, v) for k, v, _ in SHOW)[s])
    a.caption = "eight fluids"
    b.caption = "reduced units"
