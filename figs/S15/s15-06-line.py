"""S15, Chapter 6, fig:imp-line (ex:imp-car and ex:imp-signs). Two cars on a straight road, the positive direction
to the right. The car of 1500 kg moves to the right at 20 m/s, p = +30000 kg m/s; the car of 1200 kg moves to the
left at 15 m/s, p = -18000 kg m/s. The velocities are open arrows at one scale (0.04 units for each m/s) and the
momenta arrows with hollow heads at another (0.05 units for each 1000 kg m/s).
"""

from _s15_03a import open_arrow
from _s15_06a import CAR2_M, CAR2_P, CAR2_V, CAR_M, CAR_P, CAR_V, crash_car, mom_arrow, positive

from phb.figlib import figure
from phb.figlib import physics as ph

KV, KP = 0.04, 0.05 / 1000
assert CAR_P == 30000 and CAR2_P == -18000 and CAR_M == 1500 and CAR2_M == 1200 and CAR2_V == -15 and CAR_V == 20

ALT = ("Two cars on a straight road. A thin arrow at the top shows that the positive direction is to the right. The "
       "left car moves to the right, with an open arrow marked v = 20 m/s in front of it and above it an arrow with "
       "a hollow head marked p = +30 000 kg m/s. The right car faces left and moves to the left, with a shorter open "
       "arrow marked v = -15 m/s and a shorter momentum arrow to the left marked p = -18 000 kg m/s.")


@figure("s15-06-line", size=(4.6, 1.45), alt=ALT)
def line(c):
    ph.ground(c, -0.1, 5.2, 0.0)
    f1 = crash_car(c, 0.2, 0.0, s=1.3, zone=None)
    f2 = crash_car(c, 4.9, 0.0, s=1.2, facing=-1, zone=None)
    open_arrow(c, (f1 + 0.1, 0.3), (f1 + 0.1 + KV * CAR_V, 0.3))
    c.label((f1 + 0.1 + KV * CAR_V / 2, 0.36), r"v = 20\,\mathrm{m/s}", pos="above", gap=3)
    open_arrow(c, (f2 - 0.1, 0.3), (f2 - 0.1 + KV * CAR2_V, 0.3))
    c.label((f2 - 0.1 + KV * CAR2_V / 2, 0.36), r"v = -15\,\mathrm{m/s}", pos="above", gap=3)
    y = 0.95
    mom_arrow(c, (0.2, y), (0.2 + KP * CAR_P, y))
    c.label((0.2 + KP * CAR_P / 2, y + 0.05), r"p = +30\,000\,\mathrm{kg\,m/s}", pos="above", gap=3, color="accent")
    mom_arrow(c, (4.9, y), (4.9 + KP * CAR2_P, y))
    c.label((4.9 + KP * CAR2_P / 2, y + 0.05), r"p = -18\,000\,\mathrm{kg\,m/s}", pos="above", gap=3,
            color="accent")
    positive(c, (2.3, 1.0), 0.6)
