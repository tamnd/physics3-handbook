"""E1, Chapter 9, fig:mmt-lab-setup. (a) The set-up of lab:mmt-magnet-moment seen from above: a phone flat on a
table, its magnetic sensor (the place varies from phone to phone; the lab finds it first), a ruler along the line
through the sensor, and a disc magnet standing on its edge on the ruler, with its axis along the ruler, at the distance
z from its centre to the sensor. Not to scale. (b) The prediction B = mu_0 m/(2 pi z^3) for m = 0.40 A m^2, on log-log
axes, from z = 5 cm (640 uT) to 20 cm (10 uT) (asserts). The band below 50 uT marks the size of the field of the
Earth."""

import math

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style, tint

MU0 = 1.25663706127e-6
M = 0.40


def b_ut(z):
    return MU0 * M / (2 * math.pi * z**3) * 1e6


assert abs(b_ut(0.05) - 640) < 1 and abs(b_ut(0.20) - 10) < 0.1

ALT = ("(a) Seen from above: a phone lies flat, with a small square that marks its magnetic sensor near the top. "
       "A ruler runs from the sensor to the right, and a disc magnet stands on its edge on the ruler with its "
       "axis along the ruler. The distance z runs from the centre of the magnet to the sensor. (b) Log-log axes "
       "of the field against the distance from 5 to 20 centimetres: a straight line of slope minus 3, from 640 "
       "microtesla to 10 microtesla, above a band below 50 microtesla marked as the field of the Earth.")


@figure("e1-09-lab-setup", size=(FULL, 2.3), panels=2, alt=ALT)
def lab_setup(a, b):
    c = a
    c.view(-0.4, 3.6, -1.6, 1.3)
    c.rounded_rect(0, -1.4, 1.1, 1.0, 0.15, color="ink", width=style.CTRL, fill=tint("muted", 0.85))
    sx, sy = 0.75, 0.6
    c.polygon([(sx - 0.07, sy - 0.07), (sx + 0.07, sy - 0.07), (sx + 0.07, sy + 0.07), (sx - 0.07, sy + 0.07)],
              fill="ink", color="ink", width=style.GRID)
    c.text((sx, sy + 0.12), "sensor", pos="above")
    c.text((0.55, -0.45), "phone", pos="center", color="mutedtext")
    # the ruler
    c.polygon([(sx, sy - 0.12), (3.4, sy - 0.12), (3.4, sy - 0.32), (sx, sy - 0.32)], fill=tint("accent", 0.9),
              color="ink", width=style.GRID)
    for i in range(0, 27):
        x = sx + 0.1 * i
        c.segment((x, sy - 0.12), (x, sy - 0.12 - (0.08 if i % 5 else 0.14)), color="ink", width=style.GRID)
    c.text((3.0, sy - 0.35), "ruler", pos="below", color="mutedtext")
    # the disc magnet on its edge: seen from above, a narrow rectangle across the ruler
    mx = 2.3
    c.polygon([(mx - 0.09, sy - 0.3), (mx + 0.09, sy - 0.3), (mx + 0.09, sy + 0.1), (mx - 0.09, sy + 0.1)],
              fill=tint("accent", 0.45), color="ink", width=style.CTRL)
    c.text((mx, sy + 0.1), "magnet", pos="above")
    c.arrow((mx + 0.12, sy + 0.02), (mx + 0.45, sy + 0.02), color="accent", width=style.VECTOR)
    c.label((mx + 0.45, sy + 0.02), r"\mathbf{m}", pos="above right", color="accent")
    y = -0.25
    c.arrow((sx, y), (mx, y), color="ink", width=style.CTRL, both=True)
    c.segment((sx, sy - 0.07), (sx, y - 0.05), color="muted", width=style.GRID, dash="dashed")
    c.segment((mx, sy - 0.3), (mx, y - 0.05), color="muted", width=style.GRID, dash="dashed")
    c.label(((sx + mx) / 2, y), "z", pos="below")
    c.caption = "the set-up"

    # log-log: x = log10(z/cm), y = log10(B/uT)
    f = Frame(b, (math.log10(4), math.log10(25)), (0.5, 3.2), (0, 0, 2.4, 1.65))
    zs = (5, 10, 20)
    bs = (10, 100, 1000)
    f.axes(r"z\ (\mathrm{cm})", r"B\ (\mu\mathrm{T})", xticks=[math.log10(z) for z in zs],
           yticks=[math.log10(v) for v in bs], xticklabels=[str(z) for z in zs], yticklabels=[str(v) for v in bs])
    lo = 0.5
    hi = math.log10(50)
    b.polygon([f(math.log10(4), lo), f(math.log10(25), lo), f(math.log10(25), hi), f(math.log10(4), hi)],
              fill=tint("muted", 0.85), color="muted", width=style.GRID)
    b.text(f(math.log10(4.3), 0.95), "field of the Earth", pos="right", color="mutedtext")
    z = np.linspace(0.05, 0.20, 50)
    f.curve(np.log10(z * 100), np.log10(b_ut(z)), color="accent")
    f.mark(math.log10(5), math.log10(b_ut(0.05)))
    b.label(f(math.log10(5), math.log10(b_ut(0.05))), r"640", pos="right")
    f.mark(math.log10(20), math.log10(b_ut(0.20)))
    b.label(f(math.log10(20), math.log10(b_ut(0.20))), r"10", pos="above right")
    b.text(f(math.log10(11), 2.3), "slope $-3$", pos="right", color="accent")
    b.caption = "the prediction"
