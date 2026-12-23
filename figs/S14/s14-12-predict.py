"""S14, Chapter 12, fig:spr-predict (index.md, the Predict). Two wires of the same metal and the same thickness hang from
one beam, with the same load on each: (a) a short wire of length L, (b) a wire of length 2L. Dimension arrows give the
two lengths. No numbers; the answer is in 02 and 04.
"""

from _s14_12a import hanger

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. In each, a thin wire hangs from a beam with the same stack of slotted masses on a hook at its lower "
       "end, marked same load. (a) A short wire, with a dimension arrow beside it marked L. (b) A wire twice as long, "
       "with a dimension arrow beside it marked 2 L.")

L = 0.75                 # the short wire in the drawing
TOP = 2.0


@figure("s14-12-predict", size=(4.6, 2.4), panels=2, share=True, alt=ALT)
def predict(a, b):
    for p, n, cap, lab in ((a, 1, "short wire", "L"), (b, 2, "twice as long", "2L")):
        p.caption = cap
        ph.ceiling(p, -0.5, 0.5, TOP)
        low = TOP - n * L
        p.path([(0.0, TOP), (0.0, low)], color="ink", width=style.CTRL)
        mid, bot = hanger(p, (0.0, low), n=3)
        p.text((0.1, mid[1]), "same load", pos="right", gap=4)
        ph.dimension(p, (-0.18, low), (-0.18, TOP), label=lab)
        p.view(-0.9, 0.9, -0.05, 2.2)
