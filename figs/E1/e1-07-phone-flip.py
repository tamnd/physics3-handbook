"""E1, Chapter 7, fig:mag-phone-flip. Why turning the phone over separates Z from the offset.

The phone is drawn from the side, flat, with its screen as a thick line, (a) screen up and (b) screen down. The z axis
of the sensor (ink) comes out of the screen, so it points up in (a) and down in (b). Beside the phone are the parts of
the two fields along the vertical, with lengths in proportion to their sizes: the downward part Z of the field of the
Earth (accent), which points down in both panels, and the z part of the offset (ink), B_0z = -30.0 microtesla, which
is fixed to the phone and points against its z axis, so down in (a) and up in (b). Under each phone is the reading
B_z, the sum along the z axis: B_0z - Z = -54.1 microtesla in (a) and B_0z + Z = -5.9 microtesla in (b). The numbers
are those of fig:mag-lab-circle and ex:mag-lab-analysis (Z = 24.11 microtesla at Hanoi).
"""

from phb.figlib import FULL, figure, style

Z = 24.11
B0Z = -30.0
UP = B0Z - Z
DOWN = B0Z + Z
assert round(UP, 1) == -54.1 and round(DOWN, 1) == -5.9
assert abs((DOWN - UP) / 2 - Z) < 1e-9 and abs((DOWN + UP) / 2 - B0Z) < 1e-9

K = 0.03                       # length of an arrow per microtesla
PW, PT = 0.6, 0.07             # half length and half thickness of the phone
XO, XE = 1.0, 1.55             # where the offset and the field of the Earth are drawn
for s in (1, -1):              # s = 1 screen up, s = -1 screen down
    # the z axis points up for s = 1; the offset points along -z, the Earth's part points down
    assert (s * B0Z > 0) == (s == -1)  # the offset, as a length up the page, is s * B0Z
    reading = s * (-Z) + B0Z  # the part of the Earth's field along z, plus B_0z
    assert abs(reading - (UP if s == 1 else DOWN)) < 1e-9

ALT = ("Two panels, each a phone lying flat seen from the side, with its screen drawn as a thick line. In the first "
       "the screen faces up and the z axis of the sensor points up; in the second the screen faces down and the z "
       "axis points down. Beside each phone are two vertical arrows. The arrow Z of the field of the Earth points "
       "down in both panels. The arrow of the offset is fixed to the phone and points against its z axis: down in "
       "the first panel and up in the second. Under the phones are the readings, B_z = B_0z - Z = -54.1 microtesla "
       "screen up, and B_z = B_0z + Z = -5.9 microtesla screen down.")


def side(c, s, reading):
    c.rounded_rect(-PW, -PT, PW, PT, 0.05, color="ink", width=1.4)
    c.segment((-PW + 0.08, s * PT), (PW - 0.08, s * PT), color="muted", width=3.0)
    c.arrow((0, s * PT), (0, s * 0.72), color="ink", width=1.2, label="z", pos="right")
    o = K * B0Z * s           # the offset along z, as a length up the page
    c.arrow((XO, 0), (XO, o), color="ink", width=style.VECTOR)
    c.text((XO, o / 2), "offset", pos="left", size="small")
    c.arrow((XE, 0), (XE, -K * Z), color="accent", width=style.VECTOR)
    c.label((XE, -K * Z / 2), "Z", pos="right", color="accent")
    c.segment((XO - 0.15, 0), (XE + 0.15, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.label((0.5, -1.25), reading, pos="center")


@figure("e1-07-phone-flip", size=(FULL * 0.9, 2.3), panels=2, share=False, alt=ALT)
def phone_flip(a, b):
    side(a, 1, r"B_z = B_{0z} - Z = -54.1\;\mu\mathrm{T}")
    a.caption = "screen up"
    side(b, -1, r"B_z = B_{0z} + Z = -5.9\;\mu\mathrm{T}")
    b.caption = "screen down"
