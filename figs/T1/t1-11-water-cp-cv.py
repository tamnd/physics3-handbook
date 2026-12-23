"""T1, Chapter 11, fig:mxr-water-cp-cv. The two heat capacities of water at 0.101325 MPa and the gap between them.

The isobar of the NIST WebBook from _t1_11.water(), 275.15 K to 371.15 K. (a) The specific heat capacities c_p and
c_V of the WebBook. (b) The gap c_p - c_V of the WebBook as dots, every fourth kelvin, and T alpha^2/(rho kappa) of
eq:mxr-cp-cv from the density at the two pressures alone, as a line. Asserted: the two values of the gap at
298.15 K, 43.75 J/(kg K), and at 353.15 K, 323.97 and 323.91 J/(kg K); the two never part by more than 0.13 J/(kg K).
"""

from _t1_11 import at, water

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = water()
TS = [r["T_K"] for r in W]
R25, R80 = at(W, 298.15), at(W, 353.15)
assert round(R25["diff"], 2) == 43.75 and round(R25["data"], 2) == 43.75
assert round(R80["diff"], 2) == 323.97 and round(R80["data"], 2) == 323.91
assert max(abs(r["diff"] - r["data"]) for r in W) < 0.13

ALT = ("Two graphs of water at one atmosphere against the temperature, from 275 to 372 kelvin. (a) The two "
       "specific heat capacities in joules per kilogram kelvin. They start together near 4210 at 277 kelvin. The "
       "heat capacity at a fixed pressure dips to about 4180 and rises again to 4213. The one at a fixed volume "
       "falls steadily to about 3780. (b) The gap between them, from 0 to about 435. The dots of the data lie on "
       "the line worked out from the density alone, which rises ever faster from zero at 277 kelvin.")


@figure("t1-11-water-cp-cv", size=(FULL, 2.3), panels=2, alt=ALT)
def water_cp_cv(a, b):
    f = ph.Frame(a, (270, 375), (3750, 4250), box=(0, 0, 2.0, 1.6))
    f.axes("T", "c", r"\mathrm{K}", r"\mathrm{J/(kg\,K)}", xticks=[275, 300, 325, 350, 375],
           yticks=[3800, 3900, 4000, 4100, 4200], grid=True, over=0.12)
    f.curve((TS, [r["cp_J_kgK"] for r in W]), color="series5")
    f.curve((TS, [r["cv_J_kgK"] for r in W]), color="series1")
    a.label(f(350, at(W, 350.15)["cp_J_kgK"]), "c_p", pos="above", gap=3, color="series5")
    a.label(f(350, at(W, 350.15)["cv_J_kgK"]), "c_V", pos="below left", gap=3, color="series1")
    a.caption = "heat capacities"
    g = ph.Frame(b, (270, 375), (0, 450), box=(0, 0, 2.0, 1.6))
    g.axes("T", r"c_p - c_V", r"\mathrm{K}", r"\mathrm{J/(kg\,K)}", xticks=[275, 300, 325, 350, 375],
           yticks=[0, 100, 200, 300, 400], grid=True, over=0.12)
    g.curve((TS, [r["diff"] for r in W]), color="ink", width=style.VECTOR)
    for r in W[::4]:
        g.point(r["T_K"], r["data"], color="series1", r=1.7)
    b.label(g(320, at(W, 320.15)["diff"]), r"T\alpha_V^2/(\rho\kappa_T)", pos="above left", gap=4)
    b.caption = "the gap"
