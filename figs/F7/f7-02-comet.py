"""F7, Chapter 2, fig:nas-comet, Section 1 (ex:nas-comet-distance). The hold-back of the comet of 1577 by parallax
in Tycho's three hours of 23 November, against its distance d from the centre of the Earth in radii of the Earth,
on a logarithmic scale. Tycho: at the sphere of the Moon, 52 radii, the hold-back would have been a quarter of a
degree; the observed hold-back was 3 minutes 12 seconds; his full computation puts the comet no nearer than about
300 radii (Dreyer, Opera omnia IV, 1922, pp. 98 and 105). The accent curve is the rule 15' x 52 / d, which holds
for d much larger than R and the same two zenith angles; it meets 3.2' at d = 243.75 radii (eq:nas-comet-d)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

MOON, QUARTER, OBSERVED, BOUND = 52, 15.0, 3.2, 300
D_COMET = MOON * QUARTER / OBSERVED
assert D_COMET == 243.75


def hold(d):
    return QUARTER * MOON / d


L = math.log10
XT = [30, 100, 300, 1000]

ALT = ("A graph of the hold-back of the comet in minutes of arc, from 0 to 20, against the distance from the Earth in "
       "radii of the Earth, from 30 to 1000 on a logarithmic scale. An accent curve falls from left to right through "
       "a hollow mark at 52 radii and 15 minutes, labelled a quarter degree at the Moon. A dashed horizontal line at "
       "3.2 minutes is labelled observed 3 minutes 12 seconds. The accent curve meets it at an accent mark at 244 "
       "radii. A thin vertical line at 300 radii is labelled Tycho's bound.")


@figure("f7-02-comet", size=(4.25, 2.5), aspect="auto", alt=ALT)
def comet(c):
    ph.plot_frame(c, L(30), L(1000), 0, 20, x=r"d/R", y=r"\text{hold-back}", yunit="arcmin",
                  xticks=[L(v) for v in XT], xticklabels=[str(v) for v in XT],
                  yticks=[0, 5, 10, 15, 20], yticklabels=["0", "5", "10", "15", "20"], grid=False)
    d0 = QUARTER * MOON / 20
    pts = [(L(d), hold(d)) for d in (d0 * (1000 / d0) ** (k / 200) for k in range(201))]
    c.curve(pts, color="accent", width=1.2)
    c.segment((L(30), OBSERVED), (L(1000), OBSERVED), color="ink", width=0.7, dash="dashed")
    c.text((L(600), OBSERVED), "observed 3′12″", pos="above", gap=2)
    c.segment((L(BOUND), 0), (L(BOUND), 12), color="muted", width=0.5)
    c.text((L(BOUND), 12), "Tycho's bound", pos="above", gap=2)
    c.point((L(MOON), QUARTER), hollow=True, r=2.4)
    c.text((L(MOON), QUARTER), "a quarter degree at the Moon", pos="right", gap=4)
    c.point((L(D_COMET), OBSERVED), color="accent", r=2.4)
    c.text((L(D_COMET), OBSERVED), "244", pos="below left", gap=3, color="accent")
