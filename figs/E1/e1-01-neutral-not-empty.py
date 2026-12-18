"""E1, Chapter 1, fig:chg-neutral-not-empty. A neutral body is full of charge.

Three boxes of the same size, each with 24 plus signs (the nuclei) and a number of minus signs (the electrons):
24 for the neutral body, 27 for the negative body and 21 for the positive body. The signs sit on the cells of a
grid, chosen at random with a fixed seed so that the drawing does not change from one build to the next.
"""

import random

from _e1_01 import sign

from phb.figlib import FULL, figure, style, tint

NPLUS = 24
CASES = [(24, "neutral"), (27, "negative"), (21, "positive")]   # (minus signs, caption)
COLS, ROWS = 9, 6
DX, DY = 0.26, 0.23
HW, HH = COLS * DX / 2 + 0.06, ROWS * DY / 2 + 0.06

assert all(NPLUS + m <= COLS * ROWS for m, _ in CASES)
assert [m - NPLUS for m, _ in CASES] == [0, 3, -3]

ALT = ("Three boxes of the same size, each filled with many plus and minus signs. The first, labelled neutral, has 24 "
       "plus signs and 24 minus signs. The second, labelled negative, has 24 plus signs and 27 minus signs. The third, "
       "labelled positive, has 24 plus signs and 21 minus signs.")


def box(c, nminus, name, seed):
    rnd = random.Random(seed)
    cells = [(-HW + 0.06 + DX * (i + 0.5), -HH + 0.06 + DY * (j + 0.5)) for i in range(COLS) for j in range(ROWS)]
    chosen = rnd.sample(cells, NPLUS + nminus)
    kinds = [+1] * NPLUS + [-1] * nminus
    rnd.shuffle(kinds)
    assert kinds.count(+1) == NPLUS and kinds.count(-1) == nminus
    c.rounded_rect(-HW, -HH, HW, HH, 0.08, color="ink", width=style.CTRL, fill=tint("muted", 0.9))
    for (x, y), s in zip(chosen, kinds):
        sign(c, (x + rnd.uniform(-0.04, 0.04), y + rnd.uniform(-0.03, 0.03)), s)
    c.caption = name


@figure("e1-01-neutral-not-empty", size=(FULL, 1.75), panels=3, alt=ALT)
def neutral(a, b, c):
    for cv, (m, name), seed in zip((a, b, c), CASES, (11, 12, 13)):
        box(cv, m, name, seed)
