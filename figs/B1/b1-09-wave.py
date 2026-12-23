"""B1, Chapter 9, fig:mus-wave, Section 1 (a wave of pressure). A sound wave at one moment, over two wavelengths.
The displacement of the layer whose place of rest is x is s = S sin(k x); the change of pressure is -K ds/dx, which
goes as -cos(k x). Top: thin layers of air at x + s, crowded where the change of pressure is largest (k x = pi) and
spread where it is lowest. Middle: the change of pressure. Bottom: the displacement. Not to scale: S k = 0.65 here,
while in a real sound it is about 1e-7."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Three rows over the same length, two wavelengths long. Top: a row of thin vertical lines, the layers of air, "
       "bunched together in two places labelled high and spread apart between and beside them; the spread place in the "
       "middle is labelled low. Middle: a wave "
       "curve about a horizontal line, labelled pressure, with its peaks under the bunched layers and its dips under "
       "the spread ones. Bottom: a second wave curve, labelled displacement, that crosses its line under each peak "
       "and dip of the pressure and is largest halfway between. A dimension line over the top row from one bunch to "
       "the next is labelled lambda.")

LAM = 2.4
K = 2 * math.pi / LAM
S = 0.25
X1 = 2 * LAM
assert round(S * K, 2) == 0.65
YT, YP, YS = 2.5, 1.2, 0.0          # the rows


def s(x):
    return S * math.sin(K * x)


@figure("b1-09-wave", size=(5.2, 3.0), alt=ALT)
def wave(c):
    n = 64
    for i in range(-3, n + 4):
        x0 = X1 * i / n
        x = x0 + s(x0)
        if 0.0 <= x <= X1:
            c.segment((x, YT - 0.38), (x, YT + 0.38), color="ink", width=0.6)
    for x, word in ((0.5 * LAM, "high"), (LAM, "low"), (1.5 * LAM, "high")):
        c.text((x, YT + 0.38), word, pos="above")
    ph.dimension(c, (0.5 * LAM, YT + 0.95), (1.5 * LAM, YT + 0.95), label=r"\lambda")
    for y0, f, name in ((YP, lambda x: -0.42 * math.cos(K * x), "pressure"),
                        (YS, lambda x: 0.42 * math.sin(K * x), "displacement")):
        c.segment((0.0, y0), (X1, y0), color="muted", width=0.6)
        c.curve([(X1 * k / 160, y0 + f(X1 * k / 160)) for k in range(161)], color="accent", width=1.2)
        c.text((X1 + 0.1, y0), name, pos="right")
    for j in range(5):
        x = j * LAM / 2
        c.segment((x, YS - 0.5), (x, YT - 0.42), color="light", width=0.5, dash="dotted")
    c.view(-0.1, X1 + 1.75, -0.6, YT + 1.25)
