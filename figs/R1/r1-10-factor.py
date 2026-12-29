"""R1, Chapter 10, fig:dop-factor. The Doppler factor f/f_0 against the speed of approach beta, from -0.9 to 0.9, on a
logarithmic scale of f/f_0 from 0.1 to 10.

- Light, eq:dop-factor: sqrt((1 + beta)/(1 - beta)), from 0.229 at beta = -0.9 to 4.359 at beta = 0.9.
- Sound from a source that moves through the air, 1/(1 - beta), dashed: from 0.526 to 10.
- Sound heard by a listener who moves through the air, 1 + beta, dotted: from 0.1 to 1.9.
For sound beta is the speed divided by the speed of sound. At every beta the factor of light is the geometric mean of
the two factors of sound, and on the log scale the curve of light is symmetric about the point (0, 1).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def light(b):
    return math.sqrt((1 + b) / (1 - b))


def source(b):
    return 1 / (1 - b)


def listener(b):
    return 1 + b


assert round(light(0.9), 3) == 4.359 and round(light(-0.9), 3) == 0.229
assert round(source(0.9), 6) == 10 and round(source(-0.9), 3) == 0.526 and round(listener(-0.9), 6) == 0.1
for b in (-0.9, -0.3, 0.0, 0.5, 0.9):
    assert abs(light(b) ** 2 - source(b) * listener(b)) < 1e-12
    assert abs(light(-b) * light(b) - 1) < 1e-12

X0, X1, Y0, Y1 = -0.9, 0.9, -1.0, 1.0
YT = [0.1, 0.2, 0.5, 1, 2, 5, 10]
ALT = ("A graph with the speed of approach beta across, from minus 0.9 to 0.9, and the factor f over f zero up, on "
       "a logarithmic scale from 0.1 to 10. Three rising curves pass through the point beta 0, factor 1, where they "
       "touch. The solid curve for light runs from 0.23 at the left to 4.4 at the right and has the same shape above "
       "and below 1. The dashed curve for a moving source of sound runs from 0.53 to 10, and the dotted curve for a "
       "moving listener runs from 0.1 to 1.9. The curve of light lies between the other two on both sides. A key at "
       "the upper left names the three curves.")


@figure("r1-10-factor", size=(FULL, 2.7), aspect="auto", alt=ALT)
def factor(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 4.2, 2.2))
    f.axes(r"\beta", r"f/f_0", xticks=[-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9],
           xticklabels=["\u22120.9", "\u22120.6", "\u22120.3", "0", "0.3", "0.6", "0.9"],
           yticks=[math.log10(v) for v in YT], yticklabels=[f"{v:g}" for v in YT], grid=False, yat=X0)
    c.path([f(X0, 0.0), f(X1, 0.0)], color="light", width=style.GRID)
    n = 180
    bs = [X0 + (X1 - X0) * i / n for i in range(n + 1)]
    f.curve((bs, [math.log10(light(b)) for b in bs]), color="accent")
    f.curve((bs, [math.log10(source(b)) for b in bs]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((bs, [math.log10(listener(b)) for b in bs]), color="ink", width=style.VECTOR, dash="dotted")
    # a key in the empty upper left, so that no name sits between two curves that run close together
    key = [("light", "accent", style.CURVE, "solid"), ("moving source", "ink", style.VECTOR, "dashed"),
           ("moving listener", "ink", style.VECTOR, "dotted")]
    for i, (name, col, w, dash) in enumerate(key):
        y = 0.88 - 0.2 * i
        c.path([f(-0.84, y), f(-0.70, y)], color=col, width=w, dash=dash)
        c.text(f(-0.67, y), name, pos="right", gap=0, color=col)
