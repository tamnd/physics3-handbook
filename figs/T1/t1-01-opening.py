"""T1, Chapter 1, fig:tem-opening. One cup of warm water and three thermometers in it, not to scale.

A cup of water; in it a gas bulb joined by a thin tube to a gauge, a platinum sensor in a sheath with a coil at its
tip and two leads to an ohmmeter, and a type K thermocouple, a chromel wire (ink) and an alumel wire (accent) joined
at the hot end, to a voltmeter. Each instrument shows its reading on its own two-point scale (0 in melting ice, 100 in
boiling water). The readings are those of the standard curves at 50.00 °C on the gas scale (_t1_01): the platinum
sensor (IEC 60751) on a straight line of its resistance reads 50.37, the thermocouple (NIST Monograph 175) on a
straight line of its voltage 49.39 (asserted).
"""

from _t1_01 import k_emf, pt_r, two_point

from phb.figlib import FULL, figure, style, tint

PT, TC = two_point(pt_r, 50.0), two_point(k_emf, 50.0)
assert f"{PT:.2f}" == "50.37" and f"{TC:.2f}" == "49.39"
READ = ["50.00", f"{PT:.2f}", f"{TC:.2f}"]

ALT = ("A cup of warm water, drawn not to scale, with three thermometers in it. On the left a glass bulb of gas sits "
       "in the water, joined by a thin tube to a gauge that reads 50.00 degrees Celsius. In the middle a platinum "
       "sensor, a thin rod with a coil at its tip, is wired to a meter that reads 50.37 degrees Celsius. On the "
       "right a thermocouple, two wires of different metals joined at their tips in the water, is wired to a meter "
       "that reads 49.39 degrees Celsius.")

XS = [0.75, 2.65, 4.55]           # the centres of the three displays
YD = 2.3                           # the middle of the displays


@figure("t1-01-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    # the cup and the water
    c.polygon([(1.5, 1.2), (1.68, 0.0), (3.62, 0.0), (3.8, 1.2)], fill=tint("accent", 0.85),
              color=tint("accent", 0.85), width=style.CTRL)
    c.path([(1.45, 1.55), (1.68, 0.0), (3.62, 0.0), (3.85, 1.55)], color="ink", width=style.CURVE)
    c.path([(1.5, 1.2), (3.8, 1.2)], color="accent", width=style.CTRL)
    c.text((2.65, 0.0), "warm water", pos="below", gap=3, size="footnotesize", color="mutedtext")
    # the displays
    for x, r, name in zip(XS, READ, ["gas", "platinum", "thermocouple"]):
        c.rounded_rect(x - 0.6, YD - 0.2, x + 0.6, YD + 0.2, 0.06, color="ink", width=style.VECTOR, fill="white")
        c.label((x, YD), rf"{r}\,^\circ\mathrm{{C}}", pos="center")
        c.text((x, YD + 0.2), name, pos="above", gap=2, size="footnotesize")
    # the gas bulb, its tube and the gauge
    c.circle((2.0, 0.45), 0.2, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.path([(2.0, 0.65), (2.0, 1.85), (XS[0], 1.85), (XS[0], YD - 0.2)], color="ink", width=style.VECTOR)
    # the platinum sensor: a sheath with a coil at its tip, two leads up to the display
    c.polygon([(2.6, 0.2), (2.7, 0.2), (2.7, 1.75), (2.6, 1.75)], fill="white", color="ink", width=style.CTRL)
    c.path([(2.65 + 0.035 * (-1) ** k, 0.25 + 0.05 * k) for k in range(8)], color="accent", width=style.CTRL)
    c.path([(2.62, 1.75), (2.62, YD - 0.2)], color="ink", width=style.CTRL)
    c.path([(2.68, 1.75), (2.68, YD - 0.2)], color="ink", width=style.CTRL)
    # the thermocouple: chromel (ink) and alumel (accent) joined at the hot end
    c.path([(3.25, 0.35), (3.2, 1.85), (XS[2] - 0.06, 1.85), (XS[2] - 0.06, YD - 0.2)], color="ink",
           width=style.VECTOR)
    c.path([(3.25, 0.35), (3.32, 1.75), (XS[2] + 0.06, 1.75), (XS[2] + 0.06, YD - 0.2)], color="accent",
           width=style.VECTOR)
    c.point((3.25, 0.35), r=2.0)
