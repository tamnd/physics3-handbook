"""R1, Chapter 12, fig:eqv-lab-record, lab:eqv-fall. Simulated readings, not a measurement, drawn from fixed seeds.

The model phone, of mass 0.18 kg and 150 mm by 75 mm, falls flat, so the air pushes on it with the force
(1/2) rho C_d A v^2 = m k v^2, with rho = 1.2 kg/m^3, C_d = 1 and k = 0.0375 per metre. A hand holds it still, and
lets go over 20 ms at a random time between 0.25 s and 0.35 s. The height of the drop is the mark plus a random error
of 1 cm. The cushion is a spring of angular frequency 40 rad/s with a damping ratio of 0.6, with the phone on it,
which pushes only while the phone presses into it. The accelerometer reads the size of the push of the hand, the
cushion and the air for each kilogram, the proper acceleration, 200 times a second, with a random error of
0.03 m/s^2, and it reads at most 16 g. The analysis is that of the lab: the fall time T runs from the first reading below g/2 to the next
reading above it, and each drop gives 2h/T^2. Three drops from each of 0.50 m, 0.75 m and 1.00 m, seeds 100 to 122.
(a) The drop with seed 120, from 1.00 m.
(b) h against T^2 for the nine drops, and the line h = (1/2) g T^2 with the mean of 2h/T^2.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, K_DRAG, RATE, T_REL, W_C, Z_C, NOISE = 9.81, 0.0375, 200.0, 0.020, 40.0, 0.6, 0.03
LEVEL = G / 2
TOP = 16 * G                # the top of the range of the sensor
assert round(0.5 * 1.2 * 1.0 * 0.150 * 0.075 / 0.18, 4) == K_DRAG


def run(h: float, seed: int, tend: float = 1.4, dt: float = 1e-4):
    """One drop; returns the readings (t, reading) every 1/RATE s."""
    rnd = random.Random(seed)
    t0 = rnd.uniform(0.25, 0.35)
    y = h + rnd.gauss(0.0, 0.01)        # the height of the bottom of the phone above the cushion
    v, t, out, nxt = 0.0, 0.0, [], 0.0
    while t < tend - 1e-9:
        if t < t0:
            hand = G
        elif t < t0 + T_REL:
            hand = G * (1 - (t - t0) / T_REL)
        else:
            hand = 0.0
        cush = max(0.0, -W_C * W_C * y - 2 * Z_C * W_C * v) if y < 0 else 0.0
        push = hand + cush - K_DRAG * v * abs(v)
        if t >= nxt - 1e-9:
            out.append((nxt, min(TOP, abs(push) + rnd.gauss(0.0, NOISE))))
            nxt += 1.0 / RATE
        acc = 0.0 if t < t0 else push - G
        v += acc * dt
        y += v * dt
        t += dt
    return out


def fall_time(rec):
    i1 = next(i for i, (_, a) in enumerate(rec) if a < LEVEL)
    i2 = next(i for i in range(i1, len(rec)) if rec[i][1] > LEVEL)
    return i1, i2, (i2 - i1) / RATE


HEIGHTS = [0.50, 0.75, 1.00]
DROPS = [(h, 100 + 10 * i + j) for i, h in enumerate(HEIGHTS) for j in range(3)]
TIMES = [(h, fall_time(run(h, s))[2]) for h, s in DROPS]
GS = [2 * h / T ** 2 for h, T in TIMES]
G_MEAN = sum(GS) / len(GS)
G_SD = math.sqrt(sum((x - G_MEAN) ** 2 for x in GS) / (len(GS) - 1))
G_SE = G_SD / math.sqrt(len(GS))
SHOW = run(1.00, 120)
I1, I2, T_SHOW = fall_time(SHOW)
PEAK = max(a for _, a in SHOW)
LATE = SHOW[I2 - 1][1]

# the fall time with drag, from v = sqrt(g/k) tanh(sqrt(g k) t): h = ln(cosh(sqrt(g k) T)) / k
T_DRAG = math.acosh(math.exp(K_DRAG * 1.0)) / math.sqrt(G * K_DRAG)
T_FREE = math.sqrt(2 * 1.0 / G)

# the numbers of the caption and of the text
assert round(T_FREE, 3) == 0.452 and round(T_DRAG, 3) == 0.454 and round(2 / T_DRAG ** 2, 2) == 9.69
assert round(K_DRAG * 2 * G * 1.0, 2) == 0.74
assert round(G_MEAN, 2) == 9.76 and round(G_SE, 2) == 0.06
assert round(T_SHOW, 3) == 0.455 and round(SHOW[I1][0], 3) == 0.315 and round(SHOW[I2][0], 3) == 0.770
assert 0.6 < LATE < 0.8 and PEAK == TOP
assert all(abs(a) < 0.15 for _, a in SHOW[I1 + 2:I1 + 12])
if __name__ == "__main__":
    for (h, T), g in zip(TIMES, GS):
        print("h %.2f T %.3f 2h/T^2 %.2f" % (h, T, g))
    print("mean %.3f sd %.3f se %.3f" % (G_MEAN, G_SD, G_SE), "shown T", T_SHOW, SHOW[I1][0], SHOW[I2][0],
          "late %.2f peak %.0f" % (LATE, PEAK), "T free %.4f drag %.4f" % (T_FREE, T_DRAG))

ALT = ("Simulated readings, two graphs side by side. The first shows the reading of the accelerometer in metres per "
       "second squared, from 0 to 20, against the time in seconds from 0 to 1.4, as small dots. The dots sit at "
       "9.8 until about 0.3 seconds, drop to near zero and rise slowly to about 0.7 during the fall, then shoot "
       "off the top of the graph when the phone hits the cushion, up to 16 g, fall to near zero again in a short bounce and "
       "settle back at 9.8. A dotted level line marks half of g, and a dimension above the dots gives the fall "
       "time T between the two crossings. The second shows the height in metres, from 0 to 1.1, against T "
       "squared in seconds squared, from 0 to 0.22. Nine dots in three groups lie close to a straight line "
       "through the origin.")


@figure("r1-12-lab-record", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def lab_record(a, b):
    f = ph.Frame(a, (0, 1.4), (0, 20), box=(0, 0, 2.2, 1.8))
    f.axes("t", r"\text{reading}", "s", r"m/s^2", xticks=[0, 0.4, 0.8, 1.2], yticks=[0, 5, 10, 15, 20],
           grid=False)
    a.path([f(0, LEVEL), f(1.4, LEVEL)], color="muted", width=style.GRID, dash="dotted")
    for t, r in SHOW:
        if r <= 20:
            f.point(t, r, color="accent", r=0.8)
    a.label(f(1.4, LEVEL), r"g/2", pos="above left", gap=2)
    ph.dimension(a, f(SHOW[I1][0], 14.0), f(SHOW[I2][0], 14.0), "T", offset=0.0)
    # the landing runs off the top of the graph, up to the limit of the sensor
    a.arrow(f(SHOW[I2][0] + 0.015, 15.5), f(SHOW[I2][0] + 0.015, 19.8), color="ink", width=style.CONSTR)
    a.label(f(SHOW[I2][0], 18.2), r"\text{to } 16g", pos="left", gap=3)
    a.caption = "a drop from 1.00 m"
    g = ph.Frame(b, (0, 0.22), (0, 1.1), box=(0, 0, 2.2, 1.8))
    g.axes(r"T^2", "h", r"s^2", "m", xticks=[0, 0.05, 0.10, 0.15, 0.20], yticks=[0, 0.25, 0.50, 0.75, 1.00],
           xticklabels=["0", "0.05", "0.10", "0.15", "0.20"], yticklabels=["0", "0.25", "0.50", "0.75", "1.00"],
           grid=False)
    b.path([g(0, 0), g(0.22, 0.5 * G_MEAN * 0.22)], color="ink", width=style.CONSTR)
    for h, T in TIMES:
        g.point(T * T, h, color="accent", r=1.8)
    b.label(g(0.12, 0.5 * G_MEAN * 0.12), r"h = \tfrac{1}{2}gT^2", pos="below right", gap=4)
    b.caption = "nine drops"
