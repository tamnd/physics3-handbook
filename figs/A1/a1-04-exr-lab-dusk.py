"""A1, Chapter 4, fig:tel-exr-lab-dusk. The simulated dusk record of exr:tel-lab-dusk: the illuminance that a model
phone reads, face up, every 4 minutes from sunset to 40 minutes after, in Ho Chi Minh City on 8 March 2027, on a log
axis, with the floor of the phone.

The record is made as that of fig:tel-lab-dusk: the Sun of _a1_01 (sunset at 18:04 local time), the model of the
dusk of Schlyter (2023) plus 0.002 lx, and the model phone, a random error of 5 percent (fixed seed 20270308) in steps
of 1 lx. The program checks it against the table of the exercise, and checks the numbers of the solution: the line
fitted to the readings from 3 to 500 lx falls a factor of 10 in 10.1 minutes, the first 0 comes at 28 minutes with the
Sun 7.7 degrees below the horizon, and the Sun goes down 14.7 degrees an hour.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_04 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

LAT, LON = k1.PLACES["Ho Chi Minh City"]
DATE = (2027, 3, 8)


def sun(h: float) -> float:
    return k1.sun_altaz(k1.jd(*DATE, h, tz=7), LAT, LON)[0]


lo, hi = 16.5, 19.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if sun(mid) > -0.833 else (lo, mid)
SUNSET = (lo + hi) / 2
RNG = np.random.default_rng(20270308)
MINS = np.arange(0, 41, 4)
READ = np.array([k.phone(k.sky_lux(sun(SUNSET + m / 60)), RNG) for m in MINS])
TABLE = [453, 223, 97, 37, 14, 5, 1, 0, 0, 0, 0]
assert READ.tolist() == TABLE and round((SUNSET - 18) * 60) == 4
SEL = (READ >= 3) & (READ <= 500)
SLOPE = np.polyfit(MINS[SEL], np.log10(READ[SEL]), 1)[0]
assert round(-1 / SLOPE, 1) == 10.1 and round(sun(SUNSET + 28 / 60), 1) == -7.7
assert round((sun(SUNSET) - sun(SUNSET + 1)), 1) == 14.7
U = np.sqrt((k.PHONE_NOISE * READ) ** 2 + (k.PHONE_STEP / math.sqrt(12)) ** 2)

ALT = ("A graph on a log scale of a simulated record, not a measurement: the illuminance read by a phone, in lux, "
       "against the minutes after sunset in Ho Chi Minh City on 8 March 2027, every 4 minutes. The dots fall from "
       "453 lux at sunset through 223, 97, 37, 14 and 5 to 1 lux at 24 minutes, close to a straight line on the log "
       "scale. From 28 to 40 minutes the phone reads 0, drawn as open circles on the bottom line, below the floor of "
       "the phone at 0.5 lux.")


@figure("a1-04-exr-lab-dusk", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exr_lab_dusk(c):
    x0, x1, y0, y1 = -2.0, 42.0, -1.4, 3.0
    ph.plot_frame(c, x0, x1, y0, y1, x="", y=r"E_\mathrm{v}", yunit="lx", xticks=[0, 8, 16, 24, 32, 40],
                  yticks=[-1, 0, 1, 2, 3], yticklabels=[r"10^{-1}", "1", "10", r"10^{2}", r"10^{3}"])
    c.text(((x0 + x1) / 2, y0), "minutes after sunset", pos="below", gap=13)
    fl = math.log10(0.5)
    c.path([(x0, fl), (x1, fl)], color="muted", width=0.6, dash="dotted")
    c.text((x1, fl), "floor of the phone, 0.5 lx", pos="above left", gap=2, color="mutedtext")
    sel = READ > 0
    r = np.where(sel, READ, 1.0)
    ph.errorbars(c, MINS[sel], np.log10(r[sel]), yerr=(U / r / math.log(10))[sel], r=1.8)
    for m in MINS[~sel]:
        c.point((m, y0 + 0.12), color="ink", r=1.8, hollow=True)
    c.text((MINS[~sel][0], y0 + 0.12), "reads 0", pos="above right", gap=4, halo=True)
