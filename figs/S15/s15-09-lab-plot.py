"""S15, Chapter 9, fig:trq-lab-plot (sec:trq-ladder-lab). The simulated values of mu_s of the lab (MU of _s15_09e.py),
five runs in each of the three sets (no coins, coins low, coins high), as small dots in the order of the runs. Beside
each set, its result (the mean rounded to 0.01) with half the range rounded to one figure, as a bar (RES). The dashed
line is the 0.40 that the computer used (MU_MODEL). Above each set, its slip angle from tan(theta) = f / mean (ANG).
The readings are simulated, and the caption says so.
"""

from _s15_09e import ANG, CASES, MU, MU_MODEL, NAMES, RES

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{RES[k][2]:.2f}" for k in CASES] == ["0.39"] * 3 and [RES[k][3] for k in CASES] == [0.02, 0.03, 0.02]
assert [round(ANG[k]) for k in CASES] == [52, 44, 58]

ALT = ("A graph of mu sub s from 0.34 to 0.44 for three sets side by side: no coins, coins low and coins high. "
       "Each set has five small dots next to each other, between about 0.36 and 0.42. Beside the dots of each set, "
       "a larger dot at 0.39 has an error bar: from 0.37 to 0.41 for no coins, from 0.36 to 0.42 for coins low, "
       "and from 0.37 to 0.41 for coins high. A dashed line runs across the graph at 0.40. Above the three sets the "
       "angles theta are marked 52, 44 and 58 degrees.")


@figure("s15-09-lab-plot", size=(4.6, 2.3), aspect="auto", alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0.4, 3.6), (0.34, 0.44))
    ys = [0.34, 0.36, 0.38, 0.40, 0.42, 0.44]
    f.axes("", r"\mu_s", xticks=[], yticks=ys, yticklabels=[f"{y:.2f}" for y in ys], over=(0.12, 0.006))
    c.path([f(0.4, MU_MODEL), f(3.6, MU_MODEL)], color="accent", width=style.CTRL, dash="dashed")
    for i, k in enumerate(CASES, start=1):
        xs = [i - 0.42 + 0.1 * j for j in range(5)]
        for x, m in zip(xs, MU[k]):
            f.point(x, m, color="muted", r=1.8)
        f.errorbars([i + 0.25], [RES[k][2]], yerr=[RES[k][3]], r=2.4, color="ink")
        c.text(f(i, 0.34), NAMES[k], pos="below", gap=4)
        c.label(f(i, 0.432), rf"\theta = {round(ANG[k])}^\circ", pos="center")
