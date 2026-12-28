"""E2, Chapter 3, fig:dio-charger. The stages of a phone charger, as blocks, with a sketch of the voltage after each.

The mains, 230 V rms (a sine of 325 V). A bridge and a bulk capacitor: about 300 V DC with a ripple at 100 Hz (40 V
on 10 uF at 40 mA, section dio-charger). A transistor switch that chops it at about 100 kHz across the primary of a
small transformer. A fast diode and a capacitor on the secondary: 5.0 V DC. The feedback runs from the output back
to the switch through an optocoupler, across the gap of insulation (dashed) between the two windings. The sketches
are not to scale.
"""

import math

from _e2_01 import black_box
from _e2_02 import ac_source
from _e2_03 import sketch

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Y = 0.9                                       # the line of the power

ALT = ("A block diagram of a phone charger from left to right. A source of a sine, the mains at 230 volts, feeds a "
       "box marked bridge and capacitor, then a box marked switch, then a small transformer drawn as two coils, then "
       "a box marked fast diode and capacitor, and the output at 5.0 volts. Above each stage a small sketch shows "
       "the voltage after it: a sine of 325 volts; a nearly steady 300 volts with a small sawtooth ripple; a train "
       "of square pulses at 100 kilohertz; and a flat line at 5.0 volts. A dashed vertical line through the "
       "transformer marks the gap of insulation. A feedback path runs from the output back to the switch through a "
       "small box, the optocoupler, that crosses the gap as light.")


def coil(c, x: float, y0: float, y1: float, n: int = 4, right: bool = True):
    """A winding drawn as n half loops between y0 and y1 at x, bulging right or left."""
    h = (y1 - y0) / n
    pts = []
    for k in range(n):
        for j in range(17):
            t = math.pi * j / 16
            s = 1 if right else -1
            pts.append((x + s * 0.5 * h * math.sin(t), y0 + k * h + 0.5 * h * (1 - math.cos(t))))
    c.path(pts, color="ink", width=0.9)


@figure("e2-03-charger", size=(FULL, 2.1), alt=ALT)
def charger(c):
    ac_source(c, (0, Y - 0.4), (0, Y + 0.4), None)
    c.label((0, Y - 0.4), r"230\ \mathrm{V}", pos="below", size="footnotesize")
    ph.wire(c, [(0, Y + 0.4), (0, Y + 0.55), (0.25, Y + 0.55), (0.25, Y)])
    ph.wire(c, [(0, Y - 0.4), (0, Y - 0.55), (0.25, Y - 0.55), (0.25, Y)])
    ph.wire(c, [(0.25, Y), (0.45, Y)])
    black_box(c, 0.45, Y - 0.3, 1.45, Y + 0.3, "bridge, C")
    ph.wire(c, [(1.45, Y), (1.8, Y)])
    black_box(c, 1.8, Y - 0.3, 2.6, Y + 0.3, "switch")
    ph.wire(c, [(2.6, Y), (2.75, Y), (2.75, Y + 0.45), (2.9, Y + 0.45), (2.9, Y + 0.32)])
    ph.wire(c, [(2.9, Y - 0.32), (2.9, Y - 0.45), (2.4, Y - 0.45), (2.4, Y - 0.3)])
    coil(c, 2.9, Y - 0.32, Y + 0.32, right=True)
    for x in (3.05, 3.15):
        c.path([(x, Y - 0.38), (x, Y + 0.38)], color="ink", width=0.9)
    coil(c, 3.3, Y - 0.32, Y + 0.32, right=False)
    ph.wire(c, [(3.3, Y + 0.32), (3.3, Y + 0.45), (3.45, Y + 0.45), (3.45, Y), (3.6, Y)])
    ph.wire(c, [(3.3, Y - 0.32), (3.3, Y - 0.45), (3.8, Y - 0.45), (3.8, Y - 0.3)])
    black_box(c, 3.6, Y - 0.3, 4.5, Y + 0.3, "diode, C")
    ph.wire(c, [(4.5, Y), (4.85, Y)])
    c.point((4.85, Y), hollow=True, r=2.0)
    c.label((4.85, Y), r"5.0\ \mathrm{V}", pos="right", size="footnotesize")
    # the gap of insulation and the feedback through the optocoupler
    c.path([(3.1, -0.35), (3.1, 2.1)], color="muted", width=style.CTRL, dash="dashed")
    c.text((3.1, 2.1), "insulation", pos="above", size="footnotesize", color="muted")
    fb = dict(color="accent", width=style.VECTOR)
    c.path([(4.7, Y), (4.7, -0.05), (3.35, -0.05)], **fb)
    black_box(c, 2.85, -0.2, 3.35, 0.1, None)
    c.arrow((3.18, 0.0), (3.02, 0.0), color="accent", width=0.6)
    c.path([(2.85, -0.05), (2.2, -0.05)], **fb)
    c.arrow((2.2, -0.05), (2.2, Y - 0.3), color="accent", width=style.VECTOR)
    c.text((3.9, -0.05), "feedback", pos="below", size="footnotesize", color="accent")
    c.text((3.1, -0.2), "optocoupler", pos="below", size="footnotesize")
    # the sketches of the voltage after each stage
    sk = dict(h=0.32)
    sketch(c, -0.3, 1.7, 0.6, f=lambda s: math.sin(4 * math.pi * s), lo=-1.1, hi=1.1, **sk)
    c.label((0, 1.7), r"325\ \mathrm{V}", pos="below", size="footnotesize")
    sketch(c, 0.55, 1.7, 0.8, f=lambda s: 1.0 - 0.13 * ((3 * s + 0.2) % 1.0), lo=0, hi=1.05, **sk)
    c.label((0.95, 1.7), r"300\ \mathrm{V}", pos="below", size="footnotesize")
    sketch(c, 1.8, 1.7, 0.8, f=lambda s: 1.0 if (6 * s) % 1.0 < 0.4 else 0.0, lo=-0.05, hi=1.05, n=480, **sk)
    c.label((2.2, 1.7), r"100\ \mathrm{kHz}", pos="below", size="footnotesize")
    sketch(c, 3.65, 1.7, 0.8, f=lambda s: 0.8, lo=0, hi=1.05, **sk)
    c.label((4.05, 1.7), r"5.0\ \mathrm{V}", pos="below", size="footnotesize")
