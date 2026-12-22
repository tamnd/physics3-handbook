"""B1, Chapter 4, fig:bdy-opening. A drawn thermal picture of a runner just after a run, in the style of an infrared
camera: the warmer a part of the body, the stronger the tint of the accent. It is a drawing with model temperatures,
not a photograph and not a measurement. The trunk and the head are warmest (about 34 °C), the arms and the thighs a
little cooler, the hands, the shins and the feet cooler still, and the air about 22 °C. A scale on the right gives
the temperature of each tint."""

import numpy as np

from phb.figlib import figure
from phb.figlib.tikz import tint

# The scale: model temperatures in °C and the share of white in each tint (more white is cooler).
SCALE = [(22, 0.93), (25, 0.78), (28, 0.6), (31, 0.4), (34, 0.18)]
assert all(a[0] < b[0] and a[1] > b[1] for a, b in zip(SCALE, SCALE[1:]))
K = {t: k for t, k in SCALE}

ALT = ("A drawing of a runner in mid stride in shades of one red colour, like the picture of an infrared camera, on a "
       "very pale background. The trunk and the head have the darkest shade, the upper arms and the thighs a lighter "
       "shade, the forearms and the shins lighter again, and the hands and the feet lightest. On the right a scale of "
       "five shaded boxes is labelled 22, 25, 28, 31 and 34 degrees Celsius from bottom to top.")


def limb(c, p, q, w, k):
    """A limb from p to q of width w (canvas units), as a filled band with round ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    n = np.array([-d[1], d[0]]) * w / 2
    a0 = np.degrees(np.arctan2(n[1], n[0]))
    pts = [p + n, q + n]
    pts += [q + w / 2 * np.array([np.cos(t), np.sin(t)]) for t in np.radians(np.linspace(a0, a0 - 180, 9))]
    pts += [q - n, p - n]
    pts += [p + w / 2 * np.array([np.cos(t), np.sin(t)]) for t in np.radians(np.linspace(a0 + 180, a0, 9))]
    c.path(pts, color=None, closed=True, fill=tint("accent", k))


@figure("b1-04-opening", size=(4.2, 2.6), alt=ALT)
def opening(c):
    c.path([(-1.6, -0.1), (1.6, -0.1), (1.6, 2.1), (-1.6, 2.1)], color="muted", width=0.4, closed=True,
           fill=tint("accent", K[22]))
    hip, neck = np.array([0.0, 0.95]), np.array([0.12, 1.6])
    # back arm and back leg first, then the trunk, then the front limbs
    limb(c, neck + (0, -0.05), (-0.25, 1.25), 0.13, K[31])
    limb(c, (-0.25, 1.25), (-0.12, 0.98), 0.11, K[28])
    c.circle((-0.1, 0.94), 0.06, color=None, fill=tint("accent", K[25]))
    limb(c, hip, (-0.35, 0.55), 0.2, K[31])
    limb(c, (-0.35, 0.55), (-0.75, 0.25), 0.14, K[28])
    limb(c, (-0.75, 0.25), (-0.92, 0.3), 0.09, K[25])
    limb(c, hip, neck, 0.36, K[34])
    c.circle(neck + (0.05, 0.22), 0.15, color=None, fill=tint("accent", K[34]))
    limb(c, neck + (0, -0.05), (0.42, 1.3), 0.13, K[31])
    limb(c, (0.42, 1.3), (0.68, 1.5), 0.11, K[28])
    c.circle((0.72, 1.53), 0.06, color=None, fill=tint("accent", K[25]))
    limb(c, hip, (0.42, 0.62), 0.2, K[31])
    limb(c, (0.42, 0.62), (0.3, 0.12), 0.14, K[28])
    limb(c, (0.3, 0.07), (0.5, 0.03), 0.09, K[25])
    for i, (t, k) in enumerate(SCALE):
        y = 0.15 + 0.36 * i
        c.path([(1.85, y), (2.1, y), (2.1, y + 0.32), (1.85, y + 0.32)], color="muted", width=0.4, closed=True,
               fill=tint("accent", k))
        c.label((2.1, y + 0.16), rf"{t}\ \mathrm{{°C}}", pos="right")
