"""M1, Chapter 13, fig:accelerometer-model. The model of an accelerometer: a test mass on a spring in a box. The
stretch of the spring is proportional to a - g, the acceleration of the box minus the gravitational field."""

from phb.figlib import FULL, figure, style, tint

from _m1_13 import G, box

ALT = ("Three boxes, each with a small mass that hangs from a spring. Left: the box rests on a table; the spring is "
       "stretched and the reading is 9.8 metres per second squared. Middle: the box falls freely; the spring has its "
       "natural length and the reading is zero. Right: the box speeds up upward at half of g; the spring is stretched "
       "more and the reading is 14.7.")

X0 = 0.55          # the stretch of the spring for a reading of g, in units of the drawing


def spring(c, top, length, n=7, w=0.16):
    pts = [top, (top[0], top[1] - 0.12)]
    body = length - 0.24
    for i in range(n * 2):
        pts.append((top[0] + (w if i % 2 == 0 else -w), top[1] - 0.12 - body * (i + 0.5) / (2 * n)))
    pts += [(top[0], top[1] - length + 0.12), (top[0], top[1] - length)]
    c.path(pts, color="ink", width=style.CTRL)


def meter(c, acc, reading, words, arrow=None):
    """A box whose acceleration is acc (m/s^2, up positive); the spring stretch is (acc + g) / g * X0."""
    stretch = (acc + G) / G * X0 if reading is not None else 0.0
    box(c, 0.0, 0.0, 1.4, 2.6, color="ink", fill=tint("muted", 0.92))
    rest = 0.8
    top = (0.7, 2.6)
    spring(c, top, rest + stretch)
    y = 2.6 - rest - stretch
    c.rounded_rect(0.45, y - 0.36, 0.95, y, 0.05, color="accent", width=style.VECTOR, fill=tint("accent", 0.55))
    c.helper((1.0, 2.6 - rest), (1.35, 2.6 - rest))
    if arrow:
        c.arrow((1.85, 1.3), (1.85, 1.3 + arrow), color="accent", label="\\mathbf{a}", pos="right")
    c.text((0.7, -0.35), words, pos="center", color="mutedtext")


@figure("m1-13-accelerometer-model", size=(FULL, 2.3), panels=3, share=True, alt=ALT)
def model(a, b, c):
    meter(a, 0.0, G, "reads 9.8 m/s$^2$")
    a.rounded_rect(-0.3, -0.12, 1.7, 0.0, 0.02, color="ink", width=style.CTRL, fill=tint("ink", 0.7))
    a.caption = "at rest on a table"
    meter(b, -G, 0.0, "reads 0 m/s$^2$", arrow=-0.9)
    b.caption = "in free fall"
    meter(c, G / 2, 1.5 * G, "reads 14.7 m/s$^2$", arrow=0.45)
    c.caption = "speeding up upward"
    assert abs(1.5 * G - 14.7) < 0.05
