"""F2, Chapter 5, fig:bdg-exr-coin (exr:bdg-coin-density). A density measurement, drawn in side view and not to scale.
(a) A stack of ten coins on a kitchen scale. (b) A measuring cylinder with water at the level V_1. (c) The same
cylinder with the coins at the bottom and the water at the higher level V_2. The curved surface of the water is drawn
at each level as a shallow arc. The figure holds no numbers to check; the assert keeps the stack at ten coins.
"""

from phb.figlib import WIDE, figure, style, tint

COINS = 10
assert COINS == 10

ALT = ("Three side-view sketches, captioned the mass, the water and with the coins. (a) A stack of ten thin coins on the pan of a kitchen scale, which has a display on "
       "its front. (b) A tall measuring cylinder with marks on its side, filled with water to a level labelled V_1; "
       "the surface of the water dips in the middle. (c) The same cylinder with the stack of coins lying at the "
       "bottom and the water at a higher level labelled V_2, its surface also dipping in the middle.")


def cylinder(c, level, coins):
    x0, x1, top = 0.3, 0.9, 1.75
    c.polygon([(x0, 0.05), (x1, 0.05), (x1, 0.0), (x0, 0.0)], color="ink", width=style.CTRL, fill="light")
    c.region([(x0, 0.05)] + [(x0 + (x1 - x0) * t / 20, level - 0.05 * (1 - (2 * t / 20 - 1) ** 2))
                             for t in range(21)] + [(x1, 0.05)], color="series1", k=0.75)
    c.path([(x0 + (x1 - x0) * t / 20, level - 0.05 * (1 - (2 * t / 20 - 1) ** 2)) for t in range(21)],
           color="series1", width=style.CTRL)
    c.segment((x0, 0.05), (x0, top), color="ink", width=style.CURVE)
    c.segment((x1, 0.05), (x1, top), color="ink", width=style.CURVE)
    for k in range(1, 8):
        y = 0.05 + 0.2 * k
        c.segment((x0, y), (x0 + (0.12 if k % 2 == 0 else 0.07), y), color="muted", width=style.CTRL)
    if coins:
        for k in range(COINS):
            c.rounded_rect(0.42, 0.05 + 0.035 * k, 0.78, 0.05 + 0.035 * (k + 1), 0.01, color="ink", width=0.4,
                           fill=tint("series2", 0.5))


@figure("f2-05-exr-coin", size=(WIDE, 2.0), panels=3, share=False, alt=ALT)
def exr_coin(a, b, c):
    a.rounded_rect(0.0, 0.0, 1.2, 0.3, 0.04, color="ink", width=style.CURVE, fill="light")
    a.rounded_rect(0.35, 0.07, 0.85, 0.22, 0.02, color="ink", width=style.CTRL, fill="white")
    a.polygon([(0.1, 0.3), (1.1, 0.3), (1.1, 0.36), (0.1, 0.36)], color="ink", width=style.CTRL, fill="muted")
    for k in range(COINS):
        a.rounded_rect(0.4, 0.36 + 0.035 * k, 0.8, 0.36 + 0.035 * (k + 1), 0.01, color="ink", width=0.4,
                       fill=tint("series2", 0.5))
    a.label((0.8, 0.53), r"\text{ten coins}", pos="right", gap=4)
    a.label((0.6, 0.0), r"\text{scale}", pos="below", gap=3)
    a.caption = "the mass"
    cylinder(b, 1.0, False)
    b.label((0.9, 1.0), "V_1", pos="right", gap=4)
    b.caption = "the water"
    cylinder(c, 1.0 + 0.36 * 0.4, True)
    c.label((0.9, 1.0 + 0.36 * 0.4), "V_2", pos="right", gap=4)
    c.caption = "with the coins"
