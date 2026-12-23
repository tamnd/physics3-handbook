"""A1, Chapter 9, fig:die-first-pulsar. A schematic of the pulses of CP 1919, the first pulsar (hewish1968).

Hewish, Bell, Pilkington, Scott and Collins found a source that sent a short pulse of radio waves every 1.3373 s.
The figure is a schematic, not their record: the pulses sit exactly one period apart, as in their data, but their
shapes, their heights and the noise are made up. The heights change from pulse to pulse, as those of real pulsars
do. A fixed seed makes the noise the same each time the program runs.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PERIOD = 1.3373                                              # s, hewish1968
T0 = 0.7                                                     # s, the first pulse
HEIGHTS = [0.75, 1.0, 0.45, 0.9, 0.3, 0.95, 0.6, 0.85, 0.5]  # schematic
WIDTH = 0.045                                                # s, schematic

RNG = np.random.default_rng(1919)
T = np.linspace(0, 12, 1201)
SIGNAL = sum(h * np.exp(-0.5 * ((T - T0 - k * PERIOD) / WIDTH) ** 2) for k, h in enumerate(HEIGHTS))
SIGNAL = SIGNAL + 0.025 * RNG.standard_normal(T.size)
assert T0 + (len(HEIGHTS) - 1) * PERIOD < 12

ALT = ("A schematic chart record of a radio signal against time from 0 to 12 seconds. Over a noisy flat line stand "
       "nine narrow spikes of different heights, evenly spaced. A double arrow between two neighbouring spikes is "
       "labelled P = 1.337 s.")


@figure("a1-09-first-pulsar", size=(FULL, 1.5), aspect="auto", alt=ALT)
def first_pulsar(c):
    f = ph.Frame(c, (0, 12), (-0.15, 1.35), box=(0, 0, 9.0, 2.0))
    f.axes(r"t\ (\mathrm{s})", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[], grid=False, over=(0.2, 0.15))
    c.text(f(0, 1.35) + (0, 0.15), "radio signal", pos="right", gap=4)
    f.curve((T, SIGNAL), color="accent", width=0.7)
    a, b = T0 + 3 * PERIOD, T0 + 4 * PERIOD
    c.path([f(a, 1.12), f(b, 1.12)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f((a + b) / 2, 1.12), r"P = 1.337\ \mathrm{s}", pos="above", gap=2)
