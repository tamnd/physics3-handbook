"""R1, Chapter 1, fig:gal-carts and ex:gal-carts. One perfectly inelastic collision in two frames.

A 1.0 kg cart at 2.0 m/s hits a 2.0 kg cart at rest; they stick and move on at 2/3 m/s. (a) The frame of the track.
(b) A frame moving at 1.0 m/s: 1.0 and -1.0 m/s before, -1/3 m/s after. Bars at the right of each panel give the
momentum before and after: 2.0 kg m/s in (a), -1.0 kg m/s in (b), equal before and after in each.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M1, M2 = 1.0, 2.0
K = 0.5                           # drawing units per m/s of the arrows
B = 0.4                           # drawing units per kg m/s of the bars


def case(u1: float, u2: float):
    w = (M1 * u1 + M2 * u2) / (M1 + M2)
    return w, M1 * u1 + M2 * u2, (M1 + M2) * w


CASES = [(2.0, 0.0), (1.0, -1.0)]
assert round(case(*CASES[0])[0], 2) == 0.67 and round(case(*CASES[1])[0], 2) == -0.33
assert abs(case(*CASES[0])[1] - 2.0) < 1e-12 and abs(case(*CASES[1])[1] + 1.0) < 1e-12
assert all(abs(case(*u)[1] - case(*u)[2]) < 1e-12 for u in CASES)

ALT = ("Two panels, one above the other, each with a row before and a row after a collision on a track. In the "
       "first, in the frame of the track, a cart of 1.0 kilogram at 2.0 metres per second moves toward a cart of 2.0"
       " kilograms at rest, and after the collision the two move together at 0.67 metres per second. In the second, "
       "in a frame moving at 1.0 metre per second, the carts move at 1.0 and minus 1.0 metres per second before and "
       "together at minus 0.33 after. To the right of each panel two equal bars give the momentum before and after: "
       "2.0 kilogram metres per second in the first panel, minus 1.0 in the second, pointing down.")


def velocity(c, p, u, txt, y):
    if abs(u) < 1e-12:
        c.text((p, y), "at rest", pos="center")
        return
    c.arrow((p, y), (p + K * u, y), color="accent", width=1.1)
    c.label((p + K * u / 2, y), txt, pos="above", color="accent")


def panel(c, u1, u2, labels):
    w, p0, p1 = case(u1, u2)
    ya = -1.75                    # the track of the row after
    for y in (0.0, ya):
        ph.ground(c, -0.3, 4.4, y)
    ph.cart(c, (0.7, 0.0), 1.0, 0.45, label=r"1.0\ \mathrm{kg}", color="muted")
    ph.cart(c, (3.0, 0.0), 1.4, 0.5, label=r"2.0\ \mathrm{kg}", color="muted")
    velocity(c, 0.7, u1, labels[0], 0.95)
    velocity(c, 3.0, u2, labels[1], 1.0)
    ph.cart(c, (1.6, ya), 1.0, 0.45, color="muted")
    ph.cart(c, (2.8, ya), 1.4, 0.5, color="muted")
    velocity(c, 2.2, w, labels[2], ya + 1.0)
    c.text((-0.4, 0.3), "before", pos="left")
    c.text((-0.4, ya + 0.3), "after", pos="left")
    # the bars of momentum, well to the right of the tracks
    base = -0.6
    c.segment((5.0, base), (7.0, base), color="ink", width=style.AXIS)
    for x, p, word in ((5.5, p0, "before"), (6.5, p1, "after")):
        c.polygon([(x - 0.16, base), (x + 0.16, base), (x + 0.16, base + B * p), (x - 0.16, base + B * p)],
                  color="ink", width=style.CONSTR, fill=tint("accent", 0.55))
        c.text((x, base + B * p if p < 0 else base), word, pos="below", size="footnotesize")
    c.label((6.0, base + B * max(p0, 0) + 0.1), labels[3], pos="above")


@figure("r1-01-carts", size=(FULL, 3.6), panels=2, cols=1, alt=ALT)
def carts(a, b):
    panel(a, *CASES[0], (r"2.0\ \mathrm{m/s}", "", r"0.67\ \mathrm{m/s}", r"p = 2.0\ \mathrm{kg\,m/s}"))
    a.caption = "frame of the track"
    panel(b, *CASES[1], (r"1.0\ \mathrm{m/s}", r"-1.0\ \mathrm{m/s}", r"-0.33\ \mathrm{m/s}",
                         r"p = -1.0\ \mathrm{kg\,m/s}"))
    b.caption = "frame moving at 1.0 m/s"
