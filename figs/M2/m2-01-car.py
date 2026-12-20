"""M2, Chapter 1, fig:sho-car. A car on its springs (ex:sho-car), and the model of the example.

(a) A side view of a car with a coil spring above each wheel. (b) The model: one body of mass m on one spring of
constant k (the four springs together). The dashed line is the top of the spring with no load; under the body the
spring is shorter by Delta = mg/k. The drawing is not to scale.
"""

from _m2_01 import BODY

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A side view of a car standing on the ground. Above each of its two visible wheels a coil spring joins "
       "the axle to the body of the car. (b) The model: a block labelled m stands on a vertical spring labelled k on "
       "the ground. A dashed line above the top of the spring marks where the top was with no load; the gap between "
       "the dashed line and the top of the spring is Delta.")


@figure("m2-01-car", size=(FULL, 1.9), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def car(a, b):
    ph.ground(a, -0.3, 6.3, 0)
    body = [(0.2, 0.75), (5.8, 0.75), (5.8, 1.35), (4.4, 1.45), (3.6, 2.1), (1.6, 2.1), (1.0, 1.45), (0.2, 1.35)]
    a.path(body, color="ink", width=ph.PART, closed=True, fill=BODY)
    a.path([(1.85, 1.95), (3.45, 1.95), (4.1, 1.45), (1.35, 1.45)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    for x in (1.4, 4.6):
        a.circle((x, 0.36), 0.36, color="ink", width=ph.PART, fill="white")
        a.circle((x, 0.36), 0.08, color=None, fill="ink")
        ph.spring(a, (x, 0.36), (x, 1.15), coils=5, width=0.26, lead=0.06)
    a.caption = "a car"

    ph.ground(b, -1.2, 1.2, 0)
    k_len = 1.0
    ph.spring(b, (0, 0), (0, k_len), coils=7, width=0.3, label="k", pos="left")
    ph.block(b, (0, k_len + 0.35), 1.2, 0.7, label="m", fill="ink")
    b.segment((0.75, k_len + 0.45), (1.3, k_len + 0.45), color="muted", width=style.CTRL, dash="dashed")
    b.segment((1.1, k_len), (1.1, k_len + 0.45), color="ink", width=style.CTRL, arrow="<->")
    b.label((1.1, k_len + 0.22), "\\Delta", pos="right", gap=2)
    b.helper((0.6, k_len), (1.3, k_len))
    b.caption = "the model"
