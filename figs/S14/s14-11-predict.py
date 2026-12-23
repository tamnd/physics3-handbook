"""S14, Chapter 11, fig:drg-predict (index.md, the Predict). Paper cupcake cases of the same kind, released together
from the same height above the floor: (a) one case, (b) a stack of four nested cases. Dashed lines on both sides of each
case mark the common height, and the words let go stand above it. No numbers.
"""

from _s14_11a import case

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. In each, a paper cupcake case hangs in the air above the floor, at the same height, and dashed "
       "lines on both sides of it mark this height. The words let go stand above each case. (a) One case. (b) A stack of "
       "four cases, one inside the other, with the same outer shape as one case.")

H = 1.3                  # the height of the bottom of the cases


@figure("s14-11-predict", size=(4.7, 1.7), panels=2, share=True, alt=ALT)
def predict(a, b):
    for p, n, cap in ((a, 1, "one case"), (b, 4, "four cases")):
        p.caption = cap
        ph.ground(p, -0.7, 0.7, 0.0)
        case(p, (0.0, H), n=n)
        for s in (-1, 1):
            p.path([(0.7 * s, H), (0.24 * s, H)], color="muted", dash="dashed")
        p.text((0.0, H + 0.36), "let go", pos="above", gap=2)
        p.view(-0.75, 0.75, -0.1, 1.75)
