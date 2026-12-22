"""F2, Chapter 4, fig:dis-lab-setup. The set-up of lab:dis-counting, drawn in side view and not to scale.

(a) A phone lies flat on a folded towel on a table and records its accelerometer; the arrow shows the vertical axis
of the sensor, which reads g. (b) The second route of part two: a Geiger counter standing on a closed jar of salt
substitute (potassium chloride, with its traces of potassium-40), and the same counter at the far side of the room
for the background.
"""

from phb.figlib import FULL, figure, style

ALT = ("Two side-view sketches. (a) A thin phone lies on a folded towel, drawn as three stacked layers, on a table "
       "top. An arrow points up from the phone, labelled z. Labels name the phone, the towel and the table. (b) On "
       "the left a counter box with a tube on its underside stands on a closed jar, labelled jar of salt substitute. "
       "On the right the same counter stands alone on the floor line, labelled away from "
       "the jar.")


@figure("f2-04-lab-setup", size=(FULL, 1.9), panels=2, share=False, ratios=(0.9, 1.1), alt=ALT)
def lab_setup(a, b):
    a.segment((0, 0), (2.3, 0), color="ink", width=style.CURVE)
    a.polygon([(0, -0.12), (2.3, -0.12), (2.3, 0), (0, 0)], color="muted", width=style.CTRL, fill="light")
    for j in range(3):
        y = 0.07 * j
        a.rounded_rect(0.45, y, 1.85, y + 0.07, 0.03, color="muted", width=style.CTRL, fill="light")
    a.rounded_rect(0.65, 0.21, 1.65, 0.29, 0.03, color="ink", width=style.CURVE, fill="white")
    a.arrow((1.15, 0.29), (1.15, 0.85), color="accent", width=style.VECTOR, label="z", pos="right")
    a.label((1.65, 0.27), r"\text{phone}", pos="right", gap=4)
    a.label((1.85, 0.1), r"\text{towel}", pos="right", gap=4)
    a.label((0.2, -0.12), r"\text{table}", pos="below", gap=3)
    a.caption = "the accelerometer"
    b.segment((0, 0), (3.1, 0), color="ink", width=style.CURVE)
    b.rounded_rect(0.25, 0, 0.95, 0.55, 0.06, color="ink", width=style.CURVE, fill="light")
    b.polygon([(0.25, 0.55), (0.95, 0.55), (0.95, 0.62), (0.25, 0.62)], color="ink", width=style.CTRL, fill="muted")
    for x0 in (0.3, 2.3):
        b.rounded_rect(x0, 0.62 if x0 < 1 else 0, x0 + 0.6, (0.62 if x0 < 1 else 0) + 0.3, 0.04, color="ink",
                       width=style.CURVE, fill="white")
        y0 = 0.62 if x0 < 1 else 0
        b.rounded_rect(x0 + 0.08, y0 + 0.17, x0 + 0.32, y0 + 0.25, 0.02, color="ink", width=style.CTRL,
                       fill="light")
        b.polygon([(x0 + 0.08, y0), (x0 + 0.52, y0), (x0 + 0.52, y0 + 0.05), (x0 + 0.08, y0 + 0.05)],
                  color="accent", width=style.CTRL, fill="accent")
    b.label((0.6, 0.0), r"\text{jar of salt substitute}", pos="below", gap=3)
    b.label((2.6, 0.0), r"\text{away from the jar}", pos="below", gap=3)
    b.label((0.95, 0.77), r"\text{counter}", pos="right", gap=4)
    b.label((2.3, 0.15), r"\text{counter}", pos="left", gap=4)
    b.caption = "the counter"
