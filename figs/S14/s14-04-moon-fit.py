"""S14, Chapter 4, fig:ffa-moon-fit. The height fallen from rest against the time, on the Moon and on the Earth.

The filled point: the hammer of Apollo 15, h = 1.131 m in t = 1.200 s (data/S14/apollo15-hammer-feather), with the
uncertainties of the book: one frame at each end of the count of 36 frames (2/30 s) and 0.1 hammer length (0.039 m).
The solid curve h = g_M t^2 / 2 with g_M = 2h/t^2 = 1.571 m/s^2 goes through the point. The dashed curve has the value
of the NASA Moon Fact Sheet, 1.62 m/s^2 (Williams 2024). The steep curve has g = 9.81 m/s^2. The open point is the
height of about 1.6 m of the Apollo 15 Preliminary Science Report, at the same time.
"""

from _s14_04b import (APOLLO_DL, APOLLO_DN, APOLLO_G, APOLLO_H, APOLLO_HAMMER, APOLLO_RATE, APOLLO_REPORT_H,
                      APOLLO_T, G_EARTH, G_MOON, fall)

from phb.figlib import figure, style
from phb.figlib import physics as ph

DT = APOLLO_DN / APOLLO_RATE              # the half width of the interval of t, 2 frames
DH = APOLLO_DL * APOLLO_HAMMER
assert f"{DT:.4f} {DH:.3f}" == "0.0667 0.039"

ALT = ("A graph of the height fallen h in metres, from 0 to 1.8, against the time t in seconds, from 0 to 1.5. A "
       "steep curve marked Earth rises from the origin and reaches 1.8 m before 0.7 s. A solid curve marked 1.57 m/s "
       "squared rises slowly and passes through a filled point at 1.20 s and 1.13 m, which has error bars in both "
       "directions. A dashed curve marked 1.62 m/s squared lies close to it and passes through the error bars. An "
       "open point at 1.20 s and 1.6 m lies well above both curves.")


@figure("s14-04-moon-fit", size=(5.1, 2.5), aspect="auto", alt=ALT)
def moon_fit(c):
    f = ph.Frame(c, (0, 1.5), (0, 1.8))
    f.axes("t", "h", "s", "m", xticks=[0, 0.5, 1.0, 1.5], yticks=[0, 0.5, 1.0, 1.5],
           xticklabels=["0", "0.5", "1.0", "1.5"], yticklabels=["0", "0.5", "1.0", "1.5"], over=(0.06, 0.08))
    f.curve(lambda t: fall(G_EARTH, t), 0, (2 * 1.8 / G_EARTH) ** 0.5, color="ink", width=style.CURVE)
    f.curve(lambda t: fall(G_MOON, t), 0, 1.47, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda t: fall(APOLLO_G, t), 0, 1.5, color="accent")
    f.errorbars([APOLLO_T], [APOLLO_H], xerr=DT, yerr=DH, color="accent", r=2.0)
    f.errorbars([APOLLO_T], [APOLLO_REPORT_H], color="ink", r=2.0, hollow=True)
    c.text(f(0.5, fall(G_EARTH, 0.5)), "Earth", pos="left", gap=4)
    c.label(f(1.35, fall(APOLLO_G, 1.35)), r"1.57\,\mathrm{m/s^2}", pos="below right", color="accent", gap=3)
    c.label(f(1.47, fall(G_MOON, 1.47)), r"1.62\,\mathrm{m/s^2}", pos="above left", gap=3)
    c.text(f(APOLLO_T, APOLLO_REPORT_H), "1.6 m of the report", pos="left", gap=5)
    c.text(f(APOLLO_T, APOLLO_H), "Apollo 15", pos="above left", gap=7, color="accent")
