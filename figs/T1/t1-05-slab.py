"""T1, Chapter 5, fig:htr-slab. Conduction through a slab in the steady state.

(a) A slab of area A and thickness d, drawn in oblique view, with the heat flow rate Phi that enters the warm face and
leaves the cold one. (b) The temperature against the position: level outside, and a straight line from T_1 to T_2
across the slab. A sketch with no numbers.
"""

from _t1_05 import rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BODY = tint("muted", 0.8)
ALT = ("Two panels. (a) A flat slab seen at an angle. An arrow marked Phi meets its warm face, whose area is A, and an "
       "equal arrow leaves the cold face. The thickness of the slab is d. (b) A graph of the temperature against the "
       "position. It falls along a straight line from T 1 at the warm face to T 2 at the cold face, a distance d "
       "away.")


@figure("t1-05-slab", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def slab(a, b):
    # (a) the front face is the edge of the slab, thickness d; the warm face is seen at the left
    w, h, dx, dy = 0.5, 1.3, 0.55, 0.3
    a.polygon([(0, 0), (-dx, dy), (-dx, dy + h), (0, h)], fill=tint("accent", 0.75), color="ink", width=style.VECTOR)
    a.polygon([(0, 0), (w, 0), (w, h), (0, h)], fill=BODY, color="ink", width=style.VECTOR)
    a.polygon([(0, h), (w, h), (w - dx, h + dy), (-dx, h + dy)], fill=tint("muted", 0.9), color="ink",
              width=style.VECTOR)
    a.label((-dx / 2, h / 2 + dy / 2), "A", pos="center")
    a.arrow((-1.35, 0.55), (-0.62, 0.55), color="accent", width=1.6)
    a.arrow((w + 0.08, 0.55), (w + 0.81, 0.55), color="accent", width=1.6)
    a.label((-1.0, 0.55), r"\Phi", pos="above", gap=4, color="accent")
    a.label((w + 0.42, 0.55), r"\Phi", pos="above", gap=4, color="accent")
    a.label((-1.0, 1.35), "T_1", pos="center")
    a.label((w + 0.42, 1.2), "T_2", pos="center")
    a.brace((w, -0.05), (0, -0.05), "d")
    a.caption = "the slab"

    # (b) the profile
    f = ph.Frame(b, (0, 3), (0, 3), box=(0, 0, 2.2, 1.5))
    x0, x1, t1, t2 = 1.0, 2.0, 2.5, 0.8
    rect(b, *f(x0, 0), *f(x1, 3), fill=BODY, color=None)
    f.axes("x", "T", xticks=[], yticks=[t1, t2], yticklabels=["T_1", "T_2"], grid=False, over=0.15)
    for t, x in ((t1, x0), (t2, x1)):
        b.path([f(0, t), f(x, t)], color="muted", width=style.CTRL, dash="dashed")
    b.path([f(x0, t1), f(x1, t2)], color="accent", width=style.CURVE)
    for p in (f(x0, t1), f(x1, t2)):
        b.point(p, color="accent", r=2.2)
    b.brace(f(x1, -0.1), f(x0, -0.1), "d")
    b.caption = "the temperature"
