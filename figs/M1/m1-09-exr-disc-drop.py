"""M1, Chapter 9, fig:exr-disc-drop (exr:disc-drop). A potter's wheel, a disc of 8.0 kg and radius 0.25 m, turns at
60 rev/min; a lump of clay of 2.0 kg falls onto it 0.10 m from the axis."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A potter's wheel seen from the side: a flat disc on a vertical shaft, with a curved arrow below it for its turn. A "
       "lump of clay falls straight down toward the disc, at a distance of 0.10 metres from the axis.")


@figure("m1-09-exr-disc-drop", size=(WIDE, 1.8), alt=ALT)
def disc(c):
    c.rounded_rect(-1.25, 0.0, 1.25, 0.16, 0.04, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    c.segment((0, -0.9), (0, 0.0), color="ink", width=3.0)
    c.segment((0, 0.16), (0, 1.5), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-0.6, -0.9), (0.6, -0.9), color="ink", width=style.AXIS)
    th = [3.6 + 2.6 * k / 30 for k in range(31)]
    c.path([(0.9 * math.cos(t), -0.35 + 0.12 * math.sin(t)) for t in th], color="accent", width=style.VECTOR,
           arrow="->")
    c.circle((0.5, 1.05), 0.16, color="ink", width=style.VECTOR, fill=tint("muted", 0.5))
    c.arrow((0.5, 0.85), (0.5, 0.35), color="ink", width=style.CTRL)
    c.helper((0.5, 1.25), (0.5, 1.5))
    c.arrow((0, 1.42), (0.5, 1.42), color="ink", width=style.CTRL, both=True)
    c.label((0.25, 1.42), r"0.10\ \mathrm{m}", pos="above", size="footnotesize")
    c.label((1.25, 0.08), r"R = 0.25\ \mathrm{m}", pos="right", size="footnotesize")
