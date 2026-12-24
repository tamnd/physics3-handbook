"""B1, Chapter 9, fig:mus-opening, the opening. Top: a guitar string of length L plucked to a height h at L/5, at the
moment t = 0.13 T_1 after its release, as the sum of its first 6 modes (the smooth shape a camera with a
short exposure shows) y_n = b_n sin(n pi x / L) cos(2 pi n t /
T_1), b_n = 2 h sin(n pi / 5) / (n^2 pi^2 (1/5)(4/5)) (_b1_09.pluck); the sideways motion is enlarged. Bottom: the
spectrum of the note as bars at n x 110 Hz for n = 1 to 10, of height |b_n| / b_1. Mode 5, and mode 10, have a node
at the point of the pluck, so their bars are zero."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import pluck

ALT = ("Two panels. Top: a string stretched between a nut on the left and a bridge on the right, bent into a smooth "
       "shape with a broad hump and a gentle dip, much larger than on a real string. Bottom: a bar chart of the "
       "spectrum of the note, with bars at 110, 220, 330 and more hertz up to 1100. The first bar is tallest and "
       "the bars get shorter towards the right; the bars at 550 Hz and 1100 Hz are missing.")

LEN, H, T = 4.0, 0.55, 0.13
B = [pluck(n) for n in range(1, 31)]
assert abs(B[4]) < 1e-12 and abs(B[9]) < 1e-12
AMP = [abs(b) / B[0] for b in B[:10]]
assert round(AMP[1], 3) == 0.405 and round(AMP[2], 3) == 0.180


def y(x):
    return H * sum(b * math.sin(n * math.pi * x / LEN) * math.cos(2 * math.pi * n * T)
                   for n, b in enumerate(B[:6], start=1))


@figure("b1-09-opening", size=(5.2, 3.3), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.curve([(LEN * k / 200, y(LEN * k / 200)) for k in range(201)], color="accent", width=1.4)
    a.segment((0.0, 0.0), (LEN, 0.0), color="light", width=0.5, dash="dashed")
    for x, name, pos in ((0.0, "nut", "left"), (LEN, "bridge", "right")):
        a.segment((x, -0.18), (x, 0.18), color="ink", width=2.0)
        a.text((x, 0.0), name, pos=pos)
    a.view(-0.7, LEN + 0.9, -0.35, 0.45)
    a.caption = "the string"
    ph.plot_frame(b, 0, 1210, 0, 1.12, x="f", xunit="Hz", y="", xticks=[110 * n for n in range(1, 11)],
                  yticks=[], grid=False)
    for n, h in enumerate(AMP, start=1):
        if h > 1e-9:
            f = 110.0 * n
            b.region([(f - 14, 0.0), (f + 14, 0.0), (f + 14, h), (f - 14, h)], color="accent", k=0.3)
    b.caption = "its spectrum"
