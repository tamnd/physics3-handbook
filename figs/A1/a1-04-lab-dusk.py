"""A1, Chapter 4, fig:tel-lab-dusk. The simulated dusk record of lab:tel-dark-sky: the illuminance that a model phone
reads, face up, every minute from sunset to 50 minutes after, in Hanoi on 7 January 2027, on a log
axis, with the model of the dusk (dashed), the straight line fitted to the readings from 3 to 500 lx, and the floor
of the phone.

The Sun is that of _a1_01 (sunset, the centre 0.833 degree below the horizon, at 17:30 local time). The model of the
dusk is the illuminance of the Sun in clear weather against its altitude, from the table of Schlyter (2023), plus
0.002 lx of starlight and airglow. The model phone reads it with a random error of 5 percent (fixed seed 20270107)
in steps of 1 lx, so that it reads 0 below 0.5 lx. The readings of 0 are drawn on the bottom line. The bar of each
reading is its uncertainty, the 5 percent and the step of 1 lx (0.29 lx, a uniform error) together. The program
checks the numbers of the text: the first 0 at 32 minutes, the Sun then 7.7 degrees below the horizon, the fit
falling a factor of 10 in 11.0 minutes, and the ends of the civil, nautical and astronomical twilights at 24.0, 51.5
and 78.6 minutes.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_04 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

LAT, LON = k1.PLACES["Hanoi"]
DATE = (2027, 1, 7)


def sun(h: float) -> float:
    """The altitude of the centre of the Sun at the local time h (hours) in Hanoi on DATE, degrees."""
    return k1.sun_altaz(k1.jd(*DATE, h, tz=7), LAT, LON)[0]


def when(f, lo: float, hi: float, target: float) -> float:
    """The time between lo and hi when the falling function f reaches target, by bisection."""
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > target else (lo, m)
    return (lo + hi) / 2


SUNSET = when(sun, 16.5, 19.0, -0.833)
RNG = np.random.default_rng(20270107)
MINS = np.arange(0, 51)
MODEL = np.array([k.sky_lux(sun(SUNSET + m / 60)) for m in MINS])
READ = np.array([k.phone(e, RNG) for e in MODEL])
FIRST0 = int(MINS[np.argmax(READ == 0)])
assert FIRST0 == 32 and not READ[MINS > FIRST0].any() and round(sun(SUNSET + FIRST0 / 60), 1) == -7.7
SEL = (READ >= 3) & (READ <= 500)
SLOPE, ICPT = np.polyfit(MINS[SEL], np.log10(READ[SEL]), 1)
assert round(-1 / SLOPE, 1) == 11.0 and SEL.sum() == 26
ENDS = [(when(lambda t: sun(SUNSET + t / 60), 0, 120, a), a) for a in (-6, -12, -18)]
assert [round(t, 1) for t, _ in ENDS] == [24.0, 51.5, 78.6]
assert int(SUNSET) == 17 and round((SUNSET - 17) * 60) == 30
U = np.sqrt((k.PHONE_NOISE * READ) ** 2 + (k.PHONE_STEP / math.sqrt(12)) ** 2)

ALT = ("A graph on a log scale of the illuminance read by a model phone, in lux, against the minutes after sunset in "
       "Hanoi on 7 January 2027, from sunset to 50 minutes after. These are simulated readings, not measurements. The "
       "dots fall from about 430 lux at sunset to 1 lux at 30 minutes, close to a straight line on the log scale that "
       "falls a factor of 10 every 11 minutes. From 32 minutes on the phone reads 0, drawn as open circles on the "
       "bottom line, below the floor of the phone at 0.5 lux. A dashed curve, the model of the dusk, goes on down to "
       "about 0.003 lux at 90 minutes, the light of the stars and the airglow. Marks at 24, 52 and 79 minutes show the"
       " Sun 6, 12 and 18 degrees below the horizon.")


@figure("a1-04-lab-dusk", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def lab_dusk(c):
    x0, x1, y0, y1 = -2.0, 90.0, -3.4, 3.6
    ph.plot_frame(c, x0, x1, y0, y1, x="", y=r"E_\mathrm{v}", yunit="lx", xticks=[0, 10, 20, 30, 40, 50, 60,
                  70, 80, 90], yticks=[-3, -2, -1, 0, 1, 2, 3],
                  yticklabels=[r"10^{-3}", r"10^{-2}", r"10^{-1}", "1", "10", r"10^{2}", r"10^{3}"])
    c.text(((x0 + x1) / 2, y0), "minutes after sunset", pos="below", gap=13)
    ts = np.linspace(x0, x1, 401)
    c.path([(t, math.log10(k.sky_lux(sun(SUNSET + t / 60)))) for t in ts], color="ink", width=0.8, dash="dashed")
    c.path([(0, ICPT), (31, ICPT + 31 * SLOPE)], color="accent", width=1.2)
    fl = math.log10(0.5)
    c.path([(x0, fl), (x1, fl)], color="muted", width=0.6, dash="dotted")
    c.text((x1, fl), "floor of the phone, 0.5 lx", pos="above left", gap=2, color="mutedtext")
    c.text((x1, math.log10(k.sky_lux(-18))), "stars and airglow", pos="below left", gap=3, color="mutedtext")
    for t, a in ENDS:
        c.path([(t, y1 - 0.5), (t, y1)], color="muted", width=0.5)
        c.text((t, y1), f"Sun at {a}°", pos="above", gap=1.5)
    sel = READ > 0
    lg = np.log10(np.where(sel, READ, 1.0))
    err = np.where(sel, U / np.where(sel, READ, 1.0) / math.log(10), 0)
    ph.errorbars(c, MINS[sel], lg[sel], yerr=err[sel], r=1.2, cap=2.0)
    for m in MINS[~sel]:
        c.point((m, y0 + 0.12), color="ink", r=1.2, hollow=True)
    c.text((FIRST0, y0 + 0.12), "reads 0", pos="above right", gap=4, halo=True)
    lx, ly = 52.0, 2.3
    for i, (col, dash, w, name) in enumerate((("accent", "solid", 1.2, "fit to the readings"),
                                              ("ink", "dashed", 0.8, "model of the dusk"))):
        c.path([(lx, ly - 0.55 * i), (lx + 6, ly - 0.55 * i)], color=col, width=w, dash=dash)
        c.text((lx + 6, ly - 0.55 * i), name, pos="right", gap=3)
