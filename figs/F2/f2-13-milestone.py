"""F2, Chapter 13, fig:rpt-milestone. The milestone checked by simulation and set against normal gravity.

(a) The histogram of the 10^6 simulated trials of the final g of mc_final(), as a density in cells of 0.002 m/s^2 from
9.76 to 9.88 m/s^2, with the normal density of the law (LG, LG_U), and three bars under it: the probabilistically
symmetric 95 percent interval of the trials, g +- 2 u_c, and g +- t_95(254) u_c. (b) The normal gravity gamma_0 of
eq:rpt-somigliana against latitude, with the band g +- U (k = 2) of the result and its central line, and a hollow dot
at PHI_SIM, the place of the simulated readings. The band meets the curve at PHI_LO.
"""

from _f2_11 import ibar, law_curve, steps
from _f2_13b import FB_K95, FB_UX, LG, LG_U, MC_BINS, MC_HI, MC_LO, PHI_LO, PHI_SIM, gamma0, mc_checks

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = mc_checks()
DENS = S["dens"]
TOP = 32.0
W = (MC_HI - MC_LO) / MC_BINS
assert abs(W - 0.002) < 1e-12 and max(DENS) < 0.9 * TOP and S["out"] < 100
assert f"{FB_K95:.3f}" == "1.969" and f"{PHI_SIM:.1f}" == "49.2" and f"{PHI_LO:.1f}" == "30.4"
assert LG + FB_UX > gamma0(90)

ALT = ("Two panels. (a) A histogram of g in m/s^2, from 9.76 to 9.88, drawn as a density from 0 to 30: a bell centred "
       "near 9.822 with a peak of about 27, and a bell curve over it that follows it closely. Under the plot, three "
       "horizontal bars of nearly the same length, from about 9.793 to 9.851: simulation, plus or minus 2 u_c, and plus "
       "or minus t_95 u_c, the last a little shorter. (b) Normal gravity in m/s^2, marked 9.78, 9.80, 9.82 and 9.84, "
       "against latitude in degrees, from 0 to 90: a curve that rises from 9.780 at 0 to 9.832 at 90, and a shaded "
       "horizontal band from 9.794 to 9.851 with a line at 9.822 labelled g plus or minus U. The curve enters the band "
       "near 30 degrees and stays inside it up to 90. A hollow dot on the curve at 49.2 degrees marks the simulation.")


@figure("f2-13-milestone", size=(FULL, 2.6), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def milestone(a, b):
    f = ph.Frame(a, (MC_LO, MC_HI), (0, TOP), box=(0, 0, 2.2, 1.6))
    f.axes("g", "p(g)", "m/s^2", "s^2/m", xticks=(9.76, 9.80, 9.84, 9.88), yticks=(0, 10, 20, 30), grid=False,
           over=0.1)
    steps(a, f, DENS, MC_LO, W)
    law_curve(f, LG, LG_U, MC_LO, MC_HI)
    ibar(a, f, *S["sym"], 0, r"\text{simulation}")
    ibar(a, f, LG - FB_UX, LG + FB_UX, 1, r"\pm 2u_\mathrm{c}")
    ibar(a, f, LG - FB_K95 * LG_U, LG + FB_K95 * LG_U, 2, r"\pm t_{95}\,u_\mathrm{c}")

    g = ph.Frame(b, (0, 90), (9.776, 9.856), box=(0, 0, 1.7, 1.6))
    g.axes(r"\varphi", r"\gamma_0", r"{}^\circ", "m/s^2", xticks=(0, 30, 60, 90), yticks=(9.78, 9.80, 9.82, 9.84),
           grid=False, over=0.1)
    lo, hi = LG - FB_UX, LG + FB_UX
    b.polygon([g(0, lo), g(90, lo), g(90, hi), g(0, hi)], color="accent", width=style.CONSTR,
              fill=tint("accent", 0.8))
    b.segment(g(0, LG), g(90, LG), color="accent", width=style.VECTOR)
    b.label(g(3, hi), r"g \pm U", pos="below right", gap=2)
    g.curve(gamma0, 0, 90, color="ink", width=style.CURVE)
    g.point(PHI_SIM, gamma0(PHI_SIM), color="ink", r=2.2, hollow=True)
    b.label(g(PHI_SIM, gamma0(PHI_SIM)), r"\text{simulation}", pos="below right", gap=3)
