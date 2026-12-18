"""M1, Chapter 7, fig:available-energy. Body 1 with kinetic energy K hits body 2 at rest: K_cm = K m1/M (cannot
change) and K_rel = K m2/M (a collision can use it), for m2/m1 = 0.25, 1, 4: K_rel/K = 0.2, 0.5, 0.8."""

from _m1_07 import ball

from phb.figlib import FULL, figure, style, tint

RS = (0.25, 1.0, 4.0)
SPLIT = [(1 / (1 + r), r / (1 + r)) for r in RS]
assert [round(b, 12) for _, b in SPLIT] == [0.2, 0.5, 0.8]

ALT = ("Three cases of body 1 hitting body 2 at rest, with mass ratios m2 over m1 of 0.25, 1 and 4; body 2 is drawn "
       "small, equal and large. Under each, a bar of the same total height K is split in two parts: the lower part, "
       "K cm, which no collision can change, and the upper shaded part, K rel, which a collision can use. The upper "
       "part is 20, 50 and 80 percent of the bar.")

H = 2.6


@figure("m1-07-available-energy", size=(FULL, 2.7), alt=ALT)
def available(c):
    for k, (r, (a, b)) in enumerate(zip(RS, SPLIT)):
        x = 2.6 * k
        r1 = 0.22
        r2 = r1 * r ** (1 / 3)
        ball(c, (x + 0.3, H + 0.75), r1, fill=tint("accent", 0.8))
        c.arrow((x + 0.6, H + 0.75), (x + 0.95, H + 0.75), color="accent", width=style.CURVE)
        ball(c, (x + 1.15 + r2, H + 0.75), r2)
        c.label((x + 0.8, H + 0.75 + 0.45), rf"m_2/m_1 = {r:g}", pos="above")
        w = 0.8
        x0 = x + 0.4
        c.polygon([(x0, 0), (x0 + w, 0), (x0 + w, a * H), (x0, a * H)], fill=tint("muted", 0.8), color="ink",
                  width=style.CTRL)
        c.polygon([(x0, a * H), (x0 + w, a * H), (x0 + w, H), (x0, H)], fill=tint("accent", 0.35), color="accent",
                  width=style.CTRL)
        c.label((x0 + w, a * H + b * H / 2), rf"{round(100 * b)}\,\%", pos="right", gap=2)
    c.label((0.4, 0.8 * H / 2), r"K_\mathrm{cm}", pos="left")
    c.label((0.4, 0.8 * H + 0.2 * H / 2), r"K_\text{rel}", pos="left")
    c.segment((0.2, 0), (7.2, 0), color="ink", width=style.AXIS)
