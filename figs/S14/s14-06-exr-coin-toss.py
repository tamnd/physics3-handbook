"""S14, Chapter 6, fig:fst-exr-coin-toss. Three students' drawings of the forces on a coin that rises after a toss
(exr:fst-coin-toss, the idea of mis:fst-force-direction). In each panel a coin, its velocity (an open arrow, up) on the
left, and the forces drawn from the coin. (a) the weight down (W units) and a longer arrow up, "force of the toss".
(b) two arrows of equal length, up and down. (c) the weight only. Drawn as the students drew them, no scale; two of the
drawings are wrong, and the problem asks which.
"""

from _s14_02a import open_arrow
from _s14_06a import coin

from phb.figlib import figure
from phb.figlib import physics as ph

W = 0.55           # the length of the weight arrow
TOSS = 0.95        # the length of the up arrow of drawing A

ALT = ("Three panels, each with a coin seen from the side and an open arrow pointing up beside it. (a) An "
       "arrow down marked weight and a longer arrow up marked force of the toss. (b) An arrow up marked force of the "
       "toss and an arrow down marked weight, of equal length. (c) Only an arrow down marked weight.")


def panel(c, up):
    coin(c, 0.0, -0.02)
    open_arrow(c, (-0.45, -0.3), (-0.45, 0.35), color="ink", w=0.035, head=0.13)
    d = ph.force(c, (0.0, 0.0), (0.0, -W), kind="weight")
    c.text(d, "weight", pos="right", gap=4, color="series1")
    if up:
        u = ph.force(c, (0.0, 0.02), (0.0, up), kind="push")
        c.text(u, "force of the toss", pos="above", gap=3)


@figure("s14-06-exr-coin-toss", size=(4.6, 1.9), panels=3, share=True, alt=ALT)
def coin_toss(a, b, c):
    panel(a, TOSS)
    panel(b, W)
    panel(c, None)
