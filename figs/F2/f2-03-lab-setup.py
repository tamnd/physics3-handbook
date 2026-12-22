"""F2, Chapter 3, fig:rep-lab-setup. The set-up of lab:rep-pendulum-timing, as a sketch not to scale.

A phone in a zip bag hangs from a hook on a thread about 0.8 m long and swings in a plane (the phone drawn at the
lowest point and, faintly, at one end of the swing, with a dashed arc). A strip of tape on the floor below the hook
marks the lowest point. On the right, the reader's stopwatch in a hand, and an inset of the screen of the app: the
angular velocity of the phone against time, a sine.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

L = 1.7                                   # the length of the thread in the drawing
HOOK = np.array([1.35, 2.2])
SWING = math.radians(16)                  # the end of the swing in the drawing (exaggerated)

ALT = ("A sketch. A hook at the top holds a thread that hangs down to a phone inside a zip bag; a fainter copy of "
       "the phone at one end of a dashed arc shows the swing. A label beside the thread reads about 0.8 m. On the "
       "floor below the hook lies a strip of tape. On the right, a hand holds a round stopwatch, and an inset shows "
       "the screen of the app: a wavy curve of the angular velocity against time.")


def phone(c, centre, angle, faint=False):
    u = np.array([math.sin(angle), -math.cos(angle)])          # along the thread, downwards
    v = np.array([math.cos(angle), math.sin(angle)])
    col = "muted" if faint else "ink"

    def box(hw, hh):
        return [centre + s * hw * v + t * hh * u for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.polygon(box(0.2, 0.32), color=col, width=style.CTRL, fill=tint("muted", 0.95), dash="dashed")
    c.polygon(box(0.14, 0.26), color=col, width=style.VECTOR, fill=tint("muted", 0.8 if not faint else 0.93))


@figure("f2-03-lab-setup", size=(FULL * 0.9, 2.4), alt=ALT)
def setup(c):
    c.segment((0.6, 2.4), (2.0, 2.4), color="ink", width=style.VECTOR)              # the beam
    c.segment((1.3, 2.4), (1.3, 2.25), color="ink", width=style.VECTOR)
    c.arc((1.35, 2.25), 0.05, 180, 360, color="ink", width=style.VECTOR)
    low = HOOK + np.array([0, -L])
    end = HOOK + L * np.array([math.sin(SWING), -math.cos(SWING)])
    c.segment(HOOK, low + (0, 0.32), color="ink", width=style.CTRL)
    c.segment(HOOK, end - 0.32 * np.array([math.sin(SWING), -math.cos(SWING)]), color="muted", width=style.CONSTR)
    phone(c, end, SWING, faint=True)
    phone(c, low, 0.0)
    th = np.linspace(-SWING, SWING, 40)
    c.path([HOOK + (L + 0.42) * np.array([math.sin(t), -math.cos(t)]) for t in th], color="muted",
           width=style.CONSTR, dash="dashed")
    c.segment((0.2, 0.0), (2.6, 0.0), color="ink", width=style.VECTOR)              # the floor
    c.polygon([(1.15, 0.0), (1.45, 0.0), (1.45, 0.05), (1.15, 0.05)], color="accent", width=style.CTRL,
              fill=tint("accent", 0.6))
    c.label((1.3, 0.0), r"\text{tape}", pos="below", gap=3)
    c.label(HOOK + (-0.08, -0.7), r"\text{thread, about } 0.8\ \mathrm{m}", pos="left", gap=3)
    c.label(low + (-0.22, 0), r"\text{phone in a zip bag}", pos="left", gap=3)
    c.label(HOOK + (0.1, 0.1), r"\text{hook}", pos="right", gap=3)
    # the stopwatch in a hand
    w = np.array([3.4, 0.9])
    c.rounded_rect(w[0] - 0.3, w[1] - 0.55, w[0] + 0.3, w[1] - 0.1, 0.12, color="ink", width=style.CTRL,
                   fill=tint("muted", 0.8))
    c.circle(w, 0.28, color="ink", width=style.VECTOR, fill=tint("muted", 0.97))
    c.rounded_rect(w[0] - 0.05, w[1] + 0.28, w[0] + 0.05, w[1] + 0.36, 0.02, color="ink", width=style.CTRL)
    c.rounded_rect(w[0] + 0.12, w[1] + 0.3, w[0] + 0.32, w[1] + 0.42, 0.05, color="ink", width=style.CTRL,
                   fill=tint("muted", 0.8))                                       # the thumb on the button
    c.label(w + (0, -0.55), r"\text{stopwatch}", pos="below", gap=3)
    # the inset: the screen of the app
    x0, y0, x1, y1 = 2.9, 1.5, 4.7, 2.45
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=style.VECTOR, fill=tint("muted", 0.97))
    c.segment((x0 + 0.15, (y0 + y1) / 2), (x1 - 0.1, (y0 + y1) / 2), color="ink", width=style.AXIS, arrow="->")
    c.segment((x0 + 0.15, y0 + 0.1), (x0 + 0.15, y1 - 0.08), color="ink", width=style.AXIS, arrow="->")
    ts = np.linspace(0, 1, 200)
    c.path([(x0 + 0.15 + t * (x1 - x0 - 0.35), (y0 + y1) / 2 + 0.3 * math.sin(2 * math.pi * 3.2 * t))
            for t in ts], color="accent", width=style.CURVE)
    c.label((x1 - 0.1, (y0 + y1) / 2), "t", pos="below left", gap=2)
    c.label((x0 + 0.15, y1 - 0.08), r"\omega", pos="right", gap=3)
    c.label(((x0 + x1) / 2, y1), r"\text{the app}", pos="above", gap=3)
