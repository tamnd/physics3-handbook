"""M1, Chapter 6, fig:friction-energy-bars. A box of 2.0 kg starts from rest at the top of a ramp of height 1.0 m at
30 degrees, slides down and along the floor, and stops. mu_k = 0.25 on the ramp and on the floor. Bars of K, U and
E_int at four points: the top, the foot of the ramp, half way along the floor, and the stop. The sum is 19.6 J."""

import math

from _m1_06 import G, bars, box, ground, slope_ground

from phb.figlib import FULL, figure, style, tint

M, HR, ANG, MU = 2.0, 1.0, 30.0, 0.25
E0 = M * G * HR
L = HR / math.sin(math.radians(ANG))
W_RAMP = MU * M * G * math.cos(math.radians(ANG)) * L
K1 = E0 - W_RAMP
D_FLOOR = K1 / (MU * M * G)
DATA = [(0.0, E0, 0.0), (K1, 0.0, W_RAMP), (K1 / 2, 0.0, W_RAMP + K1 / 2), (0.0, 0.0, E0)]
assert round(E0, 1) == 19.6 and all(abs(sum(d) - E0) < 1e-9 for d in DATA)
# W_RAMP = 8.50 J, K1 = 11.12 J, D_FLOOR = 2.27 m

ALT = ("Top: a ramp at 30 degrees, 1 metre high, meets a level floor. A box is drawn at four places, numbered 1 to 4: "
       "at the top of the ramp, at its foot, half way along the floor, and where it stops, about 2.3 metres from the "
       "foot. Bottom: four groups of three bars, K, U and E_int, one group for each place. At 1 all the energy is U, "
       "at 2 it is shared between K and E_int, at 4 all of it is E_int. A dashed line at 19.6 joules runs over the "
       "groups.")


@figure("m1-06-friction-energy-bars", size=(FULL, 2.9), alt=ALT)
def fric(c):
    s = 1.3  # drawing units per metre
    x_foot = s * HR / math.tan(math.radians(ANG))
    top = (0.0, 1.9 + s * HR)
    foot = (x_foot, 1.9)
    slope_ground(c, top, foot)
    ground(c, foot[0], foot[0] + s * D_FLOOR + 0.6, 1.9)
    c.segment((top[0], top[1]), (top[0], 1.9), color="muted", width=style.CONSTR)
    places = [(top[0] + 0.4, top[1] - 0.4 * math.tan(math.radians(ANG)), -ANG), (foot[0] + 0.25, 1.9, 0.0),
              (foot[0] + s * D_FLOOR / 2, 1.9, 0.0), (foot[0] + s * D_FLOOR, 1.9, 0.0)]
    for i, (x, yy, a) in enumerate(places):
        ctr = box(c, x, yy, 0.32, 0.24, angle=a, fill=tint("muted", 0.5))
        c.label((ctr[0], ctr[1] + 0.15), str(i + 1), pos="above", math=False, size="footnotesize")
    scale = 1.25 / E0
    for i, d in enumerate(DATA):
        x0 = 0.2 + 1.45 * i
        bars(c, x0, 0.0, d, ["series1", "series2", "series3"], ["K", "U", r"E_\text{int}"], scale, w=0.24,
             gap=0.06)
        c.label((x0 + 0.42, 1.25), str(i + 1), pos="above", math=False, size="footnotesize", gap=4.0)
    c.segment((0.0, 1.25), (5.8, 1.25), color="muted", width=style.CONSTR, dash="dashed")
    c.label((5.8, 1.25), r"19.6\ \mathrm{J}", pos="right", size="footnotesize")
