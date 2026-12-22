"""B1, Chapter 4, fig:bdy-lab-setup, Section 6 (the step lab). A side view of the step lab, the step to scale in
metres: a step of h = 0.25 m, a stick person of 1.75 m standing on it, a phone with a metronome at 96 beats a minute
(four beats for each climb: 24 climbs a minute, 72 in three minutes) and a phone that reads the heart rate with a
fingertip on its camera. The phones are icons, not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

H, BPM = 0.25, 96
assert BPM / 4 == 24 and 3 * BPM / 4 == 72

ALT = ("A side view. A box-shaped step stands on a hatched floor, and a dimension arrow marks its height h = 0.25 "
       "m. A stick person stands on the step, and an arrow beside the step points up and down, labelled "
       "up, up, down, down. On the left a phone shows 96 beats a minute, labelled metronome. On the right a "
       "second phone is labelled finger on the camera.")


def phone(c, x, y, words):
    c.rounded_rect(x - 0.12, y - 0.22, x + 0.12, y + 0.22, 0.03, color="ink", width=0.8, fill="accent!25")
    c.text((x, y + 0.24), words, pos="above")


@figure("b1-04-lab-setup", size=(4.4, 2.5), alt=ALT)
def lab_setup(c):
    ph.ground(c, -1.4, 1.6, 0.0)
    c.path([(-0.3, 0), (0.6, 0), (0.6, H), (-0.3, H)], color="ink", width=0.9, closed=True, fill="accent!45")
    c.arrow((0.72, 0.0), (0.72, H), both=True, color="muted")
    c.label((0.74, H / 2), r"h = 0.25\ \mathrm{m}", pos="right")
    ph.person(c, (0.15, H), h=1.75, arm=-70)
    c.arrow((-0.5, 0.05), (-0.5, 0.75), both=True, color="accent")
    c.text((-0.5, 0.8), "up, up, down, down", pos="above")
    phone(c, -1.25, 0.35, "metronome")
    c.text((-1.25, 0.35), "96", pos="center")
    phone(c, 1.45, 0.35, "finger on the camera")
