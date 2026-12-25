"""B1, Chapter 11, fig:wth-drops, Section 4 (clouds and fog). The sizes in a cloud: a condensation nucleus, a cloud
drop, a drizzle drop and a raindrop, drawn as circles that grow from left to right but not to scale with each other.
Under each, its radius and its fall speed in still air. The two small ones fall by the Stokes law
v = 2 r^2 rho_w g / (9 eta) (eq:srf-stokes) with the viscosity of air 1.81e-5 Pa s at 20 °C: 1.2e-6 m/s = 4 mm/h for
r = 0.1 µm, 1.2 cm/s for r = 10 µm (as ex:srf-fog-drop). The two large ones are the measured speeds of Gunn and
Kinzer (gunn1949): 0.72 m/s for a diameter of 0.2 mm and 6.49 m/s for a diameter of 2 mm."""

import math

from phb.figlib import figure

RHO_W, G, ETA = 1000.0, 9.81, 1.81e-5


def stokes(r: float) -> float:
    return 2 * r * r * RHO_W * G / (9 * ETA)


assert round(stokes(1e-7) * 3.6e6) == 4 and round(stokes(1e-5) * 100, 1) == 1.2

ALT = ("Four circles in a row, growing from left to right, not to scale with each other. Under each are a name, a "
       "radius and a fall speed. A tiny dark dot: nucleus, 0.1 µm, 4 mm/h. A small circle: cloud drop, 10 µm, "
       "1.2 cm/s. A larger circle: drizzle drop, 0.1 mm, 0.72 m/s. The largest circle: raindrop, 1 mm, 6.5 m/s.")

DROPS = [(0.5, 0.06, "nucleus", "0.1 µm", "4 mm/h"), (1.9, 0.2, "cloud drop", "10 µm", "1.2 cm/s"),
         (3.5, 0.38, "drizzle drop", "0.1 mm", "0.72 m/s"), (5.4, 0.6, "raindrop", "1 mm", "6.5 m/s")]


@figure("b1-11-drops", size=(5.0, 1.9), alt=ALT)
def drops(c):
    for x, r, name, size, speed in DROPS:
        if r < 0.1:
            c.point((x, 0.7), r=2.0)
        else:
            c.circle((x, 0.7), r, color="accent", width=0.8)
            c.region([(x + r * math.cos(k * 0.1), 0.7 + r * math.sin(k * 0.1)) for k in range(63)],
                     color="accent", k=0.8)
        c.text((x, -0.05), name, pos="below")
        c.text((x, -0.42), size, pos="below")
        c.text((x, -0.79), speed, pos="below")
    c.view(-0.2, 6.2, -1.2, 1.4)
