"""B1, Chapter 10, fig:col-deviation, Section 4 (where the rays pile up, the second bow). The angle between a ray
that leaves a drop and the direction back toward the Sun against the point of entry b: 180 - D for one reflection
and D - 180 for two (_b1_10.ray_turn), for red light at 700 nm (solid) and violet at 400 nm (dashed), with the
index of water from _b1_10.n_water. One reflection peaks at 42.4 (red) and 40.6 (violet) degrees; two reflections
have their least values at 50.2 (red) and 53.6 (violet) degrees (_b1_10.bow). The curves of two reflections start
at 180 degrees for b = 0 and are cut at the top of the frame. The band from 42.4 to 50.2 degrees is shaded."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import bow, n_water, ray_turn

ALT = ("A graph of the angle from the direction back toward the Sun, from 0 to 90 degrees, against the point of "
       "entry b, from 0 to 1. Two lower curves, labelled one reflection, rise from 0 at b equal to 0, flatten "
       "near b equal to 0.86 and fall back toward the right edge; the solid one, red, peaks at 42.4 degrees and "
       "the dashed one, violet, at 40.6 degrees. Two upper curves, labelled two reflections, come down from the "
       "top of the graph, reach a lowest value near b equal to 0.95 and rise again; the solid one, red, bottoms "
       "at 50.2 degrees and the dashed one, violet, at 53.6 degrees. A shaded horizontal band between 42.4 and "
       "50.2 degrees is labelled no rays.")

NR, NV = n_water(700), n_water(400)
assert round(bow(NR)[2], 1) == 42.4 and round(bow(NV)[2], 1) == 40.6
assert round(bow(NR, 2)[2], 1) == 50.2 and round(bow(NV, 2)[2], 1) == 53.6
BS = [i / 400 for i in range(401)]


def one(b, n):
    return 180 - ray_turn(b, n, 1)


def two(b, n):
    return ray_turn(b, n, 2) - 180


@figure("b1-10-deviation", size=(5.0, 3.0), aspect="auto", alt=ALT)
def deviation(c):
    ph.plot_frame(c, 0, 1.0, 0, 90, x="b", y=r"\text{angle}", yunit=r"^\circ", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
                  yticks=[0, 15, 30, 45, 60, 75, 90], grid=True)
    c.region([(0, bow(NR)[2]), (1.0, bow(NR)[2]), (1.0, bow(NR, 2)[2]), (0, bow(NR, 2)[2])], color="muted", k=0.8)
    c.text((0.30, 46.3), "no rays", pos="center", halo=True)
    for n, dash in ((NR, "solid"), (NV, "dashed")):
        c.curve([(b, one(b, n)) for b in BS], color="accent", width=1.2, dash=dash)
        c.curve([(b, two(b, n)) for b in BS if two(b, n) <= 90], color="accent", width=1.2, dash=dash)
    c.text((0.42, 22), "one reflection", pos="above left", halo=True)
    c.text((0.70, 80), "two reflections", pos="left", halo=True)
    c.text((0.80, bow(NR)[2]), "red 42.4°", pos="below left", halo=True)
    c.text((0.80, bow(NR, 2)[2]), "red 50.2°", pos="above left", halo=True)
