"""E2, Chapter 3, fig:dio-core. Two transformer cores at the same scale, in centimetres.

(a) A core of iron sheets of the E and I shape for 230 V at 50 Hz, as in E1 (ex:far-transformer): the centre leg 2.0
cm by 2.0 cm, so 4.0 cm^2, with 2160 turns on the primary; the outline 6 cm by 5 cm. (b) A ferrite core of the shape
E16 for a charger at 100 kHz: two halves of 16 mm by 8.2 mm, the centre leg 4.7 mm wide and 4.7 mm deep, so about
0.2 cm^2, with about 130 turns. The turns times the area, 8600 cm^2 against 26 cm^2, differ by 330, the factor by
which f B_0 grows.
"""

from phb.figlib import FILL, FULL, figure, tint

assert abs(1e5 * 0.2 / (50 * 1.2) - 333) < 1 and abs(2160 * 4.0 / 333 - 26) < 0.5 and abs(0.47 * 0.47 - 0.22) < 0.01

ALT = ("Two transformer cores drawn at the same scale, each a frame of core material with two windows filled with "
       "copper winding round the centre leg. The first, of iron sheets for 50 hertz, is 6 centimetres wide and 5 "
       "high, with a centre leg of 4.0 square centimetres and 2160 turns. The second, of ferrite for 100 kilohertz, "
       "is only 1.6 centimetres wide and about as high, with a centre leg of 0.2 square centimetres and 130 turns. "
       "A bar of 1 centimetre is drawn beside each.")


def core(c, outer, windows, joint, color: str):
    """A core: the outline (x0, y0, x1, y1), the windows (each x0, y0, x1, y1) filled with copper, and the joint of
    the two halves at the height `joint`."""
    x0, y0, x1, y1 = outer
    box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    c.path(box, color=None, closed=True, fill=tint(color, 0.75), layer=FILL)
    for a, b, p, q in windows:
        win = [(a, b), (p, b), (p, q), (a, q)]
        c.path(win, color="ink", width=0.9, closed=True, fill="white")
        m = 0.06 * (p - a)
        cu = [(a + m, b + m), (p - m, b + m), (p - m, q - m), (a + m, q - m)]
        c.path(cu, color="accent", width=0.5, closed=True, fill=tint("accent", 0.6))
    c.path(box, color="ink", width=0.9, closed=True)
    xs = [x0] + [v for w in windows for v in (w[0], w[2])] + [x1]
    for k in range(0, len(xs), 2):
        c.path([(xs[k], joint), (xs[k + 1], joint)], color="ink", width=0.5)


def scale_bar(c, x: float, y: float):
    c.path([(x, y), (x + 1.0, y)], color="ink", width=1.4)
    for e in (x, x + 1.0):
        c.path([(e, y - 0.08), (e, y + 0.08)], color="ink", width=0.6)
    c.label((x + 0.5, y), r"1\ \mathrm{cm}", pos="below", size="footnotesize")


@figure("e2-03-core", size=(FULL, 2.3), panels=2, share=True, ratios=(2.5, 1.0), alt=ALT)
def cores(a, b):
    core(a, (0, 0, 6, 5), [(1, 1, 2, 4), (4, 1, 5, 4)], 1.0, "muted")
    a.text((3, 5), "iron sheets, 50 Hz", pos="above", size="footnotesize")
    a.label((3, 0), r"4.0\ \mathrm{cm^2}", pos="below", size="footnotesize")
    a.text((3, -0.45), "2160 turns", pos="below", size="footnotesize")
    scale_bar(a, 6.4, 0.3)
    a.caption = "a mains transformer"
    w, h = 1.6, 1.64
    core(b, (0, 0, w, h), [(0.235, 0.23, 0.565, 1.41), (1.035, 0.23, 1.365, 1.41)], h / 2, "ink")
    b.text((w / 2, h), "ferrite, 100 kHz", pos="above", size="footnotesize")
    b.label((w / 2, 0), r"0.2\ \mathrm{cm^2}", pos="below", size="footnotesize")
    b.text((w / 2, -0.45), "130 turns", pos="below", size="footnotesize")
    scale_bar(b, w + 0.3, 0.3)
    b.caption = "a charger transformer"
