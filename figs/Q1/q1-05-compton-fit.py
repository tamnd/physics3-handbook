"""Q1, Chapter 5, fig:xry-compton-fit. The three shifts of Compton (1923), data/Q1/compton1923, against 1 - cos theta:
each shift from the two tops of a panel by lambda' = lambda sin(theta_B')/sin(theta_B), eq:xry-ratio, with lambda =
71.07 pm. Error bars of 0.075 pm, the reading error 0.3 minute of arc of each top. The solid line is the least-squares
line through the origin; the dashed line has the slope lambda_C of CODATA 2022."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import COMPTON, rows  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the shift of the wavelength in picometres, from 0 to 5, against one minus the cosine of the "
       "scattering angle, from 0 to 2. Three dots with short vertical error bars are at 0.29, 1 and 1.71, at the "
       "heights 0.55, 2.41 and 4.15. A solid line from the origin, labelled fit 2.415 pm, passes close to the two "
       "upper dots, and the lowest dot lies below it. A dashed line from the origin, labelled CODATA 2.426 pm, lies "
       "almost on the solid line.")

LAM = 71.07                                     # pm, the mean K-alpha line of molybdenum


def bragg(arcmin: str) -> float:
    return math.radians(6.5 + float(arcmin) / 60)


PTS = [(1 - math.cos(math.radians(float(r["angle_deg"]))),
        LAM * (math.sin(bragg(r["modified_arcmin"])) / math.sin(bragg(r["unmodified_arcmin"])) - 1))
       for r in rows("compton1923", "compton-fig4") if r["modified_arcmin"]]
SLOPE = sum(x * y for x, y in PTS) / sum(x * x for x, _ in PTS)
ERR = LAM / math.tan(bragg("12.1")) * math.radians(0.3 * math.sqrt(2) / 60)

assert [f"{y:.2f}" for _, y in PTS] == ["0.55", "2.41", "4.15"]
assert f"{SLOPE:.3f}" == "2.415" and f"{COMPTON:.3f}" == "2.426" and f"{ERR:.3f}" == "0.075"


@figure("q1-05-compton-fit", size=(WIDE, 2.5), alt=ALT)
def compton_fit(c):
    g = ph.Frame(c, (0, 2), (0, 5), box=(0, 0, 5.4, 3.0))
    g.axes(r"1 - \cos\theta", r"\Delta\lambda", "", "pm", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 1, 2, 3, 4, 5])
    g.curve(lambda x: SLOPE * x, 0, 2, color="accent", n=2)
    g.curve(lambda x: COMPTON * x, 0, 2, color="ink", width=style.VECTOR, dash="dashed", n=2)
    g.errorbars([x for x, _ in PTS], [y for _, y in PTS], yerr=[ERR] * len(PTS), r=2.0)
    c.label(g(2, SLOPE * 2), r"\mathrm{fit}\ 2.415\ \mathrm{pm}", pos="below right", color="accent", gap=3)
    c.label(g(0.8, COMPTON * 0.8), r"\mathrm{CODATA}\ 2.426\ \mathrm{pm}", pos="above left", gap=2)
