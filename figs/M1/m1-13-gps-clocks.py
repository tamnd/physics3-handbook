"""M1, Chapter 13, fig:gps-clocks. The daily gain of a GPS clock over a clock on the ground, from eq:gps-rates: the
speed (-v^2/2c^2) loses 7.21 microseconds a day, the height in the gravity of the Earth gains 45.72, and the net gain
is 38.51 microseconds a day, which light crosses in 11.5 km."""

from phb.figlib import figure, style, tint

from _m1_13 import C_LIGHT, GPS_GR, GPS_SR, Frame

ALT = ("A bar chart of the daily gain of a GPS clock over a clock on the ground, in microseconds. The first bar, for "
       "the speed of the satellite, goes down to minus 7.2. The second bar, for the height of the satellite, goes up "
       "to 45.7. The third bar, the sum, goes up to 38.5, with the note that light crosses 11.5 kilometres in that "
       "time.")

NET = GPS_SR + GPS_GR
assert abs(GPS_SR + 7.21) < 0.005 and abs(GPS_GR - 45.72) < 0.005 and abs(NET - 38.50) < 0.01
assert abs(NET * 1e-6 * C_LIGHT / 1e3 - 11.5) < 0.05


@figure("m1-13-gps-clocks", size=(3.7, 2.4), alt=ALT)
def clocks(c):
    f = Frame(c, (0, 3.6), (-10, 50), (0.0, 0.0, 5.6, 3.6))
    f.axes(xlabel="", ylabel="\\text{gain a day}\\ (\\mu\\mathrm{s})", xticks=(), yticks=[-10, 0, 10, 20, 30, 40, 50],
           xat=0.0)
    bars = ((0.7, GPS_SR, "speed", tint("muted", 0.6)), (1.8, GPS_GR, "height", tint("muted", 0.6)),
            (2.9, NET, "net", tint("accent", 0.5)))
    w = 0.32
    for x, v, name, fill in bars:
        c.path([f(x - w, 0), f(x + w, 0), f(x + w, v), f(x - w, v)], color="ink", width=style.CTRL, closed=True,
               fill=fill)
        num = f"{v:+.1f}\\ \\mu\\mathrm{{s}}"
        c.label(f(x, v), num, pos="above" if v > 0 else "below", gap=3)
        c.text(f(x, 0), name, pos="below" if v > 0 else "above", gap=3)
    c.label(f(2.9, NET / 2), "11.5\\ \\mathrm{km}", pos="center")
