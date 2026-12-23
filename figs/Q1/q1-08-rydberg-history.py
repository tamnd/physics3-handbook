"""Q1, Chapter 8, fig:bhr-rydberg-history. The CODATA values from 1998 to 2022 (data/Q1/codata-rydberg) with their
standard uncertainties: (a) R_inf minus its value of 2022, relative to R_inf, in units of 10^-12; (b) the rms charge
radius of the proton (from 2002 on), with the value from muonic hydrogen, 0.84184(67) fm (Pohl et al. 2010), as an
open square. The program checks the values that the alt text names.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels against the year of the CODATA adjustment from 1996 to 2024. Panel (a): the Rydberg constant minus "
       "its 2022 value, in parts in ten to the twelve, from minus 10 to 50. Dots with error bars for 1998, 2002, 2006,"
       " 2010 and 2014 lie between 31 and 36. The dots for 2018 and 2022 lie near zero with smaller bars. Panel (b): "
       "the proton radius in femtometres from 0.82 to 0.90. Dots with error bars for 2002 to 2014 lie near 0.875 to "
       "0.878. The dots for 2018 and 2022 lie near 0.841. An open square at 2010 near 0.842 is labelled muonic "
       "hydrogen.")

ROWS = rows("codata-rydberg", "codata-rydberg")
R22 = float(ROWS[-1]["R_inf_per_m"])
DEV = [(int(r["year"]), (float(r["R_inf_per_m"]) - R22) / R22 * 1e12, float(r["u_R_inf_per_m"]) / R22 * 1e12)
       for r in ROWS]
RP = [(int(r["year"]), float(r["r_p_fm"]), float(r["u_r_p_fm"])) for r in ROWS if r["r_p_fm"]]
MUON = (2010, 0.84184, 0.00067)
assert [y for y, _, _ in DEV] == [1998, 2002, 2006, 2010, 2014, 2018, 2022]
assert all(31 < d < 36 for y, d, _ in DEV if y <= 2014) and all(abs(d) < 0.5 for y, d, _ in DEV if y >= 2018)
assert all(u < 2 for y, _, u in DEV if y >= 2018) and all(u > 4.5 for y, _, u in DEV if y <= 2014)
assert [y for y, _, _ in RP] == [2002, 2006, 2010, 2014, 2018, 2022]
assert all(0.874 < v < 0.878 for y, v, _ in RP if y <= 2014) and all(abs(v - 0.841) < 0.001 for y, v, _ in RP
                                                                       if y >= 2018)


def year_axis(c, g, y0):
    c.text(g(2024, y0) + (0.3, 0), "year", pos="right", size="footnotesize", gap=3)


@figure("q1-08-rydberg-history", size=(FULL, 2.5), alt=ALT)
def history(c):
    years = [2000, 2010, 2020]
    g = ph.Frame(c, (1996, 2024), (-10, 50), box=(0, 0, 4.4, 3.2))
    g.axes("", r"\Delta R_\infty/R_\infty\ (10^{-12})", xticks=years, yticks=[-10, 0, 10, 20, 30, 40, 50])
    year_axis(c, g, -10)
    c.segment(g(1996, 0), g(2024, 0), color="muted", width=style.CTRL, dash="dashed")
    g.errorbars([y for y, _, _ in DEV], [d for _, d, _ in DEV], yerr=[u for _, _, u in DEV], color="ink")
    c.text(g(2024, 50) + (0, 0.1), "(a)", pos="below left")
    h = ph.Frame(c, (1996, 2024), (0.82, 0.90), box=(6.8, 0, 11.2, 3.2))
    h.axes("", r"r_\mathrm{p}\ (\mathrm{fm})", xticks=years, yticks=[0.82, 0.84, 0.86, 0.88, 0.90],
           yticklabels=["0.82", "0.84", "0.86", "0.88", "0.90"])
    year_axis(c, h, 0.82)
    h.errorbars([y for y, _, _ in RP], [v for _, v, _ in RP], yerr=[u for _, _, u in RP], color="ink")
    p = h(MUON[0], MUON[1])
    c.polygon([p + (-0.08, -0.08), p + (0.08, -0.08), p + (0.08, 0.08), p + (-0.08, 0.08)], fill="white",
              color="accent", width=style.VECTOR)
    c.text(p + (0, -0.12), "muonic hydrogen", pos="below", size="footnotesize", color="accent")
    c.text(h(2024, 0.90) + (0, 0.1), "(b)", pos="below left")
