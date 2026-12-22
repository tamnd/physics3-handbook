"""S14, Chapter 10, fig:frc-lab-slips (sec:frc-tilt-lab). The simulated slips of lab:frc-tilt-board (LAB of
_s14_10b): the ratio h/d at each of the five slips, for a book cover on wood, on paper and on cloth, and for two
books on wood. In each set the dots are the slips in order, a short line marks their mean, and a hollow point with
an error bar at the right marks the result, the rounded mean with half the range rounded to one significant figure
(0.35, 0.45, 0.60 and 0.35, each +- 0.02).
"""

from _s14_10b import LAB_KEYS, ratios, result

from phb.figlib import figure, style
from phb.figlib import physics as ph

NAMES = LAB_KEYS
assert [f"{result(k)[2]:.2f}" for k in LAB_KEYS] == ["0.35", "0.45", "0.60", "0.35"]

ALT = ("A plot of the ratio h over d, from 0.30 to 0.65 on the upright axis, for four sets of slips side by side:"
       " wood, paper, cloth, and wood with two books. Each set has five dots in a short row, a short line across "
       "them at their mean, and to their right a hollow point with an error bar. The sets on wood lie near 0.35, "
       "paper near 0.45 and cloth near 0.60. The two sets on wood lie at the same height.")


@figure("s14-10-lab-slips", size=(4.4, 2.2), aspect="auto", alt=ALT)
def lab_slips(c):
    f = ph.Frame(c, (0.4, 4.6), (0.30, 0.66))
    yt = [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65]
    f.axes("", "h/d", "", "", xticks=[], yticks=yt, yticklabels=[f"{t:.2f}" for t in yt], grid=True,
           over=(0.15, 0.025))
    for i, (key, name) in enumerate(zip(LAB_KEYS, NAMES)):
        x = i + 1
        r = ratios(key)
        mean, _, m, u, _ = result(key)
        xs = [x - 0.32 + 0.1 * k for k in range(len(r))]
        for xx, y in zip(xs, r):
            c.point(f(xx, y), color="ink", r=2.0)
        c.path([f(xs[0] - 0.06, mean), f(xs[-1] + 0.06, mean)], color="accent", width=style.CURVE)
        f.errorbars([x + 0.3], [m], yerr=[u], color="accent", hollow=True)
        c.text(f(x, 0.30), name, pos="below", gap=4)
