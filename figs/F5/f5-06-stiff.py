"""F5, Chapter 6, fig:ode-stiff. The decay of bismuth-214 into polonium-214 by Euler's method and by implicit Euler.

The rates are L_BI = ln 2/(19.9 min) and L_PO = ln 2/(163.47 us), as in ExampleEuler_stiff and ExampleImplicit.
(a) Euler's method from N_Bi = 1, N_Po = 0, with the steps 0.46 ms (accent) and 0.48 ms (ink): N_Po divided by
P = L_BI N_Bi/L_PO, the value that one step leaves unchanged, after each of the first 60 steps, against the time in
ms. The factor 1 - h L_PO is -0.950 and -1.035. (b) N_Bi over one hour: the exact exp(-L_BI t) (ink), and the implicit
Euler step of Implicit with 6 steps of 600 s (accent dots on a dashed line), which ends at 0.16644 against the exact
0.12370. The steps of 60 s of ExampleImplicit, which end at 0.12818, lie too close to the exact curve to show apart.
"""

import math

from _f5_06 import L_BI, L_PO, euler, fixed, implicit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def decay(t, y, dy):
    dy[0] = -L_BI * y[0]
    dy[1] = L_BI * y[0] - L_PO * y[1]


def euler_runs(h, n):
    path = [[1.0, 0.0]]
    fixed(euler, decay, 0, path[0], h, n, path)
    return path


EULER = {h: euler_runs(h, 60) for h in (0.46e-3, 0.48e-3)}
assert f"{euler_runs(0.46e-3, 200)[-1][1]:.3e}" == "1.369e-07"
assert f"{euler_runs(0.48e-3, 200)[-1][1]:.3e}" == "-1.410e-04"
RATIO = {h: [y[1] / (L_BI * y[0] / L_PO) for y in p] for h, p in EULER.items()}
assert -7.5 < min(RATIO[0.48e-3]) < -6.5 and 8.5 < max(RATIO[0.48e-3]) < 9.5
assert 0 <= min(RATIO[0.46e-3]) and max(RATIO[0.46e-3]) < 2

A = [[-L_BI, 0.0], [L_BI, -L_PO]]


def implicit_run(h):
    path = [[1.0, 0.0]]
    for _ in range(round(3600 / h)):
        path.append(implicit(A, path[-1], h))
    return path


IMP = {h: implicit_run(h) for h in (60.0, 600.0)}
assert f"{IMP[60.0][-1][0]:.5f}" == "0.12818" and f"{IMP[600.0][-1][0]:.5f}" == "0.16644"
assert f"{math.exp(-L_BI * 3600):.5f}" == "0.12370"
assert f"{600 / (2 / L_PO) / 1e6:.2f}" == "1.27"

ALT = ("Two panels. Left: the ratio N Po over P from -8 to 10 against the time in ms from 0 to 30. Two zigzag lines "
       "start at 0. The accent one, labelled h = 0.46 ms, jumps between about 0 and 2 and settles at 1 within about "
       "15 ms. The black one, labelled h = 0.48 ms, swings round 1 with growing size, to about -7 and 9 at 29 ms. "
       "Right: N Bi from 0 to 1 against the time in minutes from 0 to 60. A black curve, labelled exact, falls from "
       "1 to about 0.12. Six accent dots joined by a dashed line, labelled 600 s, lie above it, at 10 minute "
       "spacing, and end near 0.17.")


@figure("f5-06-stiff", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def stiff(a, b):
    g = ph.Frame(a, (0, 31), (-8.5, 10.5), box=(0, 0, 2.3, 1.8))
    g.axes("t", "N_\\mathrm{Po}/P", "ms", "", xticks=[0, 10, 20, 30], yticks=[-5, 0, 5, 10],
           grid=False, xat=-8.5)
    g.curve(([0, 30], [1, 1]), color="ink", width=style.CONSTR, dash="dashed")
    for h, color in ((0.48e-3, "ink"), (0.46e-3, "accent")):
        ts = [1000 * h * k for k in range(len(RATIO[h]))]
        g.curve((ts, RATIO[h]), color=color, width=style.CONSTR)
        for t, r in zip(ts, RATIO[h]):
            g.point(t, r, r=0.8, color=color)
    a.label(g(30, 9.4), "h = 0.48\\ \\mathrm{ms}", pos="left")
    a.label(g(13, -2.3), "h = 0.46\\ \\mathrm{ms}", pos="below", color="accent")
    a.caption = "Euler's method"
    k = ph.Frame(b, (0, 63), (0, 1.08), box=(0, 0, 2.3, 1.8))
    k.axes("t", "N_\\mathrm{Bi}", "min", "", xticks=[0, 20, 40, 60], yticks=[0, 0.5, 1],
           yticklabels=["0", "\\tfrac{1}{2}", "1"], grid=False)
    k.curve(([0.3 * i for i in range(201)], [math.exp(-L_BI * 18 * i) for i in range(201)]), color="ink",
            width=style.CTRL)
    ys = [y[0] for y in IMP[600.0]]
    k.curve(([10 * i for i in range(len(ys))], ys), color="accent", width=style.CONSTR, dash="dashed")
    for i, y in enumerate(ys):
        k.point(10 * i, y, r=1.6, color="accent")
    b.label(k(50, ys[5]), "600\\ \\mathrm{s}", pos="above right", color="accent")
    b.text(k(35, math.exp(-L_BI * 60 * 35)), "exact", pos="below left")
    b.caption = "implicit Euler"
