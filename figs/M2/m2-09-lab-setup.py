"""M2, Chapter 9, fig:fou-lab-setup. The set-up of lab:fou-voice-spectrum, to scale, in metres. (a) From the side: a
stack of three books 12 cm high on a table, the phone lying on top with its microphone at the end nearer the reader,
and the mouth of the reader 20 cm from the microphone at the same height. (b) The string of a guitar, L = 0.65 m from
the nut to the bridge, plucked at d = L/4 from the bridge, the point that the simulated readings use (0.245 L). The
grey curve is the shape of the harmonic 4, with its nodes at L/4, L/2 and 3L/4: the pluck sits on one of them. The
displacement is drawn 4 times larger than the length scale."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("(a) A side view of a table with a stack of three books on it. A phone lies flat on top of the books, its "
       "microphone at the left end. To the left, a circle for the head, with the mouth at the height of the phone "
       "and 20 centimetres from the microphone. Three short arcs between the mouth and the phone stand for the "
       "sound. (b) A guitar string 65 centimetres long from the nut at the left to the bridge at the right, pulled "
       "aside at one quarter of its length from the bridge, so that it forms two straight pieces. A thin grey wave "
       "with four loops shows the harmonic 4; one of its nodes is at the pluck point.")

L = 0.65
D = L / 4
H = 0.035  # the displacement of the pluck as drawn


@figure("m2-09-lab-setup", size=(FULL, 2.2), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def lab_setup(a, b):
    # (a) the table, three books, the phone and the head
    a.path([(-0.24, 0), (0.40, 0), (0.40, -0.02), (-0.24, -0.02)], color="ink", width=style.CTRL, closed=True,
           fill=tint("muted", 0.75))
    y = 0.0
    for x0, x1 in ((0.10, 0.36), (0.11, 0.35), (0.105, 0.37)):
        a.path([(x0, y), (x1, y), (x1, y + 0.04), (x0, y + 0.04)], color="ink", width=style.CTRL, closed=True,
               fill=tint("muted", 0.85))
        y += 0.04
    mic = (0.12, y + 0.005)
    a.path([(0.12, y), (0.27, y), (0.27, y + 0.009), (0.12, y + 0.009)], color="ink", width=style.CTRL, closed=True,
           fill=tint("muted", 0.35))
    a.circle(mic, 0.003, color="ink", width=style.CTRL, fill="ink")
    mouth = (mic[0] - 0.20, mic[1])
    cx, cy = mouth[0] - 0.06, mouth[1] + 0.035
    a.circle((cx, cy), float(np.hypot(0.06, 0.035)), color="ink", width=style.CTRL)
    a.point(mouth, color="ink", r=1.4)
    a.text((cx, cy), "head", pos="center", size="small")
    for k in range(3):
        rr = 0.03 + 0.03 * k
        t = np.linspace(-0.45, 0.45, 40)
        a.path(np.stack([mouth[0] + rr * np.cos(t), mouth[1] + rr * np.sin(t)], axis=1), color="accent",
               width=style.CONSTR)
    ph.dimension(a, (mouth[0], mouth[1] + 0.07), (mic[0], mic[1] + 0.07), label="20\\ \\mathrm{cm}")
    a.text((0.195, y + 0.009), "phone", pos="above", size="small", gap=2)
    a.text((0.235, 0.06), "books", pos="center", size="small")
    a.text((0.0, -0.02), "table", pos="below", size="small", gap=2)
    a.caption = "the phone"
    # (b) the string from the nut (x = 0) to the bridge (x = L), plucked at L - D
    xs = np.linspace(0, L, 400)
    b.path(np.stack([xs, 0.6 * H * np.sin(4 * np.pi * xs / L)], axis=1), color="muted", width=style.CTRL)
    xp = L - D
    b.path([(0, 0), (xp, H), (L, 0)], color="ink", width=style.CURVE)
    b.segment((0, 0), (L, 0), color="light", width=style.GRID)
    for x0 in (0.0, L):
        b.path([(x0, 0), (x0 - 0.012, -0.02), (x0 + 0.012, -0.02)], color="ink", width=style.CTRL, closed=True,
               fill=tint("muted", 0.55))
    for j in (1, 2, 3):
        b.circle((j * L / 4, 0), 0.004, color="ink", width=style.CTRL, fill="white")
    b.point((xp, H), color="accent", r=1.8)
    b.text((-0.012, -0.01), "nut", pos="left", size="small", gap=2)
    b.text((L + 0.012, -0.01), "bridge", pos="right", size="small", gap=2)
    b.text((xp, H), "pluck", pos="above", size="small", gap=3)
    # both drawn from the bridge to the left, so that the labels go below the arrows, clear of the grey wave
    ph.dimension(b, (L, -0.05), (0, -0.05), label="L = 65\\ \\mathrm{cm}")
    ph.dimension(b, (L, -0.12), (xp, -0.12), label="d = L/4")
    b.caption = "the string"
