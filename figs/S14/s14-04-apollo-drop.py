"""S14, Chapter 4, fig:ffa-apollo-drop. The hammer and the feather of Apollo 15 (1971) at frames 0, 9, 18, 27 and 36
of the film, 30 frames per second (data/S14/apollo15-hammer-feather, from the Apollo Lunar Surface Journal).

A drawing in metres. The release height is 2.9 hammer lengths of 0.39 m (APOLLO_H = 1.131 m), and the fall lasts 36
frames, 1.20 s. The places of the hammer and the feather are worked out from a constant acceleration that fits these
two values, g_M = 2h/t^2 = 1.571 m/s^2: y = h - g_M t^2 / 2. They are not read from the film. The images are spread
to the right so that they do not overlap. The scale on the left counts hammer lengths.
"""

from _s14_04b import APOLLO_G, APOLLO_H, APOLLO_HAMMER, APOLLO_LENGTHS, APOLLO_RATE, fall, feather, hammer

from phb.figlib import figure, style
from phb.figlib import physics as ph

FRAMES = [0, 9, 18, 27, 36]
DX = 0.62
assert abs(APOLLO_H - fall(APOLLO_G, 36 / APOLLO_RATE)) < 1e-12

ALT = ("A drawing of the hammer and the feather side by side at five times of their fall on the Moon, from left to "
       "right: frame 0 at 0 s, frame 9 at 0.30 s, frame 18 at 0.60 s, frame 27 at 0.90 s and frame 36 at 1.20 s. "
       "The pair starts at a height of 1.13 m and is lower at each time, by larger steps, and at frame 36 both lie "
       "on the ground. A scale on the left counts the height in hammer lengths, 0, 1, 2 and 2.9.")


@figure("s14-04-apollo-drop", size=(5.1, 2.5), alt=ALT)
def apollo(c):
    x_end = DX * (len(FRAMES) - 1) + 0.45
    ph.ground(c, -0.22, x_end, y=0.0)
    c.path([(0.0, APOLLO_H), (x_end, APOLLO_H)], color="muted", width=style.CTRL, dash="dashed")
    for i, n in enumerate(FRAMES):
        t = n / APOLLO_RATE
        y = APOLLO_H - fall(APOLLO_G, t)
        x = DX * i + 0.1
        hammer(c, (x, y), s=APOLLO_HAMMER, fill="accent!45")
        feather(c, (x + 0.2, y), s=0.315, angle=88)
        c.text((x + 0.1, -0.2), f"frame {n}", pos="below", gap=1)
        c.label((x + 0.1, -0.35), rf"{t:.2f}\,\mathrm{{s}}", pos="below", gap=1)
    # the scale of hammer lengths
    xs = -0.3
    c.path([(xs, 0.0), (xs, APOLLO_H)], color="ink", width=style.VECTOR)
    for k in (0, 1, 2):
        y = k * APOLLO_HAMMER
        c.path([(xs - 0.04, y), (xs + 0.04, y)], color="ink", width=style.VECTOR)
        c.label((xs - 0.04, y), str(k), pos="left", gap=2, tick=True)
    c.path([(xs - 0.06, APOLLO_H), (xs + 0.06, APOLLO_H)], color="accent", width=style.VECTOR)
    c.label((xs - 0.06, APOLLO_H), f"{APOLLO_LENGTHS:.1f}", pos="left", gap=2, color="accent", tick=True)
    c.text((xs, APOLLO_H + 0.06), "hammer lengths", pos="above", gap=1)
    c.label((x_end, APOLLO_H), r"1.13\,\mathrm{m}", pos="above left", gap=2)
