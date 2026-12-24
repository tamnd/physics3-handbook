"""A1, Chapter 12, fig:bbg-temp-time. The temperature of the radiation against the time since the Big Bang, both on
log scales, from 1 s to today. The curve is T = T0 / a(t) with a(t) from a numerical integration of the Friedmann
equation for radiation plus matter plus a cosmological constant, dt = da / (a H(a)),
H = H0 sqrt(Omega_r a^-4 + Omega_m a^-3 + Omega_Lambda), with H0 = 67.4 km/s/Mpc, Omega_m = 0.315,
Omega_Lambda = 0.685, Omega_r = 9.1e-5 (planck2020) and T0 = 2.7255 K (fixsen2009); see age() in _a1_12.py. Before
about 10 s the line is a sketch (the annihilation of electrons and positrons is left out).

The marks, all read off the model and checked below:
- helium forms: T = 1e9 K at 178 s, about 3 minutes;
- matter equals radiation: a = Omega_r / Omega_m (z = 3460), t = 49 600 yr, about 50 000 yr, T = 9400 K
  (planck2020 has z_eq = 3387, which in this model is 51 200 yr);
- the light is set free: T = 3000 K at 366 000 yr, about 370 000 yr (z = 1090, planck2020, comes at 372 000 yr);
- the first stars: about 200 Myr (the time is a round estimate, not from the model); the model gives z = 18.4 and
  T = 53 K then;
- today: 13.79 Gyr, T0 = 2.73 K.
The slopes: T goes as t^(-1/2) while radiation rules and as t^(-2/3) while matter rules.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

AGE = float(s.age(1.0))
assert abs(AGE / s.GYR - 13.79) < 0.01, AGE / s.GYR
T_HE = float(s.age(s.T0 / 1e9))
assert abs(T_HE - 178) < 2, T_HE
A_EQ = s.a_equality()
T_EQ = float(s.age(A_EQ))
assert abs(T_EQ / s.YEAR - 49600) < 300 and abs(s.T0 / A_EQ - 9434) < 5, T_EQ / s.YEAR
assert abs(float(s.age(1 / 3388)) / s.YEAR - 51200) < 500
T_REC = float(s.age(s.T0 / 3000))
assert abs(T_REC / s.YEAR - 366000) < 2000, T_REC / s.YEAR
assert abs(float(s.age(1 / 1091)) / s.YEAR - 372000) < 2000
T_STARS = 200e6 * s.YEAR
A_STARS = float(s.a_at(T_STARS))
assert abs(1 / A_STARS - 1 - 18.4) < 0.1 and abs(s.T0 / A_STARS - 53) < 1, 1 / A_STARS - 1
# the slopes, d log T / d log t, early and in the matter era
sl_r = (math.log10(s.T0 / float(s.a_at(10.0))) - math.log10(s.T0 / float(s.a_at(1000.0)))) / -2
sl_m = (math.log10(s.T0 / float(s.a_at(1e15))) - math.log10(s.T0 / float(s.a_at(1e16)))) / -1
assert abs(sl_r + 0.5) < 0.01 and abs(sl_m + 2 / 3) < 0.02, (sl_r, sl_m)


def lt(x: float) -> float:
    """log10 T at the time 10^x s."""
    return math.log10(s.T0 / float(s.a_at(10 ** x)))


XR, YR = (0.0, 18.0), (-2.0, 10.5)
MIN, DAY, YR_S = 60.0, 86400.0, s.YEAR
TICKS = [(1.0, "1 s"), (MIN, "1 min"), (DAY, "1 day"), (YR_S, "1 yr"), (1e3 * YR_S, "1000 yr"),
         (1e6 * YR_S, "1 Myr"), (1e9 * YR_S, "1 Gyr")]
EVENTS = [  # time (s), T, label lines, label position
    (T_HE, 1e9, ["helium forms", "3 min, $10^{9}$ K"], "above right"),
    (T_EQ, s.T0 / A_EQ, ["matter = radiation", "50 000 yr"], "below left"),
    (T_REC, 3000.0, ["light set free", "370 000 yr, 3000 K"], "above right"),
    (T_STARS, s.T0 / A_STARS, ["first stars", "200 Myr"], "low left"),  # under the curve, clear of "today"
    (AGE, s.T0, ["today", "13.8 Gyr, 2.73 K"], "below left"),
]

ALT = ("A graph on log scales of the temperature of the radiation, from a hundredth of a kelvin to 10 to the 10 K, "
       "against the time since the Big Bang, from 1 second to 13.8 billion years, with ticks at 1 second, 1 minute, "
       "1 day, 1 year, 1000 years, 1 million years and 1 billion years. The temperature falls along a nearly "
       "straight line, a little more steeply after matter takes over. Dots on the line mark: helium forms at 3 "
       "minutes and 10 to the 9 K; matter equals radiation at 50 000 years; the light is set free at 370 000 "
       "years and 3000 K; the first stars at 200 million years; and today at 13.8 billion years and 2.73 K.")


@figure("a1-12-temp-time", size=(FULL + 0.05, 3.0), aspect="auto", alt=ALT)
def temp_time(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.5, 4.6))
    f.axes("t", "T", "", "K", xticks=[math.log10(t) for t, _ in TICKS], xticklabels=[""] * len(TICKS),
           yticks=[-2, 0, 2, 4, 6, 8, 10], yticklabels=[r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}", r"10^{8}",
                                                               r"10^{10}"])
    for t, name in TICKS:
        c.text(f(math.log10(t), YR[0]) + (0, -0.12), name, pos="below", size="footnotesize")
    f.curve(lt, XR[0], math.log10(AGE), color="accent", n=400)
    for t, temp, lines, pos in EVENTS:
        p = f(math.log10(t), math.log10(temp))
        c.point(p, color="ink", r=2.0)
        dx = 0.15 if "right" in pos else (-0.55 if pos == "low left" else -0.15)
        dy = 0.62 if "above" in pos else (-0.2 if pos == "low left" else -0.28)
        side = "right" if "right" in pos else "left"
        for k, line in enumerate(lines):
            q = p + (dx, dy - 0.36 * k)
            c.text(q, line, pos=side, size="footnotesize")
    c.label(f(3.5, lt(3.5)) + (0.0, -0.55), r"T\propto t^{-1/2}", pos="below right", size="footnotesize",
            color="muted")
    c.label(f(15.0, lt(15.0)) + (0.1, 0.25), r"T\propto t^{-2/3}", pos="above right", size="footnotesize",
            color="muted")
