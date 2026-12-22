"""F2, Chapter 8, fig:cmb-exr-thermometers (exr:cmb-thermometers). A stirred water bath, side on, with three
thermometers in it (_f2_08): a glass thermometer, its reading beside its top; a cheap digital thermometer, a stick with
the display on its head; and a digital probe, a rod with a cable to a display box beside the bath. A stirrer with a
paddle and a small motor stands in the water. The readings are TH_X: 20.4, 20.6 and 20.12 degC. The asserts check
them against the caption.
"""

from _f2_08 import TH_X

from phb.figlib import WIDE, figure, style, tint

assert TH_X == [20.4, 20.12, 20.6]
GLASS, PROBE, CHEAP = TH_X

ALT = ("A water bath seen from the side, an open box filled with water nearly to its rim. Four things stand in the "
       "water. At the left a tall glass thermometer, a thin tube with a bulb at its foot and a column inside, "
       "labelled glass, with its reading 20.4 °C beside its top. Next a stick thermometer with a display on "
       "its head reading 20.6 °C, labelled cheap digital. Next a stirrer, a rod with a paddle at its foot "
       "and a small motor on top, labelled stirrer. At the right a thin rod, the probe, with a cable that runs out "
       "of the bath to a box beside it whose display reads 20.12 °C, labelled probe.")


def deg(t, digits):
    return rf"{t:.{digits}f}\ {{}}^\circ\mathrm{{C}}"


@figure("f2-08-exr-thermometers", size=(WIDE, 2.2), alt=ALT)
def exr_thermometers(c):
    w, h, water = 4.0, 1.5, 1.25
    c.polygon([(0, 0), (w, 0), (w, water), (0, water)], color=None, fill=tint("accent", 0.85))
    c.path([(0, h), (0, 0), (w, 0), (w, h)], color="ink", width=style.CURVE)
    c.segment((0, water), (w, water), color="muted", width=style.CTRL)
    # the glass thermometer
    x = 0.6
    c.rounded_rect(x - 0.05, 0.25, x + 0.05, 2.7, 0.05, color="ink", width=style.CTRL, fill="white")
    c.circle((x, 0.25), 0.1, color="ink", width=style.CTRL, fill="accent")
    c.segment((x, 0.3), (x, 2.0), color="accent", width=style.CURVE)
    for k in range(8):
        c.segment((x + 0.05, 1.2 + 0.18 * k), (x + 0.02, 1.2 + 0.18 * k), color="ink", width=style.CONSTR)
    c.label((x, 2.7), r"\text{glass}", pos="above", gap=3)
    c.label((x - 0.07, 2.1), deg(GLASS, 1), pos="left", gap=3)
    # the cheap digital thermometer
    x = 1.6
    c.rounded_rect(x - 0.05, 0.3, x + 0.05, 1.9, 0.04, color="ink", width=style.CTRL, fill="light")
    c.rounded_rect(x - 0.4, 1.9, x + 0.4, 2.25, 0.06, color="ink", width=style.VECTOR, fill="muted")
    c.polygon([(x - 0.34, 1.95), (x + 0.34, 1.95), (x + 0.34, 2.2), (x - 0.34, 2.2)], color="ink",
              width=style.CONSTR, fill="white")
    c.label((x, 2.075), deg(CHEAP, 1), pos="center")
    c.label((x, 2.25), r"\text{cheap digital}", pos="above", gap=3)
    # the stirrer
    x = 2.55
    c.segment((x, 0.2), (x, 2.3), color="ink", width=style.CURVE)
    c.polygon([(x - 0.2, 0.15), (x + 0.2, 0.15), (x + 0.2, 0.27), (x - 0.2, 0.27)], color="ink", width=style.CTRL,
              fill="muted")
    c.rounded_rect(x - 0.14, 2.3, x + 0.14, 2.62, 0.04, color="ink", width=style.VECTOR, fill="muted")
    c.label((x, 2.62), r"\text{stirrer}", pos="above", gap=3)
    # the probe and its display box
    x = 3.4
    c.rounded_rect(x - 0.03, 0.25, x + 0.03, 1.95, 0.03, color="ink", width=style.CTRL, fill="light")
    c.rounded_rect(x - 0.06, 1.95, x + 0.06, 2.15, 0.03, color="ink", width=style.CTRL, fill="muted")
    bx0, bx1, by0, by1 = 4.3, 5.5, 1.15, 1.75
    c.path([(x, 2.15), (x, 2.4), (x + 0.3, 2.55), ((bx0 + bx1) / 2 - 0.3, 2.55), ((bx0 + bx1) / 2, 2.4),
            ((bx0 + bx1) / 2, by1)], color="ink", width=style.CTRL, smooth=True)
    c.rounded_rect(bx0, by0, bx1, by1, 0.06, color="ink", width=style.VECTOR, fill="muted")
    c.polygon([(bx0 + 0.08, by0 + 0.1), (bx1 - 0.08, by0 + 0.1), (bx1 - 0.08, by1 - 0.1), (bx0 + 0.08, by1 - 0.1)],
              color="ink", width=style.CONSTR, fill="white")
    c.label(((bx0 + bx1) / 2, (by0 + by1) / 2), deg(PROBE, 2), pos="center")
    c.label(((bx0 + bx1) / 2, by0), r"\text{probe}", pos="below", gap=3)
