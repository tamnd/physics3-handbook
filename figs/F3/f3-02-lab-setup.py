"""F3, Chapter 2, fig:ser-lab-setup. The pendulum of @lab:ser-big-swing, from the front and from the side.

Drawn in metres. (a) From the front, the plane of the swing: the thread hangs from a pivot between two coins taped to
the edge of a shelf, with a nut at its end, L = 0.90 m from the pivot to the centre of the nut. A protractor behind
the pivot has its zero on the dashed line of the thread at rest; the thread is held at theta0 = 40 degrees, and the
dashed arc is the path of the nut. (b) From the side, at the same scale: the thread at rest, and a phone on a stand
1.0 m in front of the lowest point, at its height, filming at 240 frames per second. The people and the safety zone
are left out.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

L = 0.90                                   # the length of the pendulum (m)
TH = 40.0                                  # the release angle drawn (degrees)
NUT = 0.035                                # the half-width of the nut
PROT = 0.30                                # the radius of the protractor
FLOOR = -1.34                              # the table under the phone
GREY = tint("ink", 0.86)


def down(r, deg):
    """The point at r from the pivot at deg degrees from the downward vertical, counterclockwise."""
    t = math.radians(deg)
    return np.array([r * math.sin(t), -r * math.cos(t)])


def nut(c, p):
    """A hexagonal nut seen along its axis, with its hole."""
    a = np.radians(np.arange(0, 360, 60) + 30)
    c.polygon(np.stack([p[0] + NUT * np.cos(a), p[1] + NUT * np.sin(a)], axis=1), fill=GREY, width=style.VECTOR)
    c.circle(p, 0.45 * NUT, color="ink", width=style.CONSTR, fill="white")


def shelf(c, x0, x1):
    c.polygon([(x0, 0.0), (x1, 0.0), (x1, 0.06), (x0, 0.06)], fill=GREY, width=style.VECTOR)


ALT = ("Two drawings. (a) From the front: a shelf at the top, with two coins taped to its edge that hold a thread at "
       "a pivot. The thread is pulled aside to the angle theta 0, near 40 degrees, from a dashed vertical line, the "
       "thread at rest, and ends at a hexagonal nut; a dashed arc is the path of the nut. A half-round protractor "
       "hangs behind the pivot. The length L is marked from the pivot to the centre of the nut. (b) From the side: "
       "the shelf, the thread hanging straight down to the nut, and to the right, 1 m away at the height of the "
       "nut, a phone on a stand that films the lowest point at 240 frames per second.")


@figure("f3-02-lab-setup", size=(FULL, 2.7), panels=2, ratios=(1.0, 1.15), share=True, alt=ALT)
def setup(a, b):
    o = np.array([0.0, -0.05])                                 # the pivot, at the lower edge of the coins
    shelf(a, -0.55, 0.75)
    a.circle((0.0, 0.0), 0.05, color="ink", width=style.VECTOR, fill=GREY)
    a.text((0.07, 0.06), "coins", pos="above right", size="footnotesize", gap=4)
    a.text((-0.45, 0.06), "shelf", pos="above", size="footnotesize", gap=2)
    # the protractor behind the pivot, zero on the thread at rest
    arc = [o + down(PROT, t) for t in np.linspace(-90, 90, 91)]
    a.region(arc, color="ink", k=0.93, edge="muted", width=style.CONSTR)
    for t in range(-80, 90, 10):
        a.segment(o + down(PROT, t), o + down(PROT - (0.05 if t % 30 == 0 else 0.03), t), color="muted",
                  width=style.CONSTR)
    a.text(o + down(PROT, -55), "protractor", pos="below left", size="footnotesize", gap=3)
    a.path([o, o + down(L + 0.08, 0)], color="muted", width=style.CTRL, dash="dashed")
    a.arc(o, L, 270 - TH - 6, 270 + TH + 6, color="muted", width=style.CTRL, dash="dashed")
    p = o + down(L, TH)
    a.segment(o, p - down(NUT, TH), color="ink", width=style.VECTOR)
    nut(a, p)
    a.point(o, r=1.6)
    a.angle(o, o + down(1, 0), p, label="\\theta_0", r=40)
    ph.dimension(a, o, p, "L", offset=0.13)
    a.text(p, "nut", pos="right", size="footnotesize", gap=6)
    a.caption = "from the front"
    a.view(-0.62, 0.85, FLOOR - 0.02, 0.14)

    # from the side: the swing goes into and out of the page
    shelf(b, -0.35, 0.08)
    b.polygon([(0.08, -0.05), (0.095, -0.05), (0.095, 0.06), (0.08, 0.06)], fill="ink", width=style.CONSTR)
    q = np.array([0.0875, -0.05])
    low = q + down(L, 0)
    b.segment(q, low + (0, NUT), color="ink", width=style.VECTOR)
    b.polygon([low + (-NUT, -NUT * 0.8), low + (NUT, -NUT * 0.8), low + (NUT, NUT * 0.8), low + (-NUT, NUT * 0.8)],
              fill=GREY, width=style.VECTOR)
    ph.ground(b, 0.55, 1.35, FLOOR)
    ph_x = low[0] + 1.0                                         # the lens of the phone
    b.segment((ph_x + 0.06, FLOOR), (ph_x + 0.06, low[1] - 0.04), color="ink", width=1.6)
    b.segment((ph_x + 0.022, low[1] - 0.04), (ph_x + 0.06, low[1] - 0.04), color="ink", width=1.6)
    b.segment((ph_x - 0.05, FLOOR), (ph_x + 0.17, FLOOR), color="ink", width=1.6)
    b.polygon([(ph_x, low[1] - 0.09), (ph_x + 0.022, low[1] - 0.09), (ph_x + 0.022, low[1] + 0.09),
               (ph_x, low[1] + 0.09)], fill=GREY, width=style.VECTOR)
    b.segment((ph_x, low[1] + 0.04), (ph_x - 0.012, low[1] + 0.04), color="ink", width=1.4)
    b.path([low + (NUT + 0.03, 0), (ph_x - 0.03, low[1])], color="muted", width=style.CTRL, dash="dashed")
    ph.dimension(b, low, (ph_x, low[1]), "1\\ \\mathrm{m}", offset=-0.17)
    b.text((ph_x + 0.03, low[1] + 0.09), "phone, 240 fps", pos="above", size="footnotesize", gap=3)
    b.caption = "from the side"
    b.view(-0.38, 1.4, FLOOR - 0.02, 0.14)
