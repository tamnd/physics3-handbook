"""M1, Chapter 5, fig:hose-push. Two firefighters lean forward against the push of a fire hose."""

from phb.figlib import WIDE, figure, style, tint

from _m1_05 import HOSE_MU, HOSE_V, ground, person

ALT = ("Two firefighters hold the nozzle of a fire hose and lean forward. The water leaves the nozzle to the right "
       "at 30 m/s, and the water pushes the nozzle back to the left with about 500 N.")


@figure("m1-05-hose-push", size=(WIDE, 2.2), alt=ALT)
def hose(c):
    assert abs(HOSE_MU * HOSE_V - 500.0) < 1e-9
    ground(c, -0.6, 6.6, 0.0)
    h1 = person(c, 0.6, 0.0, h=2.2, arm=-20, lean=0.25)
    h2 = person(c, 1.8, 0.0, h=2.2, arm=-20, lean=0.25)
    # the hose: from the ground behind, through both pairs of hands, to the nozzle
    c.path([(-0.5, 0.08), (0.0, 0.2), (h1[0] - 0.1, h1[1]), (h2[0], h2[1]), (3.1, h2[1] + 0.05)],
           color="series3", width=3.0, smooth=True)
    c.polygon([(3.1, h2[1] - 0.06), (3.6, h2[1] - 0.03), (3.6, h2[1] + 0.13), (3.1, h2[1] + 0.16)], color="ink",
              fill=tint("muted", 0.5))
    y = h2[1] + 0.05
    for k in range(5):
        x = 3.75 + 0.45 * k
        c.segment((x, y + 0.03 * k), (x + 0.3, y + 0.03 * k + 0.01), color="series2", width=style.CURVE)
    c.arrow((4.0, y + 0.45), (5.3, y + 0.45), color="series2", label="v", pos="above")
    c.arrow((3.35, y - 0.35), (2.45, y - 0.35), color="series1", width=1.2, label="\\dot{m} v", pos="below")
