"""Q1, Chapter 3, fig:bbr-cavity-hole. A cavity with a small hole: a ray that enters is reflected many times from
the inner wall and loses a part of its energy at each reflection, so that little of it comes out again.

The drawing is a circle with a gap. The ray is drawn as a chain of chords; the program checks that every corner of
the chain is on the circle and that the chain does not leave through the gap before its last segment.
"""

import math

from phb.figlib import WIDE, figure, style

R = 1.5
GAP = 9.0                      # half width of the hole, in degrees, centred at 180 degrees
ANG = [172.0, 20.0, 250.0, 95.0, 320.0, 200.0]
assert all(abs(a - 180) > GAP for a in ANG[1:])


def on(a: float, r: float = R) -> tuple[float, float]:
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


ALT = ("A circle with a small gap on its left side is a cavity with a hole. A ray comes in from the left through the"
       " hole and goes from wall to wall inside as a chain of five straight segments, with a dot at each of the four"
       " reflections. The first two segments are thick and red, the third is thin and red, and the last two are thin"
       " and grey. A label says: at each reflection, the wall absorbs a part. A second label at the hole says hole.")


@figure("q1-03-cavity-hole", size=(WIDE, 2.2), alt=ALT)
def cavity_hole(c):
    c.arc((0, 0), R, 180 + GAP, 360 + 180 - GAP, color="ink", width=style.CURVE)
    c.arc((0, 0), R + 0.12, 180 + GAP, 360 + 180 - GAP, color="muted", width=style.CONSTR)
    start = (-R - 1.4, on(ANG[0])[1] + 0.05)
    c.arrow(start, on(ANG[0], R + 0.02), color="accent", width=style.VECTOR)
    pts = [on(a) for a in ANG]
    shades = ["accent", "accent", "accent", "muted", "muted"]
    for i in range(len(pts) - 1):
        c.arrow(pts[i], pts[i + 1], color=shades[i], width=style.VECTOR if i < 2 else style.CTRL)
    for p in pts[1:-1]:
        c.point(p, r=1.4, color="ink")
    c.text(on(180 - GAP, R + 0.1), "hole", pos="above left", size="small")
    c.text((R + 0.25, 0.9), "at each reflection,", pos="right", size="small")
    c.text((R + 0.25, 0.5), "the wall absorbs a part", pos="right", size="small")
