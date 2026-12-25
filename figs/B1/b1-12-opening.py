"""B1, Chapter 12, fig:saf-opening, the opening. NHTSA test 10146: a 2018 Toyota Camry into a rigid wall at
57.09 km/h. (a) Five side views of the car, drawn to scale in metres (length 4.885 m, height 1.445 m, wheelbase
2.825 m): at contact and 20, 40, 60 and 74 ms later. The cabin and the rear move with the measured motion of the
cabin (_b1_12.car): 0.304, 0.550, 0.709 and 0.741 m; the front 1.3 m, the crumple zone, is squeezed by as much against
the wall. The cabin stops at 74 ms. (b) The deceleration of the cabin (the mean of four accelerometers) and of the
chest of the driver dummy, in units of g: the cabin peaks at 41.7 g at 64 ms, the chest at 39.4 g at 80 ms, and the
chest stops at 88 ms."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, car, occupant

T, A, V, X = car()
TO, AO, VO, XO, _ = occupant("driver")
FRAMES = (0.000, 0.020, 0.040, 0.060, 0.074)
SHIFT = [float(X[int(round(t / 0.001))]) for t in FRAMES]
assert [round(s, 3) for s in SHIFT] == [0.0, 0.304, 0.550, 0.709, 0.741]
assert int(np.argmax(V <= 0)) == 74 and round(float(V[74]), 2) == -0.15
assert round(float(A.max()) / G, 1) == 41.7 and round(float(T[np.argmax(A)]), 3) == 0.064
assert round(float(AO.max()) / G, 1) == 39.4 and round(float(TO[np.argmax(AO)]), 4) == 0.0804
assert round(float(TO[int(np.argmax(VO <= 0))]), 4) == 0.088

ALT = ("Two panels. Left: five side views of a car, stacked one above the other, with its front against a wall on "
       "the right. They are labelled 0, 20, 40, 60 and 74 ms. The shaded front part of the car gets shorter from "
       "each view to the next, while the cabin and the rear keep their shape and move toward the wall; in the last "
       "view the front is less than half its first length. Right: a graph of the deceleration in units of g "
       "against the time in milliseconds, from 0 to 120. The cabin curve rises with wiggles to a peak of about "
       "42 at 64 ms and falls to near zero at 90 ms. The chest curve stays near zero until about 20 ms, rises to "
       "about 39 at 80 ms and falls to near zero at 120 ms. The curves are labelled cabin and chest.")

LENGTH, FRONT, AXLE, WB, R = 4.885, 1.3, 0.98, 2.825, 0.33
BODY = [(0.0, 0.28), (0.0, 0.66), (-0.12, 0.78), (-1.2, 0.93), (-2.05, 1.445), (-3.35, 1.445), (-4.2, 1.02),
        (-4.86, 0.98), (-LENGTH, 0.62), (-4.8, 0.28)]
GLASS = [(-1.36, 0.98), (-2.1, 1.37), (-3.3, 1.37), (-4.0, 1.02)]
PITCH = 1.85


def clip(poly, x0):
    """The part of the polygon with x >= x0 (one pass of Sutherland and Hodgman)."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        if p[0] >= x0:
            out.append(p)
        if (p[0] - x0) * (q[0] - x0) < 0:
            s = (x0 - p[0]) / (q[0] - p[0])
            out.append((x0, p[1] + s * (q[1] - p[1])))
    return out


def squeeze(x, s):
    """Where the point x of the car at rest is when the cabin has moved s: the front FRONT metres shrink."""
    if x <= -FRONT:
        return x + s
    return -FRONT + s + (x + FRONT) * (FRONT - s) / FRONT


def frame(c, s, y0, label):
    m = [(squeeze(x, s), y0 + y) for x, y in BODY]
    c.region([(squeeze(x, s), y0 + y) for x, y in clip(BODY, -FRONT)], color="accent", k=0.7)
    c.region([(x + s, y0 + y) for x, y in GLASS], color="muted", k=0.75)
    c.path(m, color="ink", width=0.8, closed=True)
    for xc in (-AXLE, -AXLE - WB):
        c.circle((squeeze(xc, s), y0 + R), R, color="ink", width=0.8, fill="white")
    c.segment((-LENGTH - 0.3, y0), (0.0, y0), color="ink", width=0.5)
    c.text((-LENGTH - 0.35, y0 + 0.6), label, pos="left")


@figure("b1-12-opening", size=(5.3, 3.3), panels=2, cols=2, ratios=(1.0, 1.25), share=False, aspect="equal",
        alt=ALT)
def opening(a, b):
    for k, (t, s) in enumerate(zip(FRAMES, SHIFT)):
        frame(a, s, -k * PITCH, f"{round(t * 1000)} ms")
    ph.wall(a, 0.0, -4 * PITCH - 0.1, 1.7, side="right")
    a.view(-6.3, 0.35, -4 * PITCH - 0.2, 1.75)
    a.caption = "the car every 20 ms"
    f = ph.Frame(b, (0, 120), (-5, 45), box=(0, 0, 5.0, 6.0))
    f.axes("t", r"a/g", "ms", "", xticks=[0, 20, 40, 60, 80, 100, 120], yticks=[0, 10, 20, 30, 40], grid=False)
    j = T <= 0.120
    f.curve((T[j] * 1000, A[j] / G), color="ink", width=0.9)
    j = TO <= 0.120
    f.curve((TO[j] * 1000, AO[j] / G), color="accent", width=1.2)
    b.text(f(47, 36), "cabin", pos="left")
    b.text(f(92, 30), "chest", pos="right", color="accent")
    b.caption = "the deceleration"
