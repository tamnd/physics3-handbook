"""M1, Chapter 8, fig:misconception-heavier-rolls-faster. The time to roll L = 1 m from rest down a slope of 10 degrees,
t = sqrt(2 L (1 + beta)/(g sin theta)), for solid balls (beta = 0.4) and thin rings (beta = 1) of several masses and
radii. The mass and the radius do not enter: every ball takes 1.28 s and every ring 1.53 s."""

from _m1_08 import Frame, race_time, wheel

from phb.figlib import WIDE, figure, style

BODIES = [  # kind, mass kg, radius m
    ("ball", 0.005, 0.008), ("ball", 0.14, 0.026), ("ball", 0.5, 0.025), ("ball", 7.0, 0.11),
    ("ring", 0.05, 0.05), ("ring", 0.5, 0.15), ("ring", 2.0, 0.3), ("ring", 6.0, 0.3),
]
BETA = {"ball": 0.4, "ring": 1.0}


def t_roll(kind, m, r):
    # I_cm = beta M R^2, so the mass and the radius cancel in a = g sin(theta)/(1 + I_cm/(M R^2)).
    return race_time(BETA[kind] * m * r ** 2 / (m * r ** 2))


assert all(abs(t_roll(k, m, r) - race_time(BETA[k])) < 1e-12 for k, m, r in BODIES)
assert abs(race_time(0.4) - 1.282) < 1e-3 and abs(race_time(1.0) - 1.532) < 1e-3

ALT = ("A graph of the time to roll 1 m down a slope of 10 degrees, from 1.0 to 1.7 s, for eight bodies drawn as "
       "small icons along the bottom with their masses: four solid balls, a marble of 0.005 kg, a snooker ball of "
       "0.14 kg, a steel ball of 0.5 kg and a bowling ball of 7 kg, and four rings of different sizes and masses. "
       "All four balls have dots at the same height, 1.28 s, on one dashed line, and all four rings at 1.53 s on a "
       "second dashed line.")


@figure("m1-08-misconception-heavier-rolls-faster", size=(WIDE, 2.2), alt=ALT)
def heavier(c):
    f = Frame(c, (0, 9), (1.0, 1.7), (0, 0, 5.8, 2.6))
    f.axes(xlabel="", ylabel=r"t\ (\mathrm{s})", xticks=(), yticks=(1.2, 1.4, 1.6), xat=1.0)
    for kind, y, col in (("ball", race_time(0.4), "series1"), ("ring", race_time(1.0), "series2")):
        c.segment(f(0.3, y), f(8.7, y), color=col, width=style.CTRL, dash="dashed")
    base = f(0, 1.0)[1] - 0.3 - 1.2 * max(r for _, _, r in BODIES) - 0.08
    c.label((f(0, 1.0)[0], base), r"m\ (\mathrm{kg})", pos="left", size="footnotesize")
    for i, (kind, m, r) in enumerate(BODIES):
        x = i + 0.6 + (0.4 if kind == "ring" else 0)
        col = "series1" if kind == "ball" else "series2"
        c.point(f(x, t_roll(kind, m, r)), color=col, r=2.2)
        p = f(x, 1.0)
        rr = 0.04 + 0.6 * r
        wheel(c, (p[0], p[1] - 0.12 - rr), rr, kind=kind)
        c.label((p[0], base), rf"{m:g}", pos="center", size="footnotesize")
    c.text(f(2.3, race_time(0.4)), "balls", pos="above", color="series1")
    c.text(f(6.7, race_time(1.0)), "rings", pos="above", color="series2")
