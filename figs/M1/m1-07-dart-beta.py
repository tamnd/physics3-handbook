"""M1, Chapter 7, fig:dart-beta. The momentum budget of the DART impact (lab:dart, ex:dart-beta). (a) The momentum
along the orbit that Dimorphos gained, in units of m U_T: 1 from DART and beta - 1 = 2.51 from the ejecta, for a
density of 2400 kg/m^3 (beta_simple_from_cheng_delta_v = 3.51 in data/M1/dart-dimorphos/extract/derived.json).
(b) beta against the density: the simple model beta = 3.51 rho/2400 (beta is proportional to the mass of Dimorphos),
and the mean values of Cheng et al. 2023 (data/M1/dart-dimorphos/extract/dart.csv): 2.2 at 1500, 3.61 +0.19 -0.25 at
2400, 4.9 at 3300 kg/m^3."""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M, UT, MASS = 579.4, 5961.0, 4.489e9                         # kg, m/s, kg (at 2400 kg/m^3)
DV = 2.70e-3                                                 # m/s, Cheng et al. 2023
DV0 = M * UT / MASS
BETA = round(DV / DV0, 2)
assert round(DV0 * 1e3, 3) == 0.769 and BETA == 3.51 and round(BETA - 1, 2) == 2.51


def beta(rho):
    """The simple model: beta grows with the mass of Dimorphos, so with its density."""
    return BETA * rho / 2400


assert round(beta(1500), 2) == 2.19 and round(beta(3300), 2) == 4.83 and beta(2400) == 3.51
CHENG = [(1500, 2.2, 0, 0), (2400, 3.61, 0.25, 0.19), (3300, 4.9, 0, 0)]  # rho, beta, minus, plus

ALT = ("Two panels. (a) A bar of the momentum that Dimorphos gained along its orbit, in units of the momentum of "
       "DART. The lower part, 1, comes from DART. The upper part, 2.51, comes from the recoil of the ejecta. The total "
       "is beta equal to 3.51, for a density of 2400 kilograms per cubic metre. (b) A graph of beta against the "
       "density, from 1500 to 3300 kilograms per cubic metre. The straight line of the simple model rises from 2.19 "
       "to 4.83 and passes 3.51 at 2400. Three points of the full analysis, 2.2, 3.61 and 4.9, lie close to the "
       "line. The middle point has an error bar.")


@figure("m1-07-dart-beta", size=(FULL, 2.4), panels=2, ratios=(0.42, 0.58), alt=ALT)
def dart_beta(a, b):
    # (a) the budget as one stacked bar
    f = ph.Frame(a, (0, 1), (0, 4), box=(0, 0, 1.2, 3.2))
    f.axes("", r"p/(m U_T)", xticks=[], yticks=[0, 1, 2, 3, 4], grid=False, over=0.25)
    x0, x1 = 0.25, 0.75
    a.polygon([f(x0, 0), f(x1, 0), f(x1, 1), f(x0, 1)], fill=tint("muted", 0.65), color="ink", width=style.CTRL)
    a.polygon([f(x0, 1), f(x1, 1), f(x1, BETA), f(x0, BETA)], fill=tint("accent", 0.65), color="accent",
              width=style.CTRL)
    a.segment(f(0, BETA), f(1.05, BETA), color="muted", width=style.CONSTR, dash="dashed")
    a.label(f(1.05, BETA), rf"\beta = {BETA:.2f}", pos="right", gap=2)
    a.text(f(x1, 0.5), "DART", pos="right", gap=4)
    a.label(f(x1, 1 + (BETA - 1) / 2), rf"\beta - 1 = {BETA - 1:.2f}", pos="right", gap=4)
    a.text(f(x1, 1 + (BETA - 1) / 2 - 0.55), "ejecta", pos="right", gap=4)
    # (b) beta against the density
    g = ph.Frame(b, (1200, 3600), (0, 5.5), box=(0, 0, 4.4, 3.2))
    g.axes(r"\rho\ (\mathrm{kg/m^3})", r"\beta", xticks=[1500, 2400, 3300], yticks=[0, 1, 2, 3, 4, 5],
           grid=False, over=0.25)
    g.curve(beta, 1500, 3300)
    b.label(g(2900, beta(2900)), r"\beta = 3.51\,\rho/(2400\ \mathrm{kg/m^3})", pos="above left", gap=5,
            color="accent")
    for rho, bt, lo, hi in CHENG:
        if lo or hi:
            p, q = g(rho, bt - lo), g(rho, bt + hi)
            b.segment(p, q, color="ink", width=style.CTRL)
            for t in (p, q):
                b.tick(t, (1, 0), length=3.0, color="ink", width=style.CTRL)
        b.point(g(rho, bt), r=2.0, hollow=True)
    b.curve([g(2050, 1.3), g(2250, 1.3)])
    b.text(g(2300, 1.3), "simple model", pos="right", gap=2)
    b.point(g(2150, 0.6), r=2.0, hollow=True)
    b.text(g(2300, 0.6), "Cheng et al. 2023", pos="right", gap=2)
