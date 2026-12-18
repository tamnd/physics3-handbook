"""M1, Chapter 7, fig:car-crash-sticky. The cars of ex:sticky-cars: 1200 kg at 15.0 m/s into a parked car of 1500 kg,
the bumpers lock. After: 6.67 m/s. Bars: p = 18 000 kg m/s before and after; K = 135 kJ before, 60 kJ after, 75 kJ lost
(shaded)."""

from _m1_07 import car, ground, vel

from phb.figlib import FULL, figure, style, tint

M1, M2, U = 1200.0, 1500.0, 15.0
V = M1 * U / (M1 + M2)
P = M1 * U
K0, K1 = 0.5 * M1 * U * U / 1000, 0.5 * (M1 + M2) * V * V / 1000
assert abs(V - 6.667) < 1e-3 and P == 18000 and abs(K0 - 135) < 1e-9 and abs(K1 - 60) < 1e-9

ALT = ("Left: a car of 1200 kilograms moves right at 15.0 metres per second toward a parked car of 1500 kilograms. "
       "Below, after the collision, the two cars are locked together and move right at 6.67 metres per second. "
       "Right: two pairs of bars. The momentum bars before and after have the same height, 18 000 kilogram metres "
       "per second. The kinetic energy bar falls from 135 kilojoules before to 60 kilojoules after; the missing "
       "75 kilojoules are shaded.")

KV = 0.09


@figure("m1-07-car-crash-sticky", size=(FULL, 2.4), alt=ALT)
def crash(c):
    yb, ya = 1.9, 0.0
    ground(c, -0.2, 5.0, yb)
    car(c, 0.8, yb, fill=tint("accent", 0.8))
    c.label((0.8, yb), r"1200\ \mathrm{kg}", pos="below", gap=6)
    car(c, 3.6, yb)
    c.label((3.6, yb), r"1500\ \mathrm{kg}", pos="below", gap=6)
    vel(c, (0.8, yb + 0.8), U, KV, label=r"15.0\ \mathrm{m/s}", pos="above")
    vel(c, (3.6, yb + 0.8), 0.0, KV, rest="parked")
    c.text((-0.35, yb + 0.3), "before", pos="left")
    ground(c, -0.2, 5.0, ya)
    car(c, 1.9, ya, fill=tint("accent", 0.8))
    car(c, 3.1, ya)
    vel(c, (2.5, ya + 0.8), V, KV, label=r"6.67\ \mathrm{m/s}", pos="above")
    c.text((-0.35, ya + 0.3), "after", pos="left")
    # bars
    s = 0.85 / 50  # drawing units per kJ, and per 1000 kg m/s * 2.5
    x0, y0, w = 6.0, 0.0, 0.5
    hp = 18 * 0.12
    for j, (lab, h) in enumerate(((r"p_\mathrm{i}", hp), (r"p_\mathrm{f}", hp))):
        x = x0 + 0.7 * j
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + h), (x, y0 + h)], fill=tint("ink", 0.6), color="ink",
                  width=style.CTRL)
        c.label((x + w / 2, y0), lab, pos="below", gap=1.5)
    c.label((x0 + 0.6, y0 + hp), r"18\,000\ \mathrm{kg\,m/s}", pos="above", gap=2)
    x1 = x0 + 1.9
    hk0, hk1 = K0 * s * 1.6, K1 * s * 1.6
    c.polygon([(x1, y0), (x1 + w, y0), (x1 + w, y0 + hk0), (x1, y0 + hk0)], fill=tint("accent", 0.35), color="accent",
              width=style.CTRL)
    c.label((x1 + w / 2, y0), r"K_\mathrm{i}", pos="below", gap=1.5)
    c.label((x1 + w / 2, y0 + hk0), r"135\ \mathrm{kJ}", pos="above", gap=2)
    x2 = x1 + 0.7
    c.polygon([(x2, y0), (x2 + w, y0), (x2 + w, y0 + hk1), (x2, y0 + hk1)], fill=tint("accent", 0.35), color="accent",
              width=style.CTRL)
    c.polygon([(x2, y0 + hk1), (x2 + w, y0 + hk1), (x2 + w, y0 + hk0), (x2, y0 + hk0)], fill=tint("muted", 0.8),
              color="muted", width=style.CTRL, dash="dashed")
    c.label((x2 + w / 2, y0), r"K_\mathrm{f}", pos="below", gap=1.5)
    c.label((x2 + w / 2, y0 + hk1 / 2), r"60", pos="center")
    c.label((x2 + w, y0 + (hk0 + hk1) / 2), r"75\ \mathrm{kJ}\ \text{lost}", pos="right", gap=2)
    c.segment((x0 - 0.1, y0), (x2 + w + 0.1, y0), color="ink", width=style.AXIS)
