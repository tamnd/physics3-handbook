"""R1, Chapter 4, fig:lrt-flash and ex:lrt-flash. The flash in two frames, each at the moment of the flash.

(a) The frame of the Earth at t = 10.0 us: the lamp at 1200 m and the rocket at vt = 1799 m.
(b) The frame of the rocket at t' = 9.50 us: the rocket at its origin, the Earth at -1708 m and the lamp, 960 m from
the Earth in this frame, at -748 m (_r1_04). Both panels use one scale, 1 unit of the drawing per km.
"""

from _r1_04 import G, T_F, T_P, X_EARTH, X_F, X_P, X_ROCKET, axis, lamp, rocket

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = 1.0e-3                        # units of the drawing per metre
YO = 0.26                         # the height of the bodies above the axis
WIN = (-2.55, 2.75, -0.7, 0.85)
US = r"\ \mu\mathrm{s}"
M = r"\ \mathrm{m}"
NUM = {"t": f"{T_F * 1e6:.1f}", "tp": f"{T_P * 1e6:.2f}", "x": f"{X_F:.0f}", "r": f"{X_ROCKET:.0f}",
       "e": f"{X_EARTH:.0f}", "l": f"{X_P:.0f}", "d": f"{X_F / G:.0f}"}
assert NUM == {"t": "10.0", "tp": "9.50", "x": "1200", "r": "1799", "e": "-1708", "l": "-748", "d": "960"}

ALT = ("Two panels, one above the other, on one scale. In the first, the frame of the Earth at t equal to 10.0 "
       "microseconds, the Earth is at 0 on the x axis, the lamp flashes at 1200 metres, and the rocket, moving to "
       "the right at 0.6 c, has reached 1799 metres. In the second, the frame of the rocket at t prime equal to 9.50 "
       "microseconds, the rocket is at 0 on the x prime axis. The Earth moves to the left at 0.6 c and is at minus "
       "1708 metres. The lamp, 960 metres from the Earth, flashes at minus 748 metres.")


def earth(c, x):
    c.circle((x, 0.0), 0.12, color="ink", width=style.VECTOR)
    c.text((x, 0.12), "Earth", pos="above", gap=3)


def mark(c, x, read):
    c.segment((x, -0.05), (x, 0.05), color="ink", width=style.VECTOR)
    c.label((x, 0.0), read, pos="below", gap=6)


@figure("r1-04-flash", size=(FULL, 3.3), panels=2, cols=1, alt=ALT)
def flash(a, b):
    for c in (a, b):
        c.view(*WIN)
    # (a) the frame of the Earth
    axis(a, -2.4, 2.55, 0.0, "x")
    earth(a, 0.0)
    mark(a, 0.0, "0")
    lamp(a, (K * X_F, YO))
    mark(a, K * X_F, NUM["x"] + M)
    rocket(a, K * X_ROCKET, YO, length=0.45, h=0.16)
    mark(a, K * X_ROCKET, NUM["r"] + M)
    a.arrow((K * X_ROCKET + 0.08, YO), (K * X_ROCKET + 0.55, YO), color="ink", width=style.VECTOR,
            label=r"0.6c", pos="above")
    a.label((-2.45, 0.62), r"t = " + NUM["t"] + US, pos="right")
    a.caption = "the frame of the Earth"
    # (b) the frame of the rocket
    axis(b, -2.4, 2.55, 0.0, "x'")
    rocket(b, 0.0, YO, length=0.45, h=0.16)
    mark(b, 0.0, "0")
    earth(b, K * X_EARTH)
    mark(b, K * X_EARTH, NUM["e"] + M)
    b.arrow((K * X_EARTH - 0.16, YO + 0.26), (K * X_EARTH - 0.6, YO + 0.26), color="ink", width=style.VECTOR,
            label=r"0.6c", pos="above")
    lamp(b, (K * X_P, YO))
    mark(b, K * X_P, NUM["l"] + M)
    ph.dimension(b, (K * X_EARTH, -0.5), (K * X_P, -0.5), NUM["d"] + M, offset=-0.0001, ext=False)
    b.label((0.6, 0.62), r"t' = " + NUM["tp"] + US, pos="right")
    b.caption = "the frame of the rocket"
