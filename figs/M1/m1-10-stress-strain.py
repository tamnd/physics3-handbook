"""M1, Chapter 10, fig:stress-strain. A sketch of the stress against the strain for a bar of mild steel in tension,
with typical values: a straight elastic part of slope E = 200 GPa up to the yield point near 250 MPa (strain 0.125
percent), a plateau of yield to 2 percent, hardening to the largest stress near 400 MPa at 15 percent, then the neck
and the break near 25 percent. The shape after the yield point is a smooth sketch, not a measured curve. The small
panel stretches the strain axis 50 times to show the elastic part."""

from _m1_04 import Frame

from phb.figlib import HALF, figure, style

E = 200e3          # MPa
SY, SU = 250.0, 400.0
EY = SY / E * 100  # the strain at the yield point, percent
assert abs(EY - 0.125) < 1e-12
E1, E2, E3 = 2.0, 15.0, 25.0     # the end of the plateau, the largest stress, the break (percent)


def stress(e):
    """The sketched stress (MPa) at the strain e (percent)."""
    if e <= EY:
        return E * e / 100
    if e <= E1:
        return SY
    if e <= E2:
        u = (e - E1) / (E2 - E1)
        return SY + (SU - SY) * (1 - (1 - u) ** 2)
    u = (e - E2) / (E3 - E2)
    return SU - 80.0 * u ** 2


assert abs(stress(E2) - SU) < 1e-9 and abs(stress(E1) - SY) < 1e-9 and abs(stress(EY) - SY) < 1e-9

ALT = ("A graph of stress, in megapascals from 0 to 450, against strain, in percent from 0 to 25. The curve rises "
       "straight up at the left edge to 250 megapascals, the yield point, runs level to 2 percent, then rises in a "
       "smooth hump to 400 megapascals near 15 percent, falls a little and ends at a break near 25 percent. A small "
       "panel shows the first 0.4 percent of strain: a straight line of slope 200 gigapascals up to 250 megapascals "
       "at 0.125 percent, then level.")


@figure("m1-10-stress-strain", size=(HALF * 1.6, 2.6), alt=ALT)
def stress_strain(c):
    f = Frame(c, (0, 27), (0, 450), (0, 0, 5.0, 3.2))
    f.axes(xlabel="\\varepsilon\\,(\\%)", ylabel="\\sigma\\,(\\mathrm{MPa})", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[0, 100, 200, 300, 400], grid=False)
    c.curve(f.fn(stress, 0, E3, 600))
    c.point(f(E3, stress(E3)), color="accent", r=2.0)
    c.text(f(E3, stress(E3)), "breaks", pos="below", color="accent")
    c.text(f(E2, SU), "largest stress", pos="above", color="accent")
    c.text(f(E1, SY), "yield", pos="below right", color="accent")
    # the small panel: the elastic part on a stretched scale
    g = Frame(c, (0, 0.4), (0, 300), (2.4, 0.65, 4.4, 1.8))
    g.axes(xlabel="", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4], xticklabels=["0", "", "0.2", "", "0.4"],
           yticks=[0, 250], grid=False, over=0.15)
    c.curve(g.fn(stress, 0, 0.4, 400))
    c.text(g(0.07, 140), "elastic", pos="right", color="accent")   # next to the straight part
    c.label(g(0.2, 0), "\\varepsilon\\,(\\%)", pos="below", gap=14, size="footnotesize")
