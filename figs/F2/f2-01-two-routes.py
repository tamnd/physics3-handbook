"""F2, Chapter 1, fig:msr-two-routes. Two routes from a phone to g: a pendulum and a free fall.

(a) The phone hangs on a thread from a pivot and swings with the period T; L is the length from the pivot to the
centre of mass of the phone, and g = 4 pi^2 L / T^2. (b) A ball falls from rest through the height H in the time t,
from the click of the release to the bang of the landing, and g = 2 H / t^2. The program checks the two formulas
on round numbers: L = 0.5 m and T = 1.419 s give g = 9.80 m/s^2, and H = 1.000 m and t = 0.4516 s give 9.81 m/s^2.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

assert round(4 * math.pi ** 2 * 0.5 / 1.419 ** 2, 2) == 9.80
assert round(2 * 1.000 / 0.4516 ** 2, 2) == 9.81

ALT = ("Two panels. (a) A phone hangs from a pivot under a ceiling on a thread and is drawn swinging out to one side, "
       "with a dashed arc for its swing. A dimension labelled L runs from the pivot "
       "to the centre of mass of the phone, "
       "and the period of the swing is labelled T; below, the formula g = 4 pi squared L over T squared. (b) A ball "
       "at the top is released and falls along a dashed vertical line to the floor, where it is drawn again; a "
       "dimension labelled H spans the fall. A phone lies on the floor beside the landing point. The release is "
       "labelled click and the landing bang; below, the formula g = 2 H over t squared.")


def phone(c, centre, angle, w=0.22, h=0.42):
    """A phone as a rounded box rotated by angle (degrees) round its centre."""
    t = math.radians(angle)
    ca, sa = math.cos(t), math.sin(t)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    pts = [(centre[0] + x * ca - y * sa, centre[1] + x * sa + y * ca) for x, y in pts]
    c.polygon(pts, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))


@figure("f2-01-two-routes", size=(FULL, 2.6), panels=2, alt=ALT)
def two_routes(a, b):
    # (a) the pendulum
    pivot = (0.0, 1.9)
    ph.ceiling(a, -0.5, 0.5, pivot[1])
    L, th = 1.3, math.radians(18)
    cm = (pivot[0] + L * math.sin(th), pivot[1] - L * math.cos(th))
    a.segment(pivot, (pivot[0] + (L - 0.21) * math.sin(th), pivot[1] - (L - 0.21) * math.cos(th)), color="ink",
              width=style.VECTOR)
    phone(a, cm, math.degrees(th))
    a.point(cm, color="accent", r=2.0)
    a.helper(pivot, (pivot[0], pivot[1] - L - 0.15))
    arc = [(pivot[0] + (L + 0.32) * math.sin(math.radians(t)), pivot[1] - (L + 0.32) * math.cos(math.radians(t)))
           for t in range(-18, 19, 2)]
    a.path(arc, color="muted", width=style.CTRL, dash="dashed", arrow="<->")
    a.label(arc[3], "T", pos="below left", gap=2.0)
    off = 0.2
    p0 = (pivot[0] + off * math.cos(th), pivot[1] + off * math.sin(th))
    p1 = (cm[0] + off * math.cos(th), cm[1] + off * math.sin(th))
    a.arrow(p0, p1, color="muted", width=style.CTRL, both=True)
    a.label(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), "L", pos="right", gap=2.0)
    a.label((0.0, 0.0), r"g = 4\pi^2 L/T^2", pos="center")
    a.caption = "a pendulum"
    # (b) the free fall
    ph.ground(b, -0.6, 1.15, 0.3)
    top, bot = 1.95, 0.3 + 0.07
    b.circle((0, top), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    b.circle((0, bot), 0.07, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    b.segment((0, top - 0.09), (0, bot + 0.09), color="muted", width=style.CTRL, dash="dashed")
    b.arrow((0, top - 0.25), (0, top - 0.55), color="accent", width=style.VECTOR)
    b.arrow((-0.35, top), (-0.35, 0.3), color="muted", width=style.CTRL, both=True)
    b.label((-0.35, (top + 0.3) / 2), "H", pos="left", gap=2.0)
    b.text((0.12, top), "click", pos="right")
    b.text((0.12, bot + 0.05), "bang", pos="right")
    b.polygon([(0.65, 0.3), (1.05, 0.3), (1.05, 0.36), (0.65, 0.36)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))
    b.text((0.85, 0.36), "phone", pos="above")
    b.label((0.15, 0.0), r"g = 2H/t^2", pos="center")
    b.caption = "a free fall"
