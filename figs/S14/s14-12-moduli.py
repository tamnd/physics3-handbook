"""S14, Chapter 12, fig:spr-moduli (sec:spr-materials). Young's modulus of the six materials of the table (MODULI of
_s14_12b: steel 200, copper 110, aluminium 70, bone in tension 16, nylon 5, tendon 1 GPa) as horizontal bars on a log
axis from 0.1 to 1000 GPa; each bar starts at 0.1 GPa. The three metals in the accent, the three materials of the body
and nylon in a lighter tint. The names stand left of the bars.
"""

import math

from _s14_12b import MODULI

from phb.figlib import figure, style
from phb.figlib import physics as ph

NAMES = ["steel", "copper", "aluminium", "bone, pulled", "nylon", "tendon"]
assert [m for m, _ in MODULI][:3] == NAMES[:3]

ALT = ("Six horizontal bars on a log scale of Young's modulus in gigapascals, with marks at 0.1, 1, 10, 100 and 1000. "
       "From the top: steel, about 200; copper, about 110; aluminium, about 70; bone, pulled, about 16; nylon, about 5; "
       "tendon, 1. All bars start at 0.1. The bars of steel, copper and aluminium are darker; the other three are "
       "lighter.")


@figure("s14-12-moduli", size=(3.9, 2.0), aspect="auto", alt=ALT)
def moduli(c):
    f = ph.Frame(c, (-1, 3), (0, 6.4))
    f.axes("E", "", "GPa", "", xticks=[-1, 0, 1, 2, 3], yticks=[],
           xticklabels=["0.1", "1", "10", "100", "1000"], over=(0.15, 0.0))
    for i, (name, (_, e)) in enumerate(zip(NAMES, MODULI)):
        y = 5.6 - i
        h = 0.32
        p0, p1 = f(-1, y - h), f(math.log10(e), y + h)
        fill = "accent" if i < 3 else "accent!35"
        c.path([(p0[0], p0[1]), (p1[0], p0[1]), (p1[0], p1[1]), (p0[0], p1[1])], color="accent", width=style.CTRL,
               closed=True, fill=fill)
        c.text(tuple(f(-1, y)), name, pos="left", gap=5)
