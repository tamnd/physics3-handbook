"""Q2, Chapter 6, fig:cmt-least. Three states, the density of the place and of the momentum, with units of a length l.
"""

import math

from phb.figlib import FULL, figure, style

S2, D2 = 0.5, 3.0                    # the width of each hill of the third state and their distance


def two(k):
    return (math.exp(-S2 * S2 * k * k) * math.cos(k * D2 / 2)) ** 2


XS = [-4 + i / 50 for i in range(401)]
KS = [-5.5 + i / 50 for i in range(551)]
E = math.exp(-D2 * D2 / 8 / S2 / S2)
SX = math.sqrt(S2 * S2 + D2 * D2 / 4 / (1 + E))
SK = math.sqrt((1 - D2 * D2 / 4 / S2 / S2 * E / (1 + E)) / 4 / S2 / S2)
H = 1 / math.sqrt(2)
CASES = [  # psi(x), density of k, spreads
    (lambda x: math.exp(-x * x / 2), lambda k: math.exp(-k * k), H, H),
    (lambda x: math.exp(-x * x / 2) * math.cos(x * x), lambda k: math.exp(-k * k / 5), H, math.sqrt(2.5)),
    (lambda x: math.exp(-(x - D2 / 2) ** 2 / 4 / S2 / S2) + math.exp(-(x + D2 / 2) ** 2 / 4 / S2 / S2), two, SX, SK),
]
ENV = [lambda x: math.exp(-x * x), lambda x: math.exp(-x * x), lambda x: CASES[2][0](x) ** 2]
assert [f"{q[2] * q[3]:.2f}" for q in CASES] == ["0.50", "1.12", "1.49"]
ALT = ("Three pictures, each with a hill for the place above and one for the momentum below, and a bar under each. a: two "
       "hills of equal width, the product of the spreads is 0.50. b: the hill of the place is the same, but a thin wave "
       "with shorter and shorter steps lies in it. The hill of the momentum is wider, and the product is 1.12. c: two "
       "hills of the place, and a row of narrow peaks for the momentum. The product is 1.49.")


@figure("q2-06-least", size=(FULL, 3.4), panels=3, share=True, alt=ALT)
def least(*canvases):
    for i, c in enumerate(canvases):
        psi, dk, sx, sk = CASES[i]
        for y, f, xs, k, s, name in ((3.0, ENV[i], XS, 0.9, sx, "x"), (0, dk, KS, 0.65, sk, "p")):
            area = sum(f(x) for x in xs) * 0.02
            up = 2.3 / area
            pts = [(k * x, y + min(up, 9) * f(x)) for x in xs]
            c.region([(k * xs[0], y)] + pts + [(k * xs[-1], y)], color="accent", k=0.75, edge=None)
            c.path(pts, color="accent", width=style.VECTOR)
            if name == "x":
                c.path([(k * x, y + math.sqrt(up) * 0.85 * psi(x)) for x in xs], color="ink", width=style.CTRL)
            c.segment((-3.6, y), (3.6, y), color="ink", width=style.AXIS)
            c.label((3.6, y), name, pos="right", size="footnotesize", gap=3)
            b = y - (0.95 if name == "x" else 0.4)
            c.segment((-k * s, b), (k * s, b), color="ink", width=style.CURVE)
            for e in (-1, 1):
                c.segment((e * k * s, b - 0.1), (e * k * s, b + 0.1), color="ink", width=style.VECTOR)
        c.label((0, -0.95), rf"\Delta x\,\Delta p = {sx * sk:.2f}\,\hbar", pos="center", size="footnotesize")
        c.view(-3.8, 4.1, -1.3, 5.0)
    for c, t in zip(canvases, ("a Gaussian", "with a bent wave", "two hills")):
        c.caption = t
