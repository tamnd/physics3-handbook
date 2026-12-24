"""T1, Chapter 14, fig:stt-predict. The Predict of the chapter: two trays of 100 coins.

(a) 50 heads in an order drawn by lot (a shuffle with the generator of _t1_14, seed 7). (b) 100 heads.
"""

from _t1_14 import coin, lot

from phb.figlib import WIDE, figure, style, tint

rnd = lot(7)
ORDER = [True] * 50 + [False] * 50
for i in range(99, 0, -1):
    j = int(rnd() * (i + 1))
    ORDER[i], ORDER[j] = ORDER[j], ORDER[i]
assert sum(ORDER) == 50

ALT = ("Two square trays with ten rows of ten coins each. (a) Half of the coins are filled circles, for heads, and "
       "half are open, for tails, and they lie in no visible order. (b) All 100 circles are filled.")


@figure("t1-14-predict", size=(WIDE, 2.2), panels=2, alt=ALT)
def predict(a, b):
    for c, heads, cap in ((a, ORDER, "50 heads"), (b, [True] * 100, "100 heads")):
        c.rounded_rect(-0.75, -0.75, 9.75, 9.75, 0.4, fill=tint("muted", 0.88), color="ink", width=style.VECTOR)
        for k, h in enumerate(heads):
            coin(c, (k % 10, 9 - k // 10), 0.38, h)
        c.caption = cap
