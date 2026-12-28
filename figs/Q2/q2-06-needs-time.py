"""Q2, Chapter 6, fig:cmt-needs-time. The mean place of the nitrogen atom with its spread, and how fast a state can leave its start.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OVER = 20.94                         # ps
AL2 = 4                              # coherent state with the mean number 4: spread of the energy 2 steps


def same(k, u):
    """The probability of the start after u = (spread of the energy) t / hbar."""
    if k == 0:
        return math.cos(u) ** 2
    if k == 1:                       # two levels with the parts 0.8 and 0.2: spread 0.4 steps
        return 1 - 4 * 0.16 * math.sin(u / 0.4 / 2) ** 2
    return math.exp(-2 * AL2 * (1 - math.cos(u / 2)))


US = [i * math.pi / 200 for i in range(201)]
assert all(same(k, u) >= math.cos(u) ** 2 - 1e-12 for k in (1, 2) for u in US if u <= math.pi / 2)
assert abs(6.65 / OVER - 1 / math.pi) < 1e-3
ALT = ("Panel a: a cosine from plus 1, above, to minus 1, below, and back, in 42 picoseconds. A band lies around it. It has no "
       "width at the turning points and is widest where the cosine crosses zero. Panel b: three curves start at 1. The curve "
       "for two equal levels falls to 0 along the dashed limit. The curve for two unequal levels turns back at 0.36. The "
       "curve for many levels falls to 0 a little above the limit.")


@figure("q2-06-needs-time", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def needs_time(a, b):
    g = ph.Frame(a, (0, 42), (-1.5, 1.5), box=(0, 0, 4.4, 3.8))
    ts = [42 * i / 160 for i in range(161)]
    mid, half = [math.cos(math.pi * t / OVER) for t in ts], [abs(math.sin(math.pi * t / OVER)) for t in ts]
    a.region([g(t, m + s) for t, m, s in zip(ts, mid, half)] + [g(t, m - s) for t, m, s in list(zip(ts, mid, half))[::-1]],
             color="accent", k=0.75, edge=None)
    g.axes("t", r"\langle A\rangle", "ps", "", xticks=[0, 10, 20, 30, 40], yticks=[-1, 0, 1], over=(0.12, 0.1))
    g.curve(lambda t: math.cos(math.pi * t / OVER), n=120, color="accent")
    h = ph.Frame(b, (0, math.pi), (0, 1.1), box=(0, 0, 4.4, 3.8))
    h.axes(r"\Delta E\,t/\hbar", "P", "", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    for k, dash in ((1, None), (2, "dotted")):
        b.path([h(u, same(k, u)) for u in US], color="accent", width=style.CURVE, **({"dash": dash} if dash else {}))
    b.path([h(u, same(0, u)) for u in US], color="ink", width=style.VECTOR)
    b.path([h(u, same(0, u)) for u in US if u <= math.pi / 2], color="ink", width=style.CURVE, dash="dashed")
    b.text(h(1.75, 0.72), "two unequal levels", pos="right", size="scriptsize")
    a.caption, b.caption = "above or below", "still the same state"
