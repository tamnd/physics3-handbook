"""E1, Chapter 1, fig:chg-triboelectric. A triboelectric series, from the positive end to the negative end.

The order is the common order of textbook series and of the review of Lacks and Shinbrot (refs/lacks2019.yaml):
glass, human hair, nylon, wool, silk, paper, cotton, rubber, polyester, polyethylene, PVC, PTFE. The example beside it:
hair rubbed with a rubber balloon becomes positive, the balloon negative, since hair is higher in the list.
"""

from _e1_01 import NEG, POS, charge

from phb.figlib import WIDE, figure, style, tint

SERIES = ["glass", "human hair", "nylon", "wool", "silk", "paper", "cotton", "rubber", "polyester", "polyethylene",
          "PVC", "PTFE"]
assert SERIES.index("glass") < SERIES.index("silk")          # glass rubbed with silk becomes positive (the text)
assert SERIES.index("human hair") < SERIES.index("rubber")   # hair positive, balloon negative

ALT = ("A vertical ladder of materials. From the top, the positive end: glass, human hair, nylon, wool, silk, paper, "
       "cotton, rubber, polyester, polyethylene, PVC, PTFE at the bottom, the negative end. An example on the right shows "
       "that hair rubbed with a balloon becomes positive and the balloon negative.")

H = 0.42   # the height of one rung


@figure("e1-01-triboelectric", size=(WIDE, 3.3), alt=ALT)
def tribo(c):
    n = len(SERIES)
    for i, name in enumerate(SERIES):
        y = -i * H
        t = i / (n - 1)
        col = POS if t < 0.5 else NEG
        k = 0.65 + 0.3 * (1 - abs(2 * t - 1))
        c.rounded_rect(0, y - H * 0.42, 2.6, y + H * 0.42, 0.08, color=col, width=style.CTRL, fill=tint(col, k))
        c.text((1.3, y), name, size="footnotesize")
    c.arrow((-0.35, -(n - 1) * H), (-0.35, 0.1), color="ink", width=style.VECTOR)
    c.text((-0.35, 0.12), "positive end", pos="above", size="footnotesize", color=POS)
    c.text((-0.35, -(n - 1) * H - 0.1), "negative end", pos="below", size="footnotesize", color=NEG)
    # the example: hair and balloon
    yh, yb = -SERIES.index("human hair") * H, -SERIES.index("rubber") * H
    for y in (yh, yb):
        c.segment((2.65, y), (3.05, y), color="muted", width=style.CONSTR)
    c.segment((3.05, yh), (3.05, yb), color="muted", width=style.CONSTR)
    charge(c, (3.4, yh), 0.17, +1)
    c.text((3.62, yh), "hair becomes positive", pos="right", size="footnotesize")
    charge(c, (3.4, yb), 0.17, -1)
    c.text((3.62, yb), "balloon becomes negative", pos="right", size="footnotesize")
