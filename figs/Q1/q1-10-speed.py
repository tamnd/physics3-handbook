"""Q1, Chapter 10, fig:stg-speed. The splitting Delta = mu G D^2/(2K) = mu G D^2/(m v^2) of eq:stg-splitting for mu =
mu_B, D = 3.5 cm and silver atoms (107.8682 u). (a) Against the speed v at G = 1.81 T/mm (the gradient measured 0.201
mm from the edge), from 400 to 1200 m/s; the dot is the speed with K = 2 kT at 1323 K, 638.7 m/s, where Delta =
0.281 mm. (b) For K = 2 kT at the four gradients measured in 1922 (data/Q1/gerlach-stern1922), against the distance
from the edge; the error bars carry the reading errors of the replot (0.003 mm in d, 0.02 T/mm in G). The dashed line
is b = 0.20 mm. The program checks the printed values.
"""

import math

from _q1_01 import K_B, M_U, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a falling curve of the splitting in mm, from 0 to 0.8, against the speed of the atom from "
       "400 to 1200 metres per second, for a gradient of 1.81 T per mm and a moment of one Bohr magneton. A dot marks "
       "639 metres per second and 0.281 mm. Panel b: four points of the expected splitting against the distance from "
       "the knife edge, from 0.10 to 0.45 mm, falling from 0.37 mm at 0.15 mm to 0.17 mm at 0.40 mm, and a horizontal "
       "dashed line at 0.20 mm labelled b, 1922. The line meets the points between 0.30 and 0.40 mm.")

MU_B = 9.2740100657e-24
M_AG = 107.8682 * M_U
D = 0.035
T = 1323.0
KT2 = 2 * K_B * T
SETUP = {r["quantity"]: float(r["value"]) for r in rows("gerlach-stern1922", "setup")}
B_MID = SETUP["trace with field width b"]
GRAD = [(float(r["distance_mm"]), float(r["gradient_T_per_mm"])) for r in rows("gerlach-stern1922", "gradient")]


def split_v(v, g=1.81e3):
    return MU_B * g * D ** 2 / (M_AG * v * v) * 1e3          # mm


def split_k(g):
    return MU_B * g * D ** 2 / (2 * KT2) * 1e3


V2 = math.sqrt(2 * KT2 / M_AG)
assert abs(M_AG - 1.79119e-25) < 1e-29
assert round(V2, 1) == 638.7 and round(split_v(V2), 3) == 0.281 and round(split_v(400), 3) == 0.717
SPL = [split_k(g * 1e3) for _, g in GRAD]
assert [round(x, 4) for x in SPL] == [0.3654, 0.2814, 0.2115, 0.1741]
ERR = [split_k(0.02e3)] * 4


@figure("q1-10-speed", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def speed(a, b):
    g = ph.Frame(a, (400, 1200), (0, 0.8), box=(0, 0, 3.0, 2.2))
    g.axes("v", r"\Delta", "m/s", "mm", xticks=(400, 600, 800, 1000, 1200), yticks=(0, 0.2, 0.4, 0.6, 0.8),
           grid=False)
    g.curve(split_v, 400, 1200, color="accent", width=style.CURVE)
    g.point(V2, split_v(V2), color="ink")
    a.label(g(V2, split_v(V2)), r"2k_\mathrm{B}T", pos="above right", size="footnotesize", gap=3)
    a.caption = r"$G = 1.81\ \mathrm{T/mm}$"
    h = ph.Frame(b, (0.1, 0.45), (0, 0.4), box=(0, 0, 3.0, 2.2))
    h.axes("d", r"\Delta", "mm", "mm", xticks=(0.1, 0.2, 0.3, 0.4), yticks=(0, 0.1, 0.2, 0.3, 0.4), grid=False)
    h.curve(([0.1, 0.45], [B_MID, B_MID]), color="muted", width=style.VECTOR, dash="dashed")
    b.text(h(0.44, B_MID), "b, 1922", pos="above left", size="footnotesize", gap=2)
    h.errorbars([d for d, _ in GRAD], SPL, yerr=ERR, xerr=0.003, color="accent")
    b.caption = "four gradients of 1922"
