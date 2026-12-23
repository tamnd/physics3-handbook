"""T1, Chapter 11, fig:mxr-lab-setup. The kit of lab:mxr-rubber-band, not to scale.

(a) Part 1 from above: two strips cut from wide bands lie on a table, with the steel sleeve of the first probe
between them, held by two small rubber rings. One end is clamped at the edge of the table; a mark lies at three
times their free length, and a dashed arrow shows the stretch. The cable runs to the Arduino. (b) Part 2 from the
side: a band hangs as a loop from a hook inside a tube of card and holds a bottle of 1.00 kg below the tube. A
hair dryer blows warm air into the bottom of the tube, and the second probe hangs near the band. Drawn with the
pieces of _t1_11. A drawing, with the stretch of three times the only number: asserted.
"""

from _t1_11 import METAL, RUBBER, bottle, dryer, hook, loop, rect, warm_air

from phb.figlib import FULL, figure, style, tint

X0, FREE = 0.1, 2.2              # the clamped end and the free length of the strips
MARK = X0 + 3 * FREE
assert abs(MARK - X0 - 3 * FREE) < 1e-12 and abs((MARK - X0) / FREE - 3) < 1e-12
TABLE = tint("muted", 0.88)
CARD = tint("series2", 0.85)

ALT = ("Two drawings, not to scale. (a) A table seen from above. At its left edge a clamp holds the ends of two "
       "strips of rubber, one on the other. A small steel probe lies between them at their middle, held by two "
       "small rubber rings, and its cable runs to an Arduino. Far to the right a mark on the table lies at three "
       "times the free length of the strips, and a dashed arrow runs from their end to the mark. (b) From the "
       "side: a beam with a hook, and a loop of rubber band hanging from the hook inside a tube of card. A "
       "bottle of 1.00 kilogram hangs from the loop below the tube. A hair dryer on the left blows wavy arrows "
       "of warm air into the bottom of the tube. A second probe hangs inside the tube near the band, and its "
       "cable leaves at the top.")


@figure("t1-11-lab-setup", size=(FULL, 2.5), panels=2, ratios=(2.1, 1.2), share=False, alt=ALT)
def lab_setup(a, b):
    rect(a, 0.0, -0.7, 7.3, 1.1, fill=TABLE, width=style.CTRL)
    rect(a, X0, 0.43, X0 + FREE, 0.51, fill=RUBBER, width=style.CTRL)
    rect(a, X0, 0.53, X0 + FREE, 0.61, fill=RUBBER, width=style.CTRL)
    rect(a, 1.0, 0.49, 1.45, 0.55, fill=METAL, width=style.CTRL)
    for x in (0.85, 1.6):
        rect(a, x - 0.03, 0.38, x + 0.03, 0.66, fill="series2", color="series2", width=style.CTRL)
    rect(a, -0.15, 0.3, 0.4, 0.75, fill=METAL, width=style.VECTOR)
    a.path([(1.22, 0.49), (1.22, -0.3), (2.7, -0.3)], color="ink", width=style.CTRL)
    a.rounded_rect(2.7, -0.55, 3.8, -0.05, 0.04, fill="white", color="ink", width=style.VECTOR)
    a.text((3.25, -0.3), "Arduino", pos="center")
    a.path([(X0 + FREE + 0.1, 0.52), (MARK - 0.1, 0.52)], color="series5", width=style.VECTOR, dash="dashed",
           arrow="->")
    a.path([(MARK, 0.3), (MARK, 0.75)], color="series5", width=1.6)
    a.label((MARK, 0.75), r"3\times", pos="above", gap=2)
    a.text((0.12, 0.3), "clamp", pos="below", gap=2)
    a.text((1.22, 0.66), "probe", pos="above", gap=3)
    a.text((4.5, 0.52), "stretch", pos="above", gap=3)
    a.caption = "part 1"
    rect(b, -0.38, 1.0, 0.38, 3.0, fill=CARD, color=CARD, width=style.CTRL)
    top = hook(b, 0.0, 3.25, w=1.1)
    neck = (0.0, 0.75)
    loop(b, top, neck)
    bottle(b, 0.0, neck[1], w=0.5, h=0.9, up=False)
    b.label((0.3, 0.1), r"1.00\,\mathrm{kg}", pos="right", gap=2)
    for x in (-0.38, 0.38):
        b.path([(x, 1.0), (x, 3.0)], color="ink", width=style.VECTOR)
    rect(b, 0.17, 1.95, 0.25, 2.25, fill=METAL, width=style.CTRL)
    b.path([(0.21, 2.25), (0.21, 2.65), (0.75, 2.65)], color="ink", width=style.CTRL)
    mouth = dryer(b, -1.25, 0.55, s=0.9)
    warm_air(b, (mouth[0] + 0.05, mouth[1] + 0.05), (-0.1, 1.35), n=2)
    b.text((-1.25, 0.15), "hair dryer", pos="below", gap=2)
    b.text((0.38, 1.4), "card tube", pos="right", gap=3)
    b.text((0.75, 2.65), "probe", pos="right", gap=2)
    b.caption = "part 2"
