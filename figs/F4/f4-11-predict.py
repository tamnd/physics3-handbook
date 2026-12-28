"""F4, Chapter 11, fig:grn-predict. The question of the chapter: a bag at A, the dip read at B, and the other way.

The cord of _f4_11 (L = 1.20 m, FT = 6.0 N, a bag of 50 g), the dip drawn ten times deeper. A at L/4 = 30 cm, B at
L/2 = 60 cm. (a) The bag at A, the dip at B marked by a question. (b) The bag at B, the dip at A marked. The shapes
are those of the text, 18.4 mm and 12.3 mm, and 24.5 mm and 12.3 mm (asserted), with no numbers drawn.
"""

from _f4_11 import BAG, L, bag, cord_dip, post

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K, XA, XB = 10, 0.30, 0.60
mm = lambda x, xp: 1e3 * float(cord_dip(x, [(xp, BAG)]))
assert [round(mm(XA, XA), 1), round(mm(XB, XA), 1), round(mm(XB, XB), 1), round(mm(XA, XB), 1)] == \
    [18.4, 12.3, 24.5, 12.3]

ALT = ("Two copies of a cord stretched between two posts, with the point A a quarter of the way along and the point B "
       "at the middle. (a) A bag hangs at A, and a question mark asks how far the cord is down at B. (b) The bag hangs "
       "at B, and the question mark asks how far the cord is down at A.")


@figure("f4-11-predict", size=(WIDE, 1.3), panels=2, share=True, alt=ALT)
def predict(a, b):
    for c, at, look, cap in ((a, XA, XB, "bag at A"), (b, XB, XA, "bag at B")):
        f = ph.Frame(c, (0, L), (-0.36, 0.04), box=(0, 0, 2.4, 0.8))
        c.path([f(0, 0), f(L, 0)], color="muted", width=style.CONSTR, dash="dashed")
        post(c, f(0, 0), "left")
        post(c, f(L, 0), "right")
        d = K * float(cord_dip(at, [(at, BAG)]))
        c.path([f(0, 0), f(at, -d), f(L, 0)], color="accent", width=style.CURVE)
        bag(c, f(at, -d))
        e = K * float(cord_dip(look, [(at, BAG)]))
        c.path([f(look, 0), f(look, -e)], color="muted", width=style.CONSTR, arrow="<->")
        c.label(f(look, -e / 2), "?", pos="right", size="small", gap=3)
        for x, name in ((XA, "A"), (XB, "B")):
            c.label(f(x, 0), name, pos="above", size="small", gap=3)
        c.caption = cap
