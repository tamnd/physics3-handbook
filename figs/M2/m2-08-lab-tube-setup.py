"""M2, Chapter 8, fig:stw-lab-tube-setup. Part two of lab:stw-string-tube, to scale, in metres.

(a) The whole set-up: a bucket 32 cm deep and 30 cm across on the floor, filled to 2 cm below the rim (y = 0.30);
the tube (30 cm, inner radius 13 mm) at the second loud length for 1400 Hz, L_2 = 176 mm above the water; the
speaker taped at the mouth; its cable to the phone on a table 0.75 m high, 1.0 m from the bucket.
(b) The tube enlarged, from 12.4 cm under the water to 3 cm above the mouth (y = 0 at the water). Beside it the
largest displacement of the air, s = |sin(2 pi y/lambda)|, with L_2 + Delta L = 3 lambda/4: Delta L = 7.9 mm from the
fit (_m2_08_lab), so lambda = 4(176 + 7.9)/3 = 245.2 mm. Nodes (open) at the water and at lambda/2 = 122.6 mm;
antinodes (filled) at lambda/4 = 61.3 mm and at the top, Delta L above the mouth (dashed above the mouth).
"""

import numpy as np
from _m2_08 import antinode, node
from _m2_08_lab import DL_TUBE, LENGTHS, R

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

L2 = LENGTHS[1400][1] / 1000              # m
DL = round(DL_TUBE, 1) / 1000             # m, 7.9 mm
LAM = 4 * (L2 + DL) / 3
RT = R / 1000                             # m
TUBE = 0.30
assert abs(LAM * 1000 - 245.2) < 0.05
H_B, W_TOP, W_BOT, SURF = 0.32, 0.30, 0.26, 0.30
DEPTH = TUBE - L2                          # the part of the tube under the water, 0.124 m
assert SURF - DEPTH > 0.1

ALT = ("(a) A side view, to scale. A bucket of water stands on the floor. A clear tube stands upright in the water, "
       "with about 18 centimetres of it above the surface, and a small speaker is taped at its open top. A cable "
       "runs from the speaker to a phone that lies on a table 1 metre away. (b) The tube enlarged. The water fills "
       "its lower part. Beside the tube a curve gives the largest displacement of the air: zero at the water, "
       "largest a quarter wavelength up, zero again half a wavelength up, and largest again a little above the open "
       "top, by the distance delta L. The length L 2 runs from the water to the top of the tube.")


@figure("m2-08-lab-tube-setup", size=(FULL, 2.7), panels=2, ratios=(2.0, 1.0), share=False, alt=ALT)
def lab_tube_setup(a, b):
    # (a) the whole set-up
    ph.ground(a, -0.25, 1.65, 0.0)
    xb0, xb1 = -W_TOP / 2, W_TOP / 2
    k = (W_TOP - W_BOT) / 2 / H_B
    a.region([(-W_BOT / 2, 0), (W_BOT / 2, 0), (W_BOT / 2 + k * SURF, SURF), (-W_BOT / 2 - k * SURF, SURF)],
             "series1", k=0.7)
    a.path([(xb0, H_B), (-W_BOT / 2, 0), (W_BOT / 2, 0), (xb1, H_B)], color="ink", width=style.CTRL)
    y_top = SURF + L2
    a.path([(-RT, y_top - TUBE), (-RT, y_top), (RT, y_top), (RT, y_top - TUBE), (-RT, y_top - TUBE)],
           color="ink", width=style.CTRL)
    a.path([(RT, y_top - 0.005), (RT + 0.04, y_top - 0.005), (RT + 0.04, y_top + 0.03), (RT, y_top + 0.03)],
           color="ink", width=style.CTRL, closed=True, fill=tint("muted", 0.55))
    xt = 1.15
    a.path([(xt, 0), (xt, 0.75), (1.6, 0.75), (1.6, 0)], color="ink", width=style.CTRL)
    a.segment((xt - 0.03, 0.75), (1.63, 0.75), color="ink", width=style.CURVE * 2)
    a.path([(1.25, 0.755), (1.40, 0.755), (1.40, 0.77), (1.25, 0.77)], color="ink", width=style.CTRL, closed=True,
           fill="ink")
    a.path([(RT + 0.04, y_top + 0.012), (0.2, y_top + 0.05), (0.55, 0.50), (0.95, 0.58), (1.25, 0.762)],
           color="mutedtext", width=style.CTRL, smooth=True)
    ph.dimension(a, (xb1, 0.95), (xt, 0.95), label="1\\ \\mathrm{m}")
    a.text((xb0 + 0.02, 0.16), "bucket", pos="left", size="small", gap=3)
    a.text((-RT, y_top - 0.05), "tube", pos="left", size="small", gap=3)
    a.text((1.32, 0.77), "phone", pos="above", size="small", gap=3)
    a.text((1.375, 0.35), "table", pos="center", size="small")
    a.caption = "the set-up"

    # (b) the tube enlarged, y = 0 at the water
    y0, y1 = -DEPTH, L2
    b.region([(-0.032, y0 - 0.012), (0.032, y0 - 0.012), (0.032, 0), (-0.032, 0)], "series1", k=0.7)
    b.path([(-RT, y1), (-RT, y0)], color="ink", width=style.CURVE)
    b.path([(RT, y0), (RT, y1)], color="ink", width=style.CURVE)
    x0, amp = 0.05, 0.035
    ys = np.linspace(0, L2 + DL, 301)
    inside = ys <= L2
    s = np.abs(np.sin(2 * np.pi * ys / LAM))
    b.segment((x0, 0), (x0, L2 + DL + 0.02), color="mutedtext", width=style.CONSTR, dash="dotted")
    b.path(np.stack([x0 + amp * s[inside], ys[inside]], axis=1), color="ink", width=style.CURVE)
    b.path(np.stack([x0 + amp * s[~inside], ys[~inside]], axis=1), color="ink", width=style.CURVE, dash="dashed")
    for y in (0.0, LAM / 2):
        node(b, (x0, y))
    for y in (LAM / 4, 3 * LAM / 4):
        antinode(b, (x0 + amp, y))
    b.segment((-RT, 0), (x0 + amp + 0.01, 0), color="mutedtext", width=style.CONSTR, dash="dashed")
    for y in (L2, L2 + DL):
        b.segment((RT, y), (x0 + amp + 0.04, y), color="mutedtext", width=style.CONSTR, dash="dashed")
    ph.dimension(b, (-RT - 0.02, 0), (-RT - 0.02, L2), label="L_2")
    b.label((x0 + amp + 0.04, L2 + DL / 2), r"\Delta L", pos="right", gap=3)
    b.text((0.0, y0 - 0.012), "water", pos="below", size="small", gap=3)
    b.caption = "the tube at 1400 Hz"
