"""F2, Chapter 8, fig:cmb-exr-scales (exr:cmb-scales). One parcel weighed on two kitchen scales, side by side
(_f2_08). Each scale is a low box with a display and a flat pan; the parcel, a box tied with string, sits on the pan.
The displays read SC_X, 1.254 kg and 1.262 kg. The asserts check the readings of the caption.
"""

from _f2_08 import SC_X

from phb.figlib import WIDE, figure, style, tint

assert SC_X == [1.254, 1.262]

ALT = ("Two kitchen scales side by side, labelled 1 and 2 below. Each is a low box with a display window in its "
       "front and a flat pan on top, and on each pan sits the same parcel, a box tied with a cross of string. The "
       "display of the first reads 1.254 kg and that of the second 1.262 kg.")


def scale(c, x0, reading, name):
    w = 1.8
    c.polygon([(x0, 0), (x0 + w, 0), (x0 + w, 0.55), (x0, 0.55)], color="ink", width=style.VECTOR, fill="light")
    c.rounded_rect(x0 + 0.35, 0.12, x0 + w - 0.35, 0.43, 0.04, color="ink", width=style.CTRL, fill="white")
    c.label((x0 + w / 2, 0.275), rf"{reading:.3f}\ \mathrm{{kg}}", pos="center")
    c.polygon([(x0 + 0.1, 0.55), (x0 + w - 0.1, 0.55), (x0 + w - 0.1, 0.62), (x0 + 0.1, 0.62)], color="ink",
              width=style.VECTOR, fill="muted")
    px0, px1, py0, py1 = x0 + 0.4, x0 + w - 0.4, 0.62, 1.32       # the parcel
    c.polygon([(px0, py0), (px1, py0), (px1, py1), (px0, py1)], color="ink", width=style.VECTOR,
              fill=tint("accent", 0.75))
    c.segment(((px0 + px1) / 2, py0), ((px0 + px1) / 2, py1), color="ink", width=style.CTRL)
    c.segment((px0, (py0 + py1) / 2), (px1, (py0 + py1) / 2), color="ink", width=style.CTRL)
    c.label((x0 + w / 2, 0), name, pos="below", gap=3)


@figure("f2-08-exr-scales", size=(WIDE, 1.7), alt=ALT)
def exr_scales(c):
    scale(c, 0.0, SC_X[0], "1")
    scale(c, 2.4, SC_X[1], "2")
