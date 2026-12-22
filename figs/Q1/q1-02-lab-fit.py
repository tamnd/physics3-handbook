"""Q1, Chapter 2, fig:fst-lab-fit. The data lab: K of Bertozzi's runs (data/Q1/bertozzi1964) against gamma - 1 from
the times of flight, with error bars from an assumed time uncertainty of 0.05e-8 s, the weighted line through the
origin (slope m c^2 = 0.589 MeV) and the line of the rest energy of the electron, 0.511 MeV.

The program checks the numbers of the alt text and of the text: the four points, their error bars, the fit, chi^2, and
that the run of 15 MeV has v/c above 1.
"""

from _q1_02 import MEC2, lab_fit, lab_points

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = lab_points()
FIT = lab_fit(PTS)
USE = [p for p in PTS if p["x"] is not None]
assert len(USE) == 4 and PTS[4]["x"] is None and f"{PTS[4]['beta']:.4f}" == "1.0007"
assert [f"{p['x']:.2f}" for p in USE] == ["1.01", "1.41", "2.55", "5.13"]
assert [f"{p['sx']:.2f}" for p in USE] == ["0.09", "0.19", "0.71", "3.94"]
assert f"{FIT['mc2']:.3f}" == "0.589" and f"{FIT['smc2']:.3f}" == "0.044" and f"{FIT['chi2']:.1f}" == "5.7"
X_TOP = 10.0
assert USE[0]["x"] > USE[0]["K"] / MEC2 > USE[0]["K"] / FIT["mc2"]
assert USE[1]["x"] < USE[1]["K"] / FIT["mc2"] < USE[1]["K"] / MEC2
assert all(p["x"] + p["sx"] < X_TOP for p in USE)

ALT = ("A plot of the kinetic energy K, from 0 to 5 MeV, against gamma minus 1, from 0 to 10. Four points with "
       "horizontal error bars: 1.01 plus or minus 0.09 at 0.5 MeV, 1.41 plus or minus 0.19 at 1.0 MeV, 2.55 plus or "
       "minus 0.71 at 1.5 MeV, and 5.13 plus or minus 3.94 at 4.5 MeV, whose bar is long. A solid line from the "
       "origin, labelled fit, has the slope 0.589 MeV. A dashed line from the origin, labelled 0.511 MeV, is a "
       "little less steep. The first point lies to the right of both lines and the second to the left of both.")


@figure("q1-02-lab-fit", size=(WIDE, 2.5), alt=ALT)
def lab_fit_fig(c):
    g = ph.Frame(c, (0, X_TOP), (0, 5), box=(0, 0, 5.0, 2.6))
    g.axes(r"\gamma - 1", r"K\;(\mathrm{MeV})", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3, 4, 5],
           grid=False)
    m = FIT["mc2"]
    g.curve(lambda x: m * x, 0, 5 / m, color="accent", width=style.CURVE)
    c.text(g(5 / m, 5) + (-0.08, 0), r"fit: $0.589\ \mathrm{MeV}$", pos="left", size="footnotesize",
           color="accent")
    g.curve(lambda x: MEC2 * x, 0, 5 / MEC2, color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(7, MEC2 * 7) + (0.06, -0.06), r"$0.511\ \mathrm{MeV}$", pos="below right", size="footnotesize",
           color="muted")
    g.errorbars([p["x"] for p in USE], [p["K"] for p in USE], xerr=[p["sx"] for p in USE], r=2.2)
