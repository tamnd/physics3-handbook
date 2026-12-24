"""F1, Chapter 11, fig:phe-lab-data. The mass of one drop of water and of soapy water from the simulated readings of
lab:phe-drop-mass (_f1_11.M1_W, M1_S, with bars of one standard error), against the surface tension of the liquid.
The dashed line is Tate's law for the tip of radius 1.3 mm, and the solid line is 0.62 times Tate's law.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import GAMMA_SOAP, GAMMA_W, LAB_FW, LAB_N, LAB_R, LAB_SSE, LAB_WSE, M1_S, M1_W, tate_mass

XR, YR = (0.0, 0.08), (0.0, 70.0)

ALT = ("A graph of the mass of one drop in milligrams, from 0 to 70 up, against the surface tension in newtons per "
       "metre, from 0 to 0.08 across, marked simulated. A dashed straight line from the origin, marked Tate's law, "
       "passes 60.6 mg at 0.0728. A solid line in the accent, marked 0.62 times Tate's law, rises less steeply. "
       "Two dots lie on or near the solid line: soapy water, 16.0 mg at 0.030, and water, 37.6 mg at 0.0728. Their "
       "bars of one standard error are shorter than the dots are wide.")


@figure("f1-11-lab-data", size=(WIDE, 2.7), alt=ALT)
def lab_data(c):
    f = Frame(c, XR, YR, (0.55, 0.35, 3.6, 2.3))
    f.axes(xlabel=r"$\gamma$ (N/m)", ylabel=r"$m$ (mg)", xticks=[0, 0.02, 0.04, 0.06, 0.08],
           yticks=[0, 10, 20, 30, 40, 50, 60, 70], xticklabels=["0", "0.02", "0.04", "0.06", "0.08"],
           yticklabels=["0", "10", "20", "30", "40", "50", "60", "70"])
    k = tate_mass(LAB_R, 1.0) * 1e6                # mg for each N/m
    c.path([f(0, 0), f(0.08, 0.08 * k)], color="muted", width=0.9, dash="dashed")
    c.text(f(0.064, 0.064 * k), "Tate's law", pos="above left", gap=4)
    c.path([f(0, 0), f(0.08, 0.08 * k * LAB_FW)], color="accent", width=1.0)
    c.text(f(0.05, 0.05 * k * LAB_FW), r"0.62 $\times$ Tate's law", pos="below right", gap=6, color="accent")
    for g, m, se, words, pos in ((GAMMA_W, M1_W, LAB_WSE, "water", "above left"),
                                 (GAMMA_SOAP, M1_S, LAB_SSE, "soapy water", "below right")):
        y, e = m * 1e6, se / LAB_N * 1e3
        p, q = f(g, y - e), f(g, y + e)
        c.path([p, q], color="ink", width=style.CTRL)
        for v in (p, q):
            c.path([(v[0] - 0.03, v[1]), (v[0] + 0.03, v[1])], color="ink", width=style.CTRL)
        f.mark(g, y, r=2.2)
        c.text(f(g, y), words, pos=pos, gap=6)
    c.text(f(0, 70), "simulated", pos="below right", gap=6, color="mutedtext")
