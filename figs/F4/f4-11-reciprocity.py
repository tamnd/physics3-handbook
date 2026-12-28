"""F4, Chapter 11, fig:grn-reciprocity. A bag at A read at B gives the same dip as the bag at B read at A.

The cord of _f4_11, the dip drawn ten times deeper. A at 30 cm, B at 60 cm, a bag of 50 g. (a) The bag at A: 18.4 mm at
A and 12.3 mm at B. (b) The bag at B: 24.5 mm at B and 12.3 mm at A (asserted). The two equal dips are accent dots.
"""

from _f4_11 import BAG, L, bag, cord_dip, post

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K, XA, XB = 10, 0.30, 0.60
mm = lambda x, xp: 1e3 * float(cord_dip(x, [(xp, BAG)]))
assert [round(mm(XA, XA), 1), round(mm(XB, XA), 1), round(mm(XB, XB), 1), round(mm(XA, XB), 1)] == \
    [18.4, 12.3, 24.5, 12.3]

ALT = ("(a) A cord between two posts with a bag of 50 grams at the point A, a quarter of the way along: it is 18.4 "
       "millimetres down at A and 12.3 millimetres down at the middle B, marked by a dot. (b) The same bag at B: the "
       "cord is 24.5 millimetres down at B and 12.3 millimetres down at A, marked by a dot, the same as before.")


@figure("f4-11-reciprocity", size=(FULL, 1.5), panels=2, share=True, alt=ALT)
def reciprocity(a, b):
    for c, at, look, cap in ((a, XA, XB, "bag at A"), (b, XB, XA, "bag at B")):
        f = ph.Frame(c, (0, L), (-0.36, 0.04), box=(0, 0, 2.4, 0.8))
        c.path([f(0, 0), f(L, 0)], color="muted", width=style.CONSTR, dash="dashed")
        post(c, f(0, 0), "left")
        post(c, f(L, 0), "right")
        d = K * float(cord_dip(at, [(at, BAG)]))
        c.path([f(0, 0), f(at, -d), f(L, 0)], color="ink", width=style.VECTOR)
        bag(c, f(at, -d))
        side = "left" if at > look else "right"
        c.label(f(at, -d), f"{mm(at, at):.1f}\\,\\mathrm{{mm}}", pos="below " + ("right" if at > look else "left"),
                size="small", gap=6)
        e = K * float(cord_dip(look, [(at, BAG)]))
        c.path([f(look, 0), f(look, -e)], color="muted", width=style.CONSTR, arrow="<->")
        c.point(f(look, -e), color="accent", r=2.0)
        c.label(f(look, -e), f"{mm(look, at):.1f}\\,\\mathrm{{mm}}", pos="below " + side, size="small", gap=4)
        for x, name in ((XA, "A"), (XB, "B")):
            c.label(f(x, 0), name, pos="above", size="small", gap=3)
        c.caption = cap
