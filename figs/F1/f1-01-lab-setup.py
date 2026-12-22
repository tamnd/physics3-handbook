"""F1, Chapter 1, fig:fer-lab-setup. The kit of lab:fer-water-day: (a) the face of a water meter of a common kind,
with black digits for cubic metres, red digits for litres and a small dial for tenths of a litre; (b) the check of the
meter, with a pot on a kitchen scale under the kitchen tap.

The reading on the face, 1307 cubic metres, 642 litres and 0.4 of a litre, is the first reading of the lab; the mass
on the scale, 2.03 kg, is the simulated check of the lab.
"""

import math

from phb.figlib import FULL, figure, style, tint

DIGITS = "1307642"          # four black digits (cubic metres), three red digits (litres)
TENTHS = 0.4                # the pointer of the small dial: 0.4 of a litre, 0.4 of a turn
assert DIGITS[:4] == "1307" and DIGITS[4:] == "642"

ALT = ("Two panels. Panel a: a round meter face. In a window across its upper half are seven digits in boxes, 1 3 0 7 "
       "in black, marked cubic metres, and 6 4 2 in the accent, marked litres. Below the window is a small round dial "
       "with ten marks and a pointer four marks clockwise from the top, marked tenths of a litre. Panel b: a kitchen tap at the top "
       "right, with a stream of water that falls into a pot. The pot stands on a flat kitchen scale whose display reads "
       "2.03 kg. The words 2 kg of water is 2 L are at the top left.")


@figure("f1-01-lab-setup", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def lab_setup(a, b):
    # (a) the face of the meter, in inches
    a.circle((0, 0), 1.05, color="ink", width=1.0, fill=tint("muted", 0.92))
    w, h, step, y0 = 0.2, 0.28, 0.235, 0.18
    x0 = -step * 3
    for i, d in enumerate(DIGITS):
        x = x0 + step * i
        red = i >= 4
        col = "accent" if red else "ink"
        a.polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h), (x - w / 2, y0 + h)], color=col, width=0.6,
                  fill=tint("accent", 0.85) if red else "white")
        a.label((x, y0 + h / 2), d, pos="center", gap=0, color=col)
    a.text((x0 + step * 1.5, y0 + h + 0.12), "cubic metres", pos="center")
    a.text((x0 + step * 5, y0 + h + 0.12), "litres", pos="center", color="accent")
    dc, dr = (0.0, -0.42), 0.27
    a.circle(dc, dr, color="ink", width=0.6, fill="white")
    for k in range(10):
        t = math.radians(90 - 36 * k)
        a.path([(dc[0] + 0.8 * dr * math.cos(t), dc[1] + 0.8 * dr * math.sin(t)),
                (dc[0] + dr * math.cos(t), dc[1] + dr * math.sin(t))], color="ink", width=0.5)
    t = math.radians(90 - 360 * TENTHS)
    a.arrow(dc, (dc[0] + 0.72 * dr * math.cos(t), dc[1] + 0.72 * dr * math.sin(t)), color="accent", width=0.9)
    a.point(dc, r=1.4)
    a.text((0, -1.22), "tenths of a litre", pos="center")
    a.path([(0, -1.13), (0, -0.42 - dr)], color="muted", width=0.5)
    a.caption = "the meter"
    # (b) the check with the kitchen scale, in inches
    b.rounded_rect(-0.85, 0, 0.85, 0.22, 0.04, color="ink", width=0.8, fill=tint("muted", 0.85))
    b.rounded_rect(-0.3, 0.035, 0.3, 0.185, 0.02, color="ink", width=0.5, fill="white")
    b.text((0, 0.11), "2.03 kg", pos="center")
    b.text((0, -0.12), "kitchen scale", pos="below")
    b.polygon([(-0.55, 0.22), (0.55, 0.22), (0.6, 0.95), (-0.6, 0.95)], color="ink", width=0.8, fill="white")
    b.polygon([(-0.535, 0.24), (0.535, 0.24), (0.57, 0.75), (-0.57, 0.75)], color="accent", width=0.3,
              fill=tint("accent", 0.82))
    b.text((0, 0.5), "pot", pos="center")
    b.path([(1.6, 1.75), (0.25, 1.75), (0.25, 1.5)], color="ink", width=3.0)
    b.path([(0.25, 1.47), (0.25, 0.78)], color="accent", width=1.2)
    b.text((1.0, 1.75), "tap", pos="above")
    b.text((-1.05, 1.75), "2 kg of water is 2 L", pos="right")
    b.caption = "the check"
    b.path([(-1.1, 0), (1.7, 0)], color="ink", width=style.AXIS)
