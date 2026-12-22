"""S14, Chapter 8, fig:trd-exr-rocket (exr:trd-rocket, made up: 0.12 kg, the weight 1.18 N, the thrust 6.0 N;
ROCKET_* of _s14_08c). (a) A model rocket above its launch pad, with a cloud of gas below the nozzle. From the
nozzle the push of the rocket on the gas points down (ink, one stroke). (b) The free-body diagram of the rocket, a
dot: the push of the gas up (the thrust, ink, one stroke) and the weight down (series1). The arrows of (a) and (b)
are to scale, K inches for each newton. One canvas in inches.
"""

import numpy as np

from _s14_08c import ROCKET_T, ROCKET_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.2                      # inches for each newton
XR, YN = 0.7, 1.45           # the axis of the rocket and the height of its nozzle
D = (2.35, 1.2)              # the dot of (b)
assert ROCKET_T == 6.0 and f"{ROCKET_W:.2f}" == "1.18"

ALT = ("Two drawings. (a) A model rocket points straight up above its launch pad on the ground. Below the nozzle "
       "is a cloud of gas, and a long arrow points down from the nozzle into the gas, marked push of the rocket. "
       "(b) A dot with a long arrow up, marked push of the gas, and a short arrow down, marked weight. The arrow "
       "up in (b) and the arrow down in (a) have the same length, and each has one small stroke.")


def rocket(c, x, y):
    """A model rocket with the middle of its nozzle at (x, y): a body, a nose and two fins."""
    w, h = 0.16, 0.62
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!35")
    c.path([(x - w / 2, y + h), (x + w / 2, y + h), (x, y + h + 0.2)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!60")
    for s in (-1, 1):
        c.path([(x + s * w / 2, y + 0.2), (x + s * (w / 2 + 0.1), y), (x + s * w / 2, y)], color="ink",
               width=style.CTRL, closed=True, fill="muted!60")


@figure("s14-08-exr-rocket", size=(3.4, 2.5), alt=ALT)
def model_rocket(c):
    c.text((-0.05, 2.35), "(a)", pos="right")
    ph.ground(c, 0.0, 1.4, 0.0)
    c.path([(XR - 0.3, 0.0), (XR - 0.3, 0.12), (XR + 0.3, 0.12), (XR + 0.3, 0.0)], color="ink", width=style.CTRL)
    rocket(c, XR, YN)
    rng = np.random.default_rng(8)
    for k in range(9):
        t = k / 8
        r = 0.06 + 0.1 * t
        dx = (rng.random() - 0.5) * 0.12
        c.circle((XR + dx, YN - 0.08 - 0.75 * t), r, color="muted", width=style.CONSTR)
    tip = ph.force(c, (XR, YN), (0.0, -K * ROCKET_T), kind="push")
    c.equal_marks((XR, YN), tip, 1)
    c.text(tip, "push of the rocket", pos="right", gap=8)

    c.text((1.75, 2.35), "(b)", pos="right")
    up = ph.force(c, D, (0.0, K * ROCKET_T), kind="push")
    c.equal_marks(D, up, 1)
    dn = ph.force(c, D, (0.0, -K * ROCKET_W), kind="weight")
    c.point(D, r=1.8)
    c.text(up, "push of the gas", pos="right", gap=3)
    c.text(dn, "weight", pos="right", gap=3, color="series1")
