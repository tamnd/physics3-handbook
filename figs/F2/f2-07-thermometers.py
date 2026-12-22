"""F2, Chapter 7, fig:cov-thermometers. Two thermometers in one bath that drifts (ex:cov-thermometers, _f2_07).

(a) The six simulated readings TA of thermometer A and TB of B (seed 20261403) against the number of the reading.
(b) The deviation of each reading of B from its mean TB_BAR against that of A from TA_BAR, with a dashed line of slope
1 through the origin. The asserts check that both rise by about 0.2 degrees C, the printed r = 0.99 (R_AB) and that
every point lies in its frame.
"""

from _f2_07 import N_T, R_AB, TA, TA_BAR, TB, TB_BAR

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DA = [a - TA_BAR for a in TA]
DB = [b - TB_BAR for b in TB]
LAB_R = f"{R_AB:.2f}"
assert LAB_R == "0.99" and N_T == 6
assert all(0.15 <= t[-1] - t[0] <= 0.3 for t in (TA, TB)), (TA, TB)
assert 39.9 < min(TB) and max(TA) < 40.45
assert max(abs(d) for d in DA + DB) < 0.15

ALT = ("Two panels. (a) Readings in degrees Celsius from 39.8 to 40.45 against the reading number 1 to 6. The six "
       "dots of A and the six dots of B, labelled at the first reading and each joined by lines, run about 0.2 degrees apart, "
       "A above B, and both rise by about 0.2 degrees from the first reading to the last. (b) The deviation of B from its mean against that of A, both "
       "in degrees Celsius from -0.15 to 0.15, with six dots close to a dashed line of slope 1 through the origin "
       "and the note r = 0.99.")


@figure("f2-07-thermometers", size=(FULL, 2.2), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def thermometers(a, b):
    f = ph.Frame(a, (0.5, 6.5), (39.8, 40.45), box=(0, 0, 2.6, 1.8))
    f.axes(r"\text{reading}", "T", "", r"^\circ C", xticks=range(1, 7), yticks=(39.9, 40.1, 40.3), grid=False,
           over=0.12)
    ns = list(range(1, N_T + 1))
    for t, name, col in ((TA, "A", "accent"), (TB, "B", "ink")):
        f.curve((ns, t), color=col, width=style.CTRL)
        for n, v in zip(ns, t):
            f.point(n, v, color=col, r=1.7)
    a.label(f(1, TA[0]), "A", pos="above", gap=4, color="accent")
    a.label(f(1, TB[0]), "B", pos="below", gap=4)
    a.caption = "the readings"

    g = ph.Frame(b, (-0.15, 0.15), (-0.15, 0.15), box=(0, 0, 1.8, 1.8))
    g.axes(r"T_\mathrm{A} - \bar T_\mathrm{A}", "", r"^\circ C", "", xticks=(-0.1, 0, 0.1), yticks=(-0.1, 0, 0.1),
           grid=False, over=0.12)
    b.label(g(-0.15, 0.15) + (0, 0.12), r"T_\mathrm{B} - \bar T_\mathrm{B}\;(^\circ\mathrm{C})", pos="right", gap=4)
    g.curve(lambda x: x, -0.15, 0.15, color="muted", width=style.CTRL, dash="dashed")
    for x, y in zip(DA, DB):
        g.point(x, y, color="ink", r=1.7)
    b.label(g(0.02, -0.1), rf"r = {LAB_R}", pos="right", gap=0)
    b.caption = "the deviations"
