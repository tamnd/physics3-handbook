"""F3, Chapter 6, fig:dvc-lab-setup. The set-up of lab:dvc-magnet-map, to scale in centimetres.

(a) From above: the squared paper with its lines every 1 cm, the 25 points of the grid of step 2 cm (x = 8 to 16 cm,
y = -4 to 4 cm, dots), the disc magnet of 10 mm by 5 mm on its edge at the origin with its north face to +x, and the
phone (7 cm by 15 cm, light) with the mark of its sensor (accent) over the point (12, 2). The phone lies with its own
x axis along the x of the grid, and its sensor 2 cm below its top edge and 2 cm from its left edge. (b) From the side,
along y: the magnet on the table (solid, layer "table") and on a block 2.0 cm
high (dashed, layer "block"), the phone on the table with its sensor 0.5 cm above the table, at the height of the
centre of the magnet on the table.
"""

from _f3_06 import LAB_H, LAB_XS, LAB_YS

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PHONE_W, PHONE_L, SENS = 7.0, 15.0, 2.0     # cm: the phone, and its sensor from its top edge and its left edge
MAG_D, MAG_T = 1.0, 0.5                     # cm: the disc magnet
assert LAB_H == 2.0 and list(LAB_XS) == [8, 10, 12, 14, 16] and list(LAB_YS) == [-4, -2, 0, 2, 4]


def rect(c, x0, y0, x1, y1, fill=None, **kw):
    """A rectangle with the corners (x0, y0) and (x1, y1)."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, **kw)


ALT = ("Two drawings to scale. (a) Seen from above: squared paper, a small magnet standing on its edge at the left "
       "with its north face to the right, and a grid of 25 dots, five columns and five rows 2 centimetres apart, "
       "from 8 to 16 centimetres to the right of the magnet. The outline of a phone lies over the grid, with a "
       "coloured mark of its sensor on one of the dots. (b) Seen from the side: the table, the phone lying flat on "
       "it with its sensor half a centimetre above the table, and the magnet at the left, drawn solid where it "
       "stands on the table and dashed where it stands on a block 2.0 centimetres high, the block dashed too.")


@figure("f3-06-lab-setup", size=(FULL, 2.9), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def setup(a, b):
    a.view(-2.5, 19.0, -11.8, 6.8)
    for k in range(-2, 20):
        a.segment((k, -11.0), (k, 6.5), color=tint("ink", 0.85), width=style.GRID)
    for k in range(-11, 7):
        a.segment((-2.0, k), (19.0, k), color=tint("ink", 0.85), width=style.GRID)
    sx, sy = 12.0, 2.0
    x0, y1 = sx - SENS, sy + SENS
    a.rounded_rect(x0, y1 - PHONE_L, x0 + PHONE_W, y1, 0.8, color=tint("ink", 0.45), width=style.CURVE)
    for x in LAB_XS:
        for y in LAB_YS:
            a.point((x, y), r=1.5)
    a.point((sx, sy), r=2.6, color="accent")
    a.text((sx + 0.4, sy + 0.4), "sensor", pos="above right", color="accent", size="footnotesize", gap=1)
    a.text((x0 + PHONE_W / 2, y1 - PHONE_L + 0.6), "phone", pos="above", size="footnotesize", gap=1,
           color=tint("ink", 0.3))
    rect(a, -MAG_T / 2, -MAG_D / 2, MAG_T / 2, MAG_D / 2, color="ink", width=style.VECTOR, fill=tint("ink", 0.6))
    a.text((0.0, MAG_D / 2), "magnet", pos="above", size="footnotesize", gap=3)
    a.text((MAG_T / 2, 0.0), "N", pos="right", size="footnotesize", gap=2)
    ph.coord_axes(a, origin=(-1.5, -9.5), length=2.6, labels=("x", "y"))
    ph.dimension(a, (8.0, 5.4), (10.0, 5.4), r"2\,\mathrm{cm}", offset=0.0)
    a.caption = "seen from above"

    b.view(-3.2, 18.0, -1.4, 5.0)
    ph.ground(b, -3.2, 18.0, 0.0)
    rect(b, -1.2, 0.0, 1.2, LAB_H, color="ink", width=style.CTRL, dash="dashed")
    b.text((1.2, LAB_H), "block", pos="above right", size="footnotesize", gap=2)
    rect(b, -MAG_T / 2, 0.0, MAG_T / 2, MAG_D, color="ink", width=style.VECTOR, fill=tint("ink", 0.6))
    rect(b, -MAG_T / 2, LAB_H, MAG_T / 2, LAB_H + MAG_D, color="ink", width=style.CTRL, dash="dashed")
    b.text((0.0, LAB_H + MAG_D), "magnet", pos="above", size="footnotesize", gap=3)
    rect(b, 10.0, 0.0, 10.0 + PHONE_W, 0.8, color=tint("ink", 0.45), width=style.CURVE)
    b.point((12.0, 0.5), r=2.4, color="accent")
    b.text((13.5, 0.8), "phone", pos="above", size="footnotesize", gap=2, color=tint("ink", 0.3))
    ph.dimension(b, (-1.9, 0.0), (-1.9, LAB_H), r"2.0\,\mathrm{cm}", offset=0.0)
    b.caption = "seen from the side"
