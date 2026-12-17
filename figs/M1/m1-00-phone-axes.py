"""M1, front matter, fig:m1-phone-axes. The axes of the sensors of a phone, and what the accelerometer reads.

(a) The axes that phyphox uses on Android and on iOS: x to the right of the screen, y to its top, z out of the
screen. (b) A phone that lies face up on a table reads about +9.8 m/s² on z: the sensor measures the push of the
table per kilogram, not the acceleration. (c) A phone in free fall reads about 0 on every axis.
"""

from phb.figlib import FULL, figure, tint

ALT = ("Three panels. (a) A phone seen from the front, with the x axis to the right, the y axis to the top of the "
       "screen, and the z axis out of the screen, drawn as a dot in a circle. (b) A phone face up on a table, seen "
       "from the side, with an arrow up labelled 9.8 metres per second squared on z. (c) A falling phone, seen from "
       "the side, with the reading 0 on every axis.")


def phone_side(c, x, y, w=2.2, h=0.22):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=0.6,
                   fill=tint("muted", 0.75))
    c.segment((x - w / 2 + 0.15, y + h / 2), (x + w / 2 - 0.15, y + h / 2), color="accent", width=1.2)


@figure("m1-00-phone-axes", size=(FULL, 2.3), panels=3, alt=ALT)
def axes(a, b, c):
    # (a) the phone from the front
    a.rounded_rect(-0.75, -1.4, 0.75, 1.4, 0.18, color="ink", width=0.7, fill=tint("muted", 0.85))
    a.rounded_rect(-0.62, -1.15, 0.62, 1.2, 0.05, color="muted", width=0.4, fill="white")
    a.arrow((0, 0), (1.35, 0), label="x", pos="right", width=0.9)
    a.arrow((0, 0), (0, 1.85), label="y", pos="above", width=0.9)
    a.circle((0, 0), 0.13, color="ink", width=0.7, fill="white")
    a.point((0, 0), color="ink", r=1.2)
    a.label((0.1, -0.1), "z", pos="below right")
    a.text((0, -1.75), "$z$ points out of the screen", size="small")
    a.view(-1.6, 1.8, -2.0, 2.1)
    # (b) at rest on a table
    b.polygon([(-1.6, -0.62), (1.6, -0.62), (1.6, -0.5), (-1.6, -0.5)], fill=tint("muted", 0.6), color=None)
    phone_side(b, 0, -0.39)
    b.arrow((0, -0.25), (0, 1.15), label=r"a_z \approx +9.8\ \mathrm{m/s^2}", pos="right", width=0.9,
            color="accent")
    b.text((0, -1.2), "at rest: the reading is", size="small")
    b.text((0, -1.55), "the push of the table per kg", size="small")
    b.view(-1.8, 1.8, -2.0, 2.1)
    # (c) in free fall
    phone_side(c, 0, 0.6)
    c.arrow((0, 0.4), (0, -0.5), dash="dashed", color="muted", width=0.6, label=r"\mathbf{v}", pos="right")
    c.label((0, 1.15), r"a_x = a_y = a_z \approx 0", pos="above")
    c.text((0, -1.2), "in free fall: no push,", size="small")
    c.text((0, -1.55), "so the reading is zero", size="small")
    c.view(-1.8, 1.8, -2.0, 2.1)
