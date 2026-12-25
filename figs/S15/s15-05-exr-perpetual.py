"""S15, Chapter 5, fig:pwr-exr-perpetual (exr:pwr-perpetual). The plan of a machine that is meant to charge itself
(PE of _s15_05c.py): a battery (gives back 0.95) drives a motor (0.90), the motor turns a generator (0.85) through a
shaft, and the generator charges the battery and lights a lamp. Boxes with the name and the efficiency of each
part, and arrows for the flow of energy.
"""

from _s15_05c import PE

from phb.figlib import figure, style

assert PE == [0.90, 0.85, 0.95]
BW, BH = 0.95, 0.42            # the size of each box
BOX = {"battery": (0.0, 0.0), "motor": (1.45, 1.05), "generator": (2.9, 0.0), "lamp": (2.9, -1.0)}
ETA = {"battery": r"\eta = 0.95", "motor": r"\eta = 0.90", "generator": r"\eta = 0.85"}

ALT = ("Four boxes joined by arrows. A box marked battery, eta = 0.95, at the lower left has an arrow up to a box "
       "marked motor, eta = 0.90, at the top. From the motor an arrow marked shaft runs down to a box marked "
       "generator, eta = 0.85, at the lower right. From the generator one arrow runs back to the battery, marked "
       "charges, and another runs down to a box marked lamp.")


def box(c, name):
    x, y = BOX[name]
    c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.06, color="ink", width=style.VECTOR,
                   fill="muted!20")
    if name in ETA:
        c.text((x, y + 0.08), name, pos="center")
        c.label((x, y - 0.1), ETA[name], pos="center")
    else:
        c.text((x, y), name, pos="center")


@figure("s15-05-exr-perpetual", size=(3.6, 2.4), alt=ALT)
def perpetual(c):
    for name in BOX:
        box(c, name)
    (bx, by), (mx, my), (gx, gy), (lx, ly) = BOX["battery"], BOX["motor"], BOX["generator"], BOX["lamp"]
    c.arrow((bx + 0.2, by + BH / 2 + 0.04), (mx - BW / 2 - 0.04, my), width=style.VECTOR)
    c.arrow((mx + BW / 2 + 0.04, my), (gx - 0.2, gy + BH / 2 + 0.04), width=style.VECTOR)
    c.text((2.45, 0.75), "shaft", pos="right")
    c.arrow((gx - BW / 2 - 0.04, gy), (bx + BW / 2 + 0.04, by), width=style.VECTOR)
    c.text((1.45, 0.06), "charges", pos="above")
    c.arrow((gx, gy - BH / 2 - 0.04), (lx, ly + BH / 2 + 0.04), width=style.VECTOR)
