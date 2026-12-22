"""F2, Chapter 2, fig:ins-spring-lab-setup. The set-up of @lab:ins-spring-period, seen from the front.

The handle of a wall cupboard holds a loop of string, and from it hangs a spring (or a strong rubber band) with a
phone in a closed zip bag at its lower end. A soft cushion lies on the floor under the phone. A double arrow beside
the phone shows the up-and-down motion. The inset is the screen of the app: the vertical acceleration against time,
a sine of about three periods, as the app draws it while the phone bobs. The drawing is a sketch, not to scale.
"""

import math

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

PERIODS = 3

ALT = ("A sketch seen from the front. At the top is the lower part of a wall cupboard, with a bar handle near its "
       "bottom edge. A loop of string around the handle holds a spring, labelled spring or rubber band, that hangs "
       "straight down. At its lower end hangs a phone inside a closed zip bag. Beside the phone a double arrow points "
       "up and down. Below the phone, a soft cushion lies on the floor. Labels on the left name the handle of a "
       "cupboard, the spring or rubber band, the phone in a zip bag, and the soft cushion. On the right, an inset "
       "joined to the phone by two dashed lines shows the screen of the app: a plot of the vertical acceleration a "
       "against the time t, a sine wave of three periods.")


@figure("f2-02-lab-setup", size=(4.8, 2.9), alt=ALT)
def lab_setup(c):
    # the cupboard and its handle
    c.polygon([(-1.0, 3.0), (1.0, 3.0), (1.0, 3.6), (-1.0, 3.6)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.9))
    for x in (-0.3, 0.3):
        c.segment((x, 3.08), (x, 3.18), color="ink", width=style.VECTOR)
    c.rounded_rect(-0.36, 3.15, 0.36, 3.21, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.text((-1.08, 3.18), "handle of a cupboard", pos="left")
    # the loop of string and the spring
    c.path([(0.0, 3.25), (-0.05, 3.16), (0.0, 2.95), (0.05, 3.16)], color="ink", width=style.CTRL, closed=True)
    top, bot = (0.0, 2.95), (0.0, 1.8)
    ph.spring(c, top, bot, coils=9, width=0.2, lead=0.08)
    c.text((-0.2, 2.38), "spring or rubber band", pos="left")
    # the phone in its bag
    c.segment(bot, (0.0, 1.66), color="ink", width=style.CTRL)
    c.circle((0.0, 1.62), 0.04, color="ink", width=style.CTRL)
    c.rounded_rect(-0.42, 0.55, 0.42, 1.68, 0.05, color="muted", width=style.VECTOR, fill=tint("muted", 0.93))
    c.segment((-0.42, 1.54), (0.42, 1.54), color="muted", width=style.VECTOR)
    c.segment((-0.42, 1.5), (0.42, 1.5), color="muted", width=style.CONSTR)
    c.rounded_rect(-0.27, 0.65, 0.27, 1.42, 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    c.rounded_rect(-0.22, 0.74, 0.22, 1.34, 0.02, color="ink", width=style.CONSTR, fill="white")
    c.text((-0.5, 1.1), "phone in a zip bag", pos="left")
    c.arrow((0.62, 0.75), (0.62, 1.45), color="accent", both=True)
    # the cushion on the floor
    c.segment((-1.0, 0.0), (1.0, 0.0), color="ink", width=style.CURVE)
    c.rounded_rect(-0.7, 0.0, 0.7, 0.26, 0.1, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.text((-0.78, 0.13), "soft cushion", pos="left")
    # the inset: the screen of the app
    x0, y0, x1, y1 = 1.35, 0.35, 3.25, 2.75
    c.helper((0.22, 1.34), (x0, y1))
    c.helper((0.22, 0.74), (x0, y0))
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=style.VECTOR)
    c.text(((x0 + x1) / 2, y1 - 0.2), "app screen", pos="center", color="mutedtext")
    f = ph.Frame(c, (0, PERIODS), (-1.25, 1.25), box=(x0 + 0.3, y0 + 0.55, x1 - 0.35, y1 - 0.55))
    f.axes("t", "a", xticks=[], yticks=[], grid=False, xat=0, over=0.12)
    f.curve(lambda t: math.sin(2 * math.pi * t), 0, PERIODS, color="accent")
