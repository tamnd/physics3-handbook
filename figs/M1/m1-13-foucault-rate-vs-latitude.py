"""M1, Chapter 13, fig:foucault-rate-vs-latitude. The rate Omega sin(lambda) at which the plane of a Foucault pendulum
turns, in degrees an hour, against the latitude, positive (clockwise seen from above) in the north. The points mark
Paris (48.85 N), Hanoi (21.03 N), Ho Chi Minh City (10.78 N, 2.813 degrees an hour, once in 127.97 h) and
Sydney (33.9 S)."""

from phb.figlib import figure

from _m1_13 import OMEGA_DEG_H, Frame, foucault_rate

ALT = ("A graph of the turn rate of a Foucault pendulum in degrees an hour against the latitude from 90 degrees "
       "south to 90 degrees north. The curve is a sine: 15.04 at the North Pole, zero at the equator and minus "
       "15.04 at the South Pole. Points mark Paris at 11.33, Hanoi at 5.40, Ho Chi Minh City at 2.81 and Sydney "
       "at minus 8.39. Positive rates are clockwise seen from above, negative rates anticlockwise.")

CITIES = [("Paris", 48.85, 11.33, "above left"), ("Hanoi", 21.03, 5.40, "above left"),
          ("Ho Chi Minh City", 10.78, 2.81, "right"), ("Sydney", -33.9, -8.39, "below right")]


@figure("m1-13-foucault-rate-vs-latitude", size=(3.75, 2.7), alt=ALT)
def rate(c):
    assert abs(OMEGA_DEG_H - 15.04) < 0.005
    for _, lat, r, _ in CITIES:
        assert abs(foucault_rate(lat) - r) < 0.005, (lat, foucault_rate(lat))
    f = Frame(c, (-90, 90), (-16, 16), (0.0, 0.0, 5.6, 3.6))
    f.axes(xlabel="\\lambda\\,(^\\circ)", ylabel="\\Omega\\sin\\lambda\\,(^\\circ/\\mathrm{h})",
           xticks=[-90, -60, -30, 0, 30, 60, 90], yticks=[-15.04, -10, -5, 0, 5, 10, 15.04], xat=-16, yat=-90,
           yticklabels=["-15.04", "-10", "-5", "0", "5", "10", "15.04"])
    c.curve(f.fn(foucault_rate, -90, 90))
    for name, lat, r, pos in CITIES:
        c.point(f(lat, r), color="accent", r=2.2)
        c.label(f(lat, r), name, pos=pos, math=False, gap=3)
    c.text(f(-45, 11), "clockwise", color="mutedtext")
    c.text(f(45, -11), "anticlockwise", color="mutedtext")
