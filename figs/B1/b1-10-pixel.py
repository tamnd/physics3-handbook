"""B1, Chapter 10, fig:col-pixel, Section 5 (three lights make every colour), ex:col-pixel. Six pixels of a phone
screen, much enlarged, in two rows of three. Each pixel holds three stripes, red, green and blue. A lit stripe is
filled, a dark one is drawn as an outline. (a) White: all three lit. (b) Yellow: red and green lit, blue dark. The
pitch is 25.4 mm / 460 = 55 um. Real screens use many shapes of dot; the stripes are the simplest."""

from phb.figlib import figure, tint

ALT = ("Two panels, each with six square pixels in two rows of three. Each pixel holds three upright stripes side "
       "by side. In panel a all the stripes are filled. Under the first pixel of panel a, the stripes are labelled "
       "red, green and blue from left to right. In panel b the left and middle stripes of each pixel are filled "
       "and the right stripe is only an outline. Under panel b a double arrow across one pixel is labelled 55 µm.")

PITCH_UM = 25.4e3 / 460
assert round(PITCH_UM) == 55
XS = (0.12, 0.40, 0.68)
W, H = 0.2, 0.8


def pixels(c, lit):
    for row in (0, 1):
        for col in range(3):
            x0, y0 = col, row
            c.polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], color="muted", width=0.4)
            for k, dx in enumerate(XS):
                pts = [(x0 + dx, y0 + 0.1), (x0 + dx + W, y0 + 0.1), (x0 + dx + W, y0 + 0.1 + H),
                       (x0 + dx, y0 + 0.1 + H)]
                c.polygon(pts, color="ink", width=0.6, fill=tint("accent", 0.35) if lit[k] else None)
    c.view(-0.1, 3.1, -1.25, 2.1)


@figure("b1-10-pixel", size=(5.0, 2.6), panels=2, share=False, alt=ALT)
def pixel(a, b):
    pixels(a, (True, True, True))
    for k, (word, y) in enumerate((("red", -0.2), ("green", -0.55), ("blue", -0.9))):
        x = XS[k] + W / 2
        a.segment((x, 0.08), (x, y), color="ink", width=0.4)
        a.text((x, y), word, pos="below")  # under the end of its leader, clear of the next one
    a.caption = "white"
    pixels(b, (True, True, False))
    b.path([(0, -0.35), (1, -0.35)], color="ink", width=0.6, arrow="<->")
    b.text((0.5, -0.35), "55 µm", pos="below")
    b.caption = "yellow"
