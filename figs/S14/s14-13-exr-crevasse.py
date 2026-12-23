"""S14, Chapter 13, fig:nla-exr-crevasse (exr:nla-crevasse). Climber A (65 kg) stands on level snow; the rope runs
from A to the edge of a crevasse, over a rounded lip of snow, and down to climber B (75 kg), who hangs in the crevasse
(CV_* of _s14_13c.py). The problem models the lip as a light smooth pulley. A drawing, not to scale, with no forces.
"""

import math

import numpy as np
from _s14_13c import CV_MA, CV_MB

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (CV_MA, CV_MB) == (65.0, 75.0)

ALT = ("A cut through a glacier. On the left, level snow ends at the edge of a deep crevasse with a rounded lip. "
       "Climber A stands on the snow far from the edge. A rope runs from the waist of A, almost level, to the lip, "
       "bends over it and hangs straight down into the crevasse. Climber B hangs from its end, below the lip, with "
       "both hands up on the rope. The far wall of the crevasse is on the right.")

SNOW = 1.2               # the height of the snow
LIP = 0.12               # the radius of the rounded lip
FAR = 0.95               # the far wall of the crevasse
H = 0.6                  # the height of a climber


@figure("s14-13-exr-crevasse", size=(4.6, 2.3), alt=ALT)
def crevasse(c):
    t = np.radians(np.linspace(90, 0, 13))
    lip = [(LIP * np.cos(u), SNOW - LIP + LIP * np.sin(u)) for u in t]
    near = [(-2.3, SNOW), *lip, (0.0, SNOW - 0.3), (0.0, -0.2), (-2.3, -0.2)]
    c.path(near, color="ink", width=style.VECTOR, closed=True, fill="muted!15")
    c.path([(FAR, -0.2), (FAR, SNOW), (FAR + 0.45, SNOW), (FAR + 0.45, -0.2)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!15")
    xa = -1.75
    ph.person(c, (xa, SNOW), h=H, arm=-60.0, lean=-0.04)
    waist = (xa + 0.02, SNOW + 0.48 * H)
    edge = ph.Pulley(np.array([0.0, SNOW - LIP]), LIP + 0.012)
    xb = LIP + 0.012
    hand = (xb, 0.75)
    ph.rope_over(c, edge, waist, hand)
    k = 0.32 * math.sqrt(0.5)          # the reach of an arm at 135 degrees, for each unit of height
    feet = (xb + k * H, hand[1] - (0.73 + k) * H)
    got = ph.person(c, feet, h=H, arm=135.0)
    assert np.hypot(*(np.asarray(got) - hand)) < 1e-9
    c.text((xa, SNOW + 1.08 * H), "A", pos="above", gap=3)
    c.text((feet[0] + 0.13 * H, feet[1] + 0.48 * H), "B", pos="right", gap=4)
    c.view(-2.35, FAR + 0.5, -0.25, SNOW + 0.95)
