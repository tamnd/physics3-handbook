"""B1, Chapter 12, fig:saf-lab-result, Section 6 (the egg lab). The simulated readings of tbl:saf-lab-egg: the crush
distance read from the video and the mean force mg (1 + h / s) of eq:saf-landing, against the drop height, for the
drops the egg survived. The readings come from a model in which the paper zigzag (12 mm of crush, 15 N) and the pad
of two paper tubes (40 mm of crush, 18 N) crush at a constant force, the cushion is a spring of 300 N/m with 80 mm of
crush, and the egg breaks when a pad is crushed fully, with a random error of about 1 mm in each crush. In (a) the
square of the zigzag is drawn at 0.20 m, so that it does not cover the dot of the tubes at 0.25 m. The line is
s = h / (F / mg - 1) for the mean force of the tubes, 18.1 N."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

MG = 0.588  # N, the weight of the egg of 0.060 kg in its bag
READ = {"zigzag": [(0.25, 9)],
        "tubes": [(0.25, 8), (0.50, 17), (0.75, 26), (1.00, 34)],
        "cushion": [(0.25, 35), (0.50, 46), (0.75, 55), (1.00, 64), (1.25, 72), (1.50, 79)]}
FULL = {"zigzag": 12, "tubes": 40, "cushion": 80}  # mm, the crush at which each pad is crushed fully


def force(h: float, s_mm: float) -> float:
    return MG * (1 + h / (s_mm / 1000))


F = {k: [round(force(h, s), 1) for h, s in v] for k, v in READ.items()}
assert F["zigzag"] == [16.9] and F["tubes"] == [19.0, 17.9, 17.5, 17.9]
assert F["cushion"] == [4.8, 7.0, 8.6, 9.8, 10.8, 11.8]
F_TUBE = round(sum(F["tubes"]) / 4, 1)
assert F_TUBE == 18.1 and round(0.040 * (F_TUBE / MG - 1), 2) == 1.19
SLOPE = 1000 / (F_TUBE / MG - 1)  # mm of crush for each metre of drop
assert round(SLOPE) == 34

ALT = ("Two graphs against the drop height in metres, 0 to 2. Left: the crush in millimetres, 0 to 90. One square near "
       "0.25 m and 9 mm is labelled zigzag. Four dots labelled tubes rise along a straight line from the origin, to "
       "34 mm at 1 m. Six open circles labelled cushion rise steeply at first and then more slowly, from 35 mm at "
       "0.25 m to 79 mm at 1.5 m. Dashed horizontal lines at 12, 40 and 80 mm. Right: the mean force in newtons, 0 "
       "to 25. The square is at 16.9 N, the dots stay between 17.5 and 19.0 N near a horizontal line at 18.1 N, and "
       "the open circles rise from 4.8 to 11.8 N.")


@figure("b1-12-lab-result", size=(4.9, 2.3), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def lab_result(a, b):
    ph.plot_frame(a, 0, 2, 0, 90, x="h", y="s", xunit="m", yunit="mm", xticks=[0, 0.5, 1.0, 1.5, 2.0],
                  yticks=[0, 20, 40, 60, 80], grid=False)
    for s in FULL.values():
        a.segment((0, s), (2, s), color="muted", width=0.5, dash="dashed")
    hs = np.linspace(0, FULL["tubes"] / SLOPE, 20)
    a.curve(np.stack([hs, SLOPE * hs], axis=1), color="accent")
    for h, s in READ["tubes"]:
        a.point((h, s), r=1.8, color="accent")
    for h, s in READ["cushion"]:
        a.point((h, s), r=2.0, hollow=True)
    a.polygon([(0.18, 7), (0.22, 7), (0.22, 11), (0.18, 11)], color="ink", width=0.6, fill="ink")
    a.text((1.0, 34), "tubes", pos="below right", halo=True)
    a.text((1.5, 79), "cushion", pos="below right", halo=True)
    a.text((0.34, 5), "zigzag", pos="right", halo=True)
    ph.plot_frame(b, 0, 2, 0, 25, x="h", y=r"\bar F", xunit="m", yunit="N", xticks=[0, 0.5, 1.0, 1.5, 2.0],
                  yticks=[0, 5, 10, 15, 20, 25], grid=False)
    b.segment((0, F_TUBE), (2, F_TUBE), color="accent", width=0.6, dash="dashed")
    for (h, _), f in zip(READ["tubes"], F["tubes"], strict=True):
        b.point((h, f), r=1.8, color="accent")
    for (h, _), f in zip(READ["cushion"], F["cushion"], strict=True):
        b.point((h, f), r=2.0, hollow=True)
    b.polygon([(0.22, 16.3), (0.28, 16.3), (0.28, 17.5), (0.22, 17.5)], color="ink", width=0.6, fill="ink")
    b.text((1.0, 17.9), "tubes", pos="below right", halo=True)
    b.text((1.55, 11.8), "cushion", pos="right", halo=True)
    b.text((0.32, 16.2), "zigzag", pos="below right", halo=True)
