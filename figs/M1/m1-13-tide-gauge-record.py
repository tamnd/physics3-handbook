"""M1, Chapter 13, fig:tide-gauge-record. (a) The hourly height of the sea at Boston (NOAA station 8443970) in
January 2025, against mean sea level, with the times of the phases of the Moon (US Naval Observatory). (b) The range
of each lunar day of 24.84 h, from the highest to the lowest water, with error bars of one sigma."""

from phb.figlib import FULL, figure, style

from _m1_13 import PHASES_2025, Frame, boston, daily_ranges

ALT = ("Top: the height of the sea at Boston over January 2025, a dense wave of two highs and two lows a day between "
       "about minus 1.9 and plus 2.1 metres; the wave is tallest near the full moon of 13 January and the new moon "
       "of 29 January and smallest near the quarters. Bottom: the range of each day, from about 2.2 metres near the "
       "last quarter to 3.7 metres at the full moon.")

MARK = {"new": "\\text{new}", "full": "\\text{full}", "first quarter": "\\text{first q.}",
        "last quarter": "\\text{last q.}"}


@figure("m1-13-tide-gauge-record", size=(FULL, 3.5), panels=2, cols=1, share=False, alt=ALT)
def record(a, b):
    hs, zs, _ = boston()
    assert len(hs) == 744 and abs(min(zs) + 1.902) < 1e-9 and abs(max(zs) - 2.073) < 1e-9
    f = Frame(a, (0, 31), (-2.2, 2.4), (0.0, 0.0, 10.0, 2.2))
    f.axes(xlabel="t\\,(\\mathrm{d})", ylabel="\\text{height}\\,(\\mathrm{m})", xticks=[0, 5, 10, 15, 20, 25, 30],
           yticks=[-2, -1, 0, 1, 2], xat=-2.2, ylabelpos="left")
    a.curve(f.pts([h / 24 for h in hs], zs), width=style.CTRL)
    for t, k in PHASES_2025:
        a.path([f(t, -2.2), f(t, 2.4)], color="ink", width=style.CTRL, dash="dashed")
        a.label(f(t, 2.4), MARK[k], pos="above", gap=2)
    a.caption = "the height of the sea, hour by hour"
    r = daily_ranges()
    assert len(r) == 29
    g = Frame(b, (0, 31), (2.0, 3.9), (0.0, 0.0, 10.0, 1.9))
    g.axes(xlabel="t\\,(\\mathrm{d})", ylabel="\\text{range}\\,(\\mathrm{m})", xticks=[0, 5, 10, 15, 20, 25, 30],
           yticks=[2.0, 2.5, 3.0, 3.5], xat=2.0, ylabelpos="left")
    for t, k in PHASES_2025:
        b.path([g(t, 2.0), g(t, 3.9)], color="ink", width=style.CTRL, dash="dashed")
    for t, z, s in r:
        g.errbar(t, z, sy=s, color="accent")
        b.point(g(t, z), color="accent", r=1.8)
    top = max(r, key=lambda x: x[1])
    low = min(r, key=lambda x: x[1])
    assert abs(top[1] - 3.717) < 0.001 and abs(top[0] - 12.94) < 0.01
    assert abs(low[1] - 2.160) < 0.001 and abs(low[0] - 23.29) < 0.01
    b.caption = "the range of each lunar day"
