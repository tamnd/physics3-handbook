"""S14, Chapter 12, fig:spr-k-example (01-spr-hooke, ex:spr-k). The spring of the example, drawn to scale (S inches for
each metre) beside a ruler: natural length 0.110 m (dashed line), (a) 0.150 m long with 0.200 kg, (b) 0.210 m long with
0.500 kg. Dimension arrows give the two lengths, 15.0 cm and 21.0 cm.
"""

from _s14_12a import KX_L, KX_L0, KX_M, hanger

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert KX_M == (0.200, 0.500) and KX_L == (0.150, 0.210)

ALT = ("Two panels. In each, a spring hangs from a beam beside a ruler in centimetres from 0 to 25, and a dashed line "
       "marks the bottom of the spring with no load. (a) A small stack of masses marked 0.200 kg; a dimension arrow "
       "to the right of the spring is marked 15.0 cm. (b) A larger stack marked 0.500 kg; the spring is longer, and its "
       "dimension arrow is marked 21.0 cm.")

S = 7.0                  # inches of drawing for each metre
TOP = 2.2


@figure("s14-12-k-example", size=(4.6, 2.6), panels=2, share=True, alt=ALT)
def k_example(a, b):
    for p, m, L, n, cap in ((a, KX_M[0], KX_L[0], 2, "light load"), (b, KX_M[1], KX_L[1], 5, "heavy load")):
        p.caption = cap
        ph.ceiling(p, -0.35, 0.55, TOP)
        rx = -0.75
        p.path([(rx, TOP), (rx + 0.16, TOP), (rx + 0.16, TOP - 0.25 * S), (rx, TOP - 0.25 * S)], color="ink",
               width=style.CTRL, closed=True, fill="muted!10")
        for cm in range(0, 26):
            y = TOP - cm / 100 * S
            p.path([(rx + 0.16, y), (rx + 0.16 - (0.08 if cm % 5 == 0 else 0.04), y)], color="ink",
                   width=style.CONSTR)
            if cm % 10 == 0:
                p.label((rx, y), f"{cm}", pos="left", gap=2, size="footnotesize")
        p.text((rx + 0.08, TOP - 0.25 * S), "cm", pos="below", gap=3)
        y0 = TOP - KX_L0 * S
        p.path([(-0.5, y0), (0.28, y0)], color="muted", dash="dashed")
        bot = TOP - L * S
        ph.spring(p, (0.0, TOP), (0.0, bot), coils=8, width=0.16, lead=0.06)
        mid, _ = hanger(p, (0.0, bot), n=n, h=0.045)
        p.text((0.11, mid[1]), f"{m:.3f} kg", pos="right", gap=4)
        ph.dimension(p, (0.36, TOP), (0.36, bot), label=rf"{100 * L:.1f}\,\mathrm{{cm}}")
        p.view(-1.15, 1.1, TOP - 0.27 * S, TOP + 0.1)
