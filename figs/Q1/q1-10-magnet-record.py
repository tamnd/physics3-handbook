"""Q1, Chapter 10, fig:stg-magnet-record. The record of the phone and scale lab of @sec:stg-magnet-lab (simulated
readings, the table of the section). (a) The field B on the axis of the first magnet against the distance z, on
log-log axes: the least-squares line of ln B against ln z has the slope -3.00 +- 0.03, the field of a dipole. (b) The
force F = Delta M x 9.81 m/s^2 against the gradient G = 3k/z^4, with k the mean of B z^3 (4.79e-8 T m^3): filled dots
with like poles facing, open circles with the second magnet turned over. The lines go through zero with the slopes of
the least-squares fits through zero, mu' = 0.238 A m^2 and -0.237 A m^2. The program checks these numbers.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: the field B in microtesla against the distance z in mm, both on logarithmic axes, z from "
       "20 to 70 and B from 100 to 5000. Seven dots fall on a straight line labelled B proportional to z to the minus "
       "3. Panel b: the force F in millinewtons against the gradient G in tesla per metre from 0 to 0.4. Seven filled "
       "dots rise along a straight line through zero to 87 mN at 0.37 T per m, labelled like poles. Seven open circles "
       "fall along a second line through zero to minus 88 mN, labelled turned over.")

Z = [25, 30, 35, 40, 45, 50, 60]                                   # mm
B = [3077, 1821, 1080, 751, 519, 384, 224]                         # microtesla
LIKE = [8.83, 4.48, 2.39, 1.40, 0.88, 0.56, 0.27]                  # g
TURN = [-9.01, -3.95, -2.40, -1.34, -0.89, -0.55, -0.32]           # g
MU0 = 1.25663706127e-6
GRAV = 9.81

lx = [math.log(z) for z in Z]
ly = [math.log(b) for b in B]
n = len(Z)
mx, my = sum(lx) / n, sum(ly) / n
SLOPE = sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / sum((x - mx) ** 2 for x in lx)
ICPT = my - SLOPE * mx
K = sum(b * 1e-6 * (z * 1e-3) ** 3 for b, z in zip(B, Z)) / n
MU = 2 * math.pi * K / MU0
G = [3 * K / (z * 1e-3) ** 4 for z in Z]
F1 = [m * 1e-3 * GRAV * 1e3 for m in LIKE]                         # mN
F2 = [m * 1e-3 * GRAV * 1e3 for m in TURN]
S1 = sum(f * g for f, g in zip(F1, G)) / sum(g * g for g in G) / 1e3
S2 = sum(f * g for f, g in zip(F2, G)) / sum(g * g for g in G) / 1e3
assert round(SLOPE, 2) == -3.00 and round(K * 1e8, 2) == 4.79 and round(MU, 3) == 0.239
assert round(S1, 3) == 0.238 and round(S2, 3) == -0.237
assert round(G[0], 3) == 0.368 and round(F1[0]) == 87 and round(F2[0]) == -88

LZ = (math.log10(20), math.log10(70))
LB = (math.log10(100), math.log10(5000))


@figure("q1-10-magnet-record", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def magnet_record(a, b):
    g = ph.Frame(a, LZ, LB, box=(0, 0, 2.7, 2.2))
    zt, bt = (20, 30, 40, 50, 60, 70), (100, 200, 500, 1000, 2000, 5000)
    g.axes(r"z\;(\mathrm{mm})", r"B\;(\mu\mathrm{T})", xticks=[math.log10(v) for v in zt],
           yticks=[math.log10(v) for v in bt], xticklabels=[str(v) for v in zt], yticklabels=[str(v) for v in bt],
           grid=False)
    fit = lambda lz: (ICPT + SLOPE * lz * math.log(10)) / math.log(10)
    g.curve(fit, LZ[0] + 0.02, LZ[1] - 0.02, color="ink", width=style.VECTOR)
    for z, bb in zip(Z, B):
        g.point(math.log10(z), math.log10(bb), color="accent")
    a.label(g(math.log10(45), fit(math.log10(45))), r"B \propto z^{-3}", pos="above right", size="footnotesize", gap=4)
    a.caption = "field on the axis"
    h = ph.Frame(b, (0, 0.4), (-100, 100), box=(0, 0, 2.7, 2.2))
    h.axes(r"G\;(\mathrm{T/m})", r"F\;(\mathrm{mN})", xticks=(0, 0.1, 0.2, 0.3, 0.4),
           yticks=(-100, -50, 0, 50, 100), grid=False)
    h.curve(([0, 0.4], [0, 0]), color="muted", width=style.CONSTR)
    h.curve(lambda x: 1e3 * S1 * x, 0, 0.39, color="ink", width=style.VECTOR)
    h.curve(lambda x: 1e3 * S2 * x, 0, 0.39, color="ink", width=style.VECTOR, dash="dashed")
    for gg, f1, f2 in zip(G, F1, F2):
        h.point(gg, f1, color="accent")
        h.point(gg, f2, color="accent", hollow=True)
    b.text(h(0.2, 1e3 * S1 * 0.2), "like poles", pos="below right", size="footnotesize", gap=4)
    b.text(h(0.2, 1e3 * S2 * 0.2), "turned over", pos="below left", size="footnotesize", gap=4)
    b.caption = "force against gradient"
