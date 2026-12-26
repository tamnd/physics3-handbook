"""B1, Chapter 11, fig:wth-bottle, Section 4 (clouds and fog). The cloud in a bottle (ex:wth-bottle), drawn in three
steps with the same scale: (a) warm water, a little smoke and saturated air at room pressure, 101.3 kPa and 25 °C;
(b) squeezed and held at 106.3 kPa until the air is back at 25 °C; (c) released fast to 101.3 kPa, so that the air
cools to T (101.3/106.3)^(2/7) = 20.9 °C, below its dew point 24.2 °C, and a mist forms. Not to scale."""

from phb.figlib import figure

T2 = 298.15 * (101.3 / 106.3) ** (2 / 7) - 273.15
assert round(T2, 1) == 20.9

ALT = ("Three drawings of the same plastic bottle with a cap, a little water in the bottom and specks of smoke in "
       "the air. Under each are a pressure and a temperature. (a) Start: 101.3 kPa, 25 °C. (b) Squeezed: two "
       "arrows press in on the sides, 106.3 kPa, 25 °C. (c) Released: the bottle is grey with mist, "
       "101.3 kPa, 20.9 °C.")

DROPS = [(-0.55, 0.9), (0.05, 0.85), (0.5, 1.05), (-0.25, 1.3), (0.3, 1.5), (-0.6, 1.7), (0.0, 1.75),
         (0.55, 2.0), (-0.35, 2.15), (0.2, 2.3), (-0.55, 2.6), (0.5, 2.7), (-0.15, 2.8), (0.25, 3.0),
         (-0.45, 3.1), (0.55, 3.25), (0.0, 3.4), (-0.25, 0.65)]
SPECKS = [(-0.35, 1.0), (0.2, 1.4), (-0.1, 2.0), (0.35, 2.5), (-0.4, 2.9), (0.1, 3.3), (0.4, 1.8), (-0.3, 2.4)]


def bottle(c, squeeze: float, mist: bool):
    w = 0.8 - squeeze
    body = [(-w, 0.0), (w, 0.0), (w, 3.2), (0.32, 3.75), (0.32, 4.1), (-0.32, 4.1), (-0.32, 3.75), (-w, 3.2)]
    if mist:
        c.region(body, color="muted", k=0.75)
    c.region([(-w, 0.0), (w, 0.0), (w, 0.55), (-w, 0.55)], color="accent", k=0.7)
    c.polygon(body, color="ink", width=0.9)
    c.region([(-0.36, 4.1), (0.36, 4.1), (0.36, 4.45), (-0.36, 4.45)], color="ink", k=0.3)
    for x, y in SPECKS:
        c.point((x * w / 0.8, y), r=0.8, color="muted" if not mist else "ink")
    if mist:
        for x, y in DROPS:
            c.circle((x * w / 0.8, y), 0.04, color="ink", width=0.4)


def under(c, p: str, t: str):
    c.text((0, -0.25), p, pos="below")
    c.text((0, -0.75), t, pos="below")
    c.view(-1.5, 1.5, -1.3, 4.6)


@figure("b1-11-bottle", size=(5.0, 2.8), panels=3, cols=3, share=True, alt=ALT)
def bottle_fig(a, b, d):
    bottle(a, 0.0, False)
    under(a, "101.3 kPa", "25 °C")
    a.caption = "start"
    bottle(b, 0.15, False)
    b.arrow((-1.4, 1.8), (-0.75, 1.8), color="accent", width=1.2)
    b.arrow((1.4, 1.8), (0.75, 1.8), color="accent", width=1.2)
    under(b, "106.3 kPa", "25 °C")
    b.caption = "squeezed"
    bottle(d, 0.0, True)
    under(d, "101.3 kPa", f"{T2:.1f} °C")
    d.caption = "released"
