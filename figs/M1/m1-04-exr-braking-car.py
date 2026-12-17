"""M1, Chapter 4, fig:exr-braking-car. The figure of exr:wet-road.

A car at 25 m/s brakes with locked wheels on a level road and leaves skid marks. With mu_k = 0.40 on a wet road it
stops in 79.6 m (in 6.37 s); with mu_k = 0.70 on a dry road it stops in 45.5 m.
"""

from _m1_04 import car, ground

from phb.figlib import HALF, figure, style

ALT = ("A car on a level road moves to the right at 25 metres per second; an arrow above it shows the velocity. "
       "Dark skid marks on the road behind its wheels show that the wheels are locked.")


@figure("m1-04-exr-braking-car", size=(HALF, 1.3), alt=ALT)
def braking(c):
    ground(c, -2.2, 1.6, 0)
    car(c, (0.4, 0), 0, length=1.6, color="ink")
    c.segment((-2.0, 0.03), (-0.08, 0.03), color="ink", width=style.CURVE, dash="dashed")
    c.arrow((-0.2, 1.25), (0.9, 1.25), color="ink", width=style.CTRL, label="v = 25\\,\\mathrm{m/s}", pos="above", at=0.5)
