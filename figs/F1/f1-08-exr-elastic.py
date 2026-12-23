"""F1, Chapter 8, fig:bio-exr-elastic. Two columns of one material in elastic similarity, for exr:bio-elastic: the
large column is 4 times as long as the small one and 8 times as thick.
"""

from phb.figlib import HALF, figure, tint

D0, L0 = 0.06, 0.45

ALT = ("Two upright columns on a base line. The left column is thin and short, marked l and d. The right column is "
       "four times as tall, marked 4l, and eight times as thick, marked 8d.")


@figure("f1-08-exr-elastic", size=(HALF, 2.3), alt=ALT)
def exr_elastic(c):
    c.path([(0.0, 0.2), (2.3, 0.2)], color="ink", width=0.8)
    for x, k_d, k_l, ld, ll in ((0.55, 1, 1, "d", "l"), (1.55, 8, 4, "8d", "4l")):
        d, length = D0 * k_d, L0 * k_l
        c.rounded_rect(x - d / 2, 0.2, x + d / 2, 0.2 + length, 0.01, color="ink", width=0.7, fill=tint("ink", 0.85))
        c.arrow((x - d / 2, 0.08), (x + d / 2, 0.08), both=True, width=0.5)
        c.label((x, 0.08), ld, pos="below", gap=2)
        c.arrow((x + d / 2 + 0.1, 0.2), (x + d / 2 + 0.1, 0.2 + length), both=True, width=0.5)
        c.label((x + d / 2 + 0.1, 0.2 + length / 2), ll, pos="right", gap=3)
