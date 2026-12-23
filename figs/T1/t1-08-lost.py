"""T1, Chapter 8, fig:ent-lost. Two uses of 1000 J of heat from a body at 400 K, in a room at 300 K.

(a) Through a bar: 1000/300 - 1000/400 = 0.833 J/K is made. (b) Through a Carnot engine: 750 J reaches the room and
250 J is work, 1000/400 = 750/300, and nothing is made. Asserted: these numbers, and 300 x 0.8333 = 250.
"""

from _t1_08 import GREY, PALE, SOFT, rect

from phb.figlib import WIDE, figure, style, tint

MADE = 1000 / 300 - 1000 / 400
assert round(MADE, 3) == 0.833 and round(300 * MADE) == 250 and 1000 / 400 == 750 / 300 and 1000 - 750 == 250

ALT = ("Two drawings. In each a hot body at 400 kelvins stands above a room at 300 kelvins. (a) A bar joins them, and "
       "1000 joules flow down through it. Beside it stands the entropy made, 0.833 joules per kelvin. (b) A Carnot "
       "engine, a circle C, stands between them. It takes 1000 joules from the hot body, gives 750 joules to the room "
       "and does 250 joules of work, an arrow to the right. The entropy made is 0.")


def bodies(c):
    rect(c, 0, 1.55, 1.5, 1.95, SOFT, width=style.VECTOR)
    c.label((0.75, 1.75), r"400\,\mathrm{K}", pos="center")
    rect(c, 0, 0, 1.5, 0.4, GREY, width=style.VECTOR)
    c.label((0.75, 0.2), r"300\,\mathrm{K}", pos="center")


@figure("t1-08-lost", size=(WIDE, 2.6), panels=2, share=True, alt=ALT)
def lost(a, b):
    bodies(a)
    rect(a, 0.35, 0.4, 0.75, 1.55, tint("muted", 0.85), width=style.CTRL)
    a.arrow((0.55, 1.45), (0.55, 0.5), color="accent", width=style.CURVE)
    a.label((0.8, 1.2), r"1000\,\mathrm{J}", pos="right", gap=2, size="small")
    a.label((0.8, 0.75), r"S_\mathrm{made} = 0.833\,\mathrm{J/K}", pos="right", gap=2, size="small")
    a.caption = "a bar"
    bodies(b)
    b.arrow((0.55, 1.55), (0.55, 1.2), color="accent", width=style.CURVE)
    b.circle((0.55, 0.98), 0.2, color="ink", width=style.VECTOR, fill="white")
    b.text((0.55, 0.98), "C", pos="center")
    b.arrow((0.55, 0.78), (0.55, 0.42), color="accent", width=style.VECTOR)
    b.arrow((0.75, 0.98), (1.35, 0.98), color="ink", width=style.CURVE)
    b.label((0.6, 1.38), r"1000\,\mathrm{J}", pos="right", gap=2, size="small")
    b.label((0.6, 0.58), r"750\,\mathrm{J}", pos="right", gap=2, size="small")
    b.label((1.38, 0.98), r"250\,\mathrm{J}", pos="right", gap=2, size="small")
    b.caption = "a Carnot engine"
