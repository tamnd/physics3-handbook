"""E1, Chapter 13, fig:emw-lab-chocolate. Bar 1 of the simulated run of lab:emw-microwave-c, to scale.

The record is simulated, not measured: spots 6.2 cm apart with random errors of a few millimetres. The places of the
spot centres are those of the table in sec:emw-microwave-lab; d = (x4 - x1)/3.
"""

import numpy as np

from phb.figlib import FULL, figure, style

SPOTS = (2.1, 8.4, 14.3, 20.9)        # cm
LENGTH, WIDTH = 23.0, 4.5             # cm, the bar
D = (SPOTS[-1] - SPOTS[0]) / (len(SPOTS) - 1)
assert abs(D - 6.267) < 0.001

ALT = ("A long bar of chocolate seen from above, 23 centimetres long, with four shaded oval soft spots along it. A "
       "tick marks the middle of each spot. Under the bar is a ruler from 0 to 23 centimetres, and the ticks of the "
       "spots line up with 2.1, 8.4, 14.3 and 20.9 centimetres.")


@figure("e1-13-lab-chocolate", size=(FULL, 1.45), aspect="equal", alt=ALT)
def lab_chocolate(c):
    c.view(-1.0, 24.5, -4.2, 5.4)
    c.rounded_rect(0, 0, LENGTH, WIDTH, 0.3, color="ink", width=style.VECTOR)
    for x in SPOTS:
        t = np.linspace(0, 2 * np.pi, 60)
        c.region(np.stack([x + 0.8 * np.cos(t), WIDTH / 2 + 1.5 * np.sin(t)], axis=1), color="series1", k=0.6)
        c.segment((x, WIDTH + 0.1), (x, WIDTH + 0.8), color="ink", width=style.VECTOR)
        c.label((x, WIDTH + 0.8), f"{x:.1f}", pos="above", size="small")
    c.segment((0, -1.2), (LENGTH, -1.2), color="ink", width=style.AXIS)
    for k in range(int(LENGTH) + 1):
        c.tick((k, -1.2), (0, 1), length=5 if k % 5 == 0 else 2.5)
        if k % 5 == 0:
            c.label((k, -1.2), f"{k}", pos="below", size="footnotesize", tick=True)
    c.text((LENGTH, -1.2), "cm", pos="below right", size="small")
