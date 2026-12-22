"""B1, Chapter 3, fig:bnc-lab-record, Section 6 (the squash ball lab). This is a SIMULATED record, not a measurement:
the click times below come from a model, rounded to 1 ms, and the figure and the text use the same times. The
analysis is the one of the text. Each interval tau_n between two clicks is the flight after the bounce n.
e_n = tau_(n+1)/tau_n is the coefficient of restitution of the bounce n + 1, at the speed of impact v_n = g tau_n / 2.
Its error bar is sigma_en = (sigma/tau_n) sqrt(1 + (1 + e_n)^2 + e_n^2) with sigma = 1 ms (eq:e-uncertainty). The
first bounce gives e_0 = tau_1 sqrt(g/(8 h_0)) (eq:bnc-e-first-interval), from h_0 = 1.00 m, at
v_0 = sqrt(2 g h_0) = 4.43 m/s. Its error bar is e_0 sqrt(2 (sigma/tau_1)^2 + (sigma_h/(2 h_0))^2), from two click
times and sigma_h = 5 mm. (a) e_n and e_0 against the speed of impact for the cold (5 C), room (22 C) and warm
(45 C) ball, in the series colours; the e_0 points are hollow. (b) e_0 against the temperature of the ball. The
asserts check the numbers of the text."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

G, H0, SIG, SIGH = 9.81, 1.00, 1e-3, 5e-3
CLICKS = {"cold": (5, [0, 0.272, 0.363, 0.392]),
          "room": (22, [0, 0.344, 0.484, 0.543]),
          "warm": (45, [0, 0.487, 0.763, 0.918, 1.009, 1.061, 1.090])}
COLORS = {"cold": "series1", "room": "series2", "warm": "series3"}
V0 = math.sqrt(2 * G * H0)


def analyse(ts):
    tau = [b - a for a, b in zip(ts, ts[1:])]
    en = [b / a for a, b in zip(tau, tau[1:])]
    vn = [G * t / 2 for t in tau[:-1]]
    sn = [SIG / t * math.sqrt(1 + (1 + e) ** 2 + e * e) for t, e in zip(tau, en)]
    e0 = tau[0] * math.sqrt(G / (8 * H0))
    rel = math.hypot(math.sqrt(2) * SIG / tau[0], SIGH / (2 * H0))
    return dict(tau=tau, en=en, vn=vn, sn=sn, e0=e0, s0=e0 * rel, rel=rel)


DATA = {k: dict(analyse(ts), T=T) for k, (T, ts) in CLICKS.items()}
assert round(V0, 2) == 4.43
assert [round(DATA[k]["e0"], 3) for k in ("cold", "room", "warm")] == [0.301, 0.381, 0.539]
W = DATA["warm"]
assert [round(e, 4) for e in W["en"]] == [0.5667, 0.5616, 0.5871, 0.5714, 0.5577]
assert [round(v, 3) for v in W["vn"]] == [2.389, 1.354, 0.760, 0.446, 0.255]
C = DATA["cold"]
assert round(math.sqrt(2) * SIG / C["tau"][0], 4) == 0.0052
assert round(C["rel"], 4) == 0.0058 and round(SIGH / (2 * H0), 4) == 0.0025
assert all(round(d["s0"], 3) == 0.002 for d in DATA.values())
assert [round(-2 * math.log(DATA[k]["e0"]) / math.pi, 3) for k in ("cold", "room", "warm")] == [0.764, 0.614, 0.393]
assert round(C["e0"] ** 2, 2) == 0.09 and round(W["e0"] ** 2, 2) == 0.29
assert all(e > W["e0"] for e in W["en"]) and all(e > d["e0"] for d in DATA.values() for e in d["en"])

ALT = ("Two graphs. The left graph shows e, from 0.2 to 0.7, against the speed v in metres per second, from 0 to 5, "
       "for three balls in three colours. The warm ball has five dots with error bars, between 0.56 and 0.59, from "
       "0.25 to 2.4 m/s. The room ball has two dots, near 0.42 at 0.7 m/s and 0.41 at 1.7 m/s, and the cold ball two "
       "dots, near 0.32 at 0.45 m/s and 0.33 at 1.3 m/s. The error bars are longer at the lower speeds. At 4.43 m/s "
       "three hollow dots, labelled warm, room and cold, sit lower than the other dots of the same colour: near 0.54, "
       "0.38 and 0.30. The right graph shows e 0 against the temperature in degrees Celsius, from 0 to 50: cold near "
       "0.30 at 5, room near 0.38 at 22 and warm near 0.54 at 45.")


@figure("b1-03-lab-record", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def lab_record(a, b):
    ph.plot_frame(a, 0, 5, 0.2, 0.7, x="v", xunit="m/s", y="e", xticks=[0, 1, 2, 3, 4, 5],
                  yticks=[0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    for k, d in DATA.items():
        col = COLORS[k]
        ph.errorbars(a, d["vn"], d["en"], yerr=d["sn"], color=col)
        ph.errorbars(a, [V0], [d["e0"]], yerr=[d["s0"]], color=col, hollow=True)
    a.text((4.43, DATA["warm"]["e0"] + 0.02), "warm", pos="above", color=COLORS["warm"])
    a.text((4.43, DATA["room"]["e0"] + 0.02), "room", pos="above", color=COLORS["room"])
    a.text((4.43, DATA["cold"]["e0"] - 0.02), "cold", pos="below", color=COLORS["cold"])
    a.caption = "against the speed of impact"
    ph.plot_frame(b, 0, 50, 0.2, 0.7, x="T", xunit=r"^\circ\mathrm{C}", y="e_0", xticks=[0, 10, 20, 30, 40, 50],
                  yticks=[0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    for k, d in DATA.items():
        ph.errorbars(b, [d["T"]], [d["e0"]], yerr=[d["s0"]], color=COLORS[k])
        side = -2 if k == "warm" else 2
        b.text((d["T"] + side, d["e0"]), k, pos="left" if k == "warm" else "right", color=COLORS[k])
    b.caption = "against the temperature"
