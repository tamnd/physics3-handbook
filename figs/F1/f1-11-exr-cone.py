"""F1, Chapter 11, fig:phe-exr-cone. A mountain drawn as a cone of rock of height h and base radius a, in a cut
through its axis, for exr:phe-cone. Two columns are marked: the column under the peak carries the whole height h,
and a column near the foot carries only a small height.
"""

from phb.figlib import WIDE, figure, style, tint

X0, YG = 2.1, 0.7                                  # the axis of the cone and the ground
A, H = 1.6, 1.5                                    # the drawn base radius and height
XF = X0 + 1.25                                     # the column near the foot

ALT = ("A cut through a cone of rock in light brown standing on the ground. A double arrow along its axis from the "
       "ground to the peak is marked h, and a double arrow along the ground from the axis to the edge is marked a. "
       "A narrow shaded column runs down the axis from the peak to the ground, marked under the peak. A short shaded "
       "column near the foot reaches from the ground to the slope, marked near the foot.")


@figure("f1-11-exr-cone", size=(WIDE, 2.4), alt=ALT)
def exr_cone(c):
    c.path([(0.2, YG), (4.0, YG)], color="ink", width=style.AXIS)
    c.polygon([(X0 - A, YG), (X0 + A, YG), (X0, YG + H)], fill=tint("series2", 0.72), color="series2", width=0.8)
    hf = H * (1 - (XF - X0) / A)
    for x, top in ((X0, YG + H), (XF, YG + hf)):
        c.polygon([(x - 0.06, YG), (x + 0.06, YG), (x + 0.06, top), (x - 0.06, top)], fill=tint("series2", 0.4),
                  color=None)
    c.arrow((X0 - 0.25, YG), (X0 - 0.25, YG + H), both=True, width=style.CTRL)
    c.label((X0 - 0.25, YG + H / 2), "h", pos="left", gap=3)
    c.arrow((X0, YG - 0.15), (X0 + A, YG - 0.15), both=True, width=style.CTRL)
    c.label((X0 + A / 2, YG - 0.15), "a", pos="below", gap=2)
    c.text((X0 + 0.12, YG + H + 0.05), "under the peak", pos="right")
    c.text((XF + 0.1, YG + hf + 0.15), "near the foot", pos="right")
