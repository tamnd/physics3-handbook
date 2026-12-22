"""Q1, Chapter 2, fig:fst-k-v. The kinetic energy at high speed. Panel a: K/(m c^2) by Newton, v^2/(2c^2), and by
relativity, gamma - 1. Panel b: the ratio (gamma - 1) m c^2 / (m v^2 / 2).

The program checks the numbers of the alt text and the caption: the ratio is 1.07 at 0.3, 1.24 at 0.5 and 3.20 at
0.9.
"""

from _q1_02 import gamma

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def ratio(b: float) -> float:
    return (gamma(b) - 1) / (0.5 * b * b)


K_TOP, R_TOP = 3.0, 5.0
B_K = (1 - 1 / (1 + K_TOP) ** 2) ** 0.5
B_R = 0.9
while ratio(B_R) < R_TOP:
    B_R += 1e-5
MARKS = [(b, ratio(b)) for b in (0.3, 0.5, 0.9)]
assert [f"{r:.2f}" for _, r in MARKS] == ["1.07", "1.24", "3.20"]

ALT = ("Two plots against v over c from 0 to 1. Left: the kinetic energy in units of m c squared. A dashed curve "
       "labelled Newton rises to 0.5 at v over c equal to 1. A solid curve labelled relativity lies on it at low "
       "speed, rises above it after about 0.4, and grows without limit near 1. Right: the ratio of the two kinetic "
       "energies, relativity over Newton. It starts at 1, is 1.07 at 0.3 and 1.24 at 0.5, and rises steeply near "
       "1; points mark 0.3, 0.5 and 0.9, where it is 3.20.")


@figure("q1-02-k-v", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def k_v(a, b):
    g = ph.Frame(a, (0, 1), (0, K_TOP), box=(0, 0, 4.0, 2.6))
    g.axes(r"v/c", r"K/(mc^2)", "", "", xticks=[0, 0.5, 1], yticks=[0, 1, 2, 3], grid=False)
    g.curve(lambda x: 0.5 * x * x, 0, 1, color="muted", width=style.VECTOR, dash="dashed")
    a.text(g(1, 0.5) + (0.05, 0), "Newton", pos="right", size="footnotesize", color="muted")
    g.curve(lambda x: gamma(x) - 1, 0, B_K, color="accent", n=400)
    a.text(g(0.86, gamma(0.86) - 1) + (-0.1, 0.05), "relativity", pos="left", size="footnotesize",
           color="accent")
    a.caption = "kinetic energy"

    h = ph.Frame(b, (0, 1), (0, R_TOP), box=(0, 0, 4.0, 2.6))
    h.axes(r"v/c", r"K/(mv^2/2)", "", "", xticks=[0, 0.5, 1], yticks=[0, 1, 2, 3, 4, 5], grid=False)
    b.segment(h(0, 1), h(1, 1), color="muted", width=style.CTRL, dash="dashed")
    h.curve(lambda x: ratio(max(x, 1e-4)), 0, B_R, color="accent", n=400)
    for (x, r), pos in zip(MARKS, ("above left", "below right", "left")):
        h.point(x, r, color="accent", r=2.4)
        b.label(h(x, r), f"{r:.2f}", pos=pos, size="footnotesize")
    b.caption = "ratio, relativity over Newton"
