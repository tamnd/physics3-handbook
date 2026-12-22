"""B1, Chapter 2, fig:jmp-lab-setup. The set-up of the lab seen from the side, to scale in metres. A jumper of
height 1.75 m stands still with the phone in a pouch on the belt, at the hip (0.48 of the height in the stick
figure), upright, so that its y axis points up. At the top of a jump the same body is drawn 0.40 m higher, with the
rise h of the hip marked. The floor is flat, and nothing stands within 1 m of the jumper. The asserts check the
scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

H, RISE, GAP = 1.75, 0.40, 1.5
HIP = 0.48 * H
assert abs(HIP - 0.84) < 1e-9 and GAP > 1.0

ALT = ("A side view of a jumper drawn as a stick figure, twice. On the left the jumper stands on a flat floor, with "
       "a small phone at the hip on the belt and an arrow from the phone pointing up, marked y. On the right the "
       "same figure, in grey, is in the air at the top of a jump, with the phone at its hip. Dashed lines from the "
       "two phones and a double arrow between them mark the rise h of the hip. A double arrow along the floor marks "
       "a clear space of 1 metre around the jumper.")


def phone(c, x, y, color):
    c.polygon([(x + 0.05, y - 0.08), (x + 0.15, y - 0.08), (x + 0.15, y + 0.08), (x + 0.05, y + 0.08)],
              fill=color, color=color)


@figure("b1-02-lab-setup", size=(3.0, 2.6), alt=ALT)
def lab_setup(c):
    ph.ground(c, -1.2, 2.6, 0.0)
    ph.person(c, (0.0, 0.0), h=H, arm=-75)
    phone(c, 0.0, HIP, "accent")
    c.arrow((0.10, HIP + 0.1), (0.10, HIP + 0.55), color="accent", label="y", pos="right")
    ph.person(c, (GAP, RISE), h=H, arm=-75, color="muted")
    phone(c, GAP, HIP + RISE, "muted")
    c.segment((0.2, HIP), (GAP + 0.45, HIP), color="muted", width=0.4, dash="dashed")
    c.segment((GAP + 0.15, HIP + RISE), (GAP + 0.45, HIP + RISE), color="muted", width=0.4, dash="dashed")
    ph.dimension(c, (GAP + 0.4, HIP), (GAP + 0.4, HIP + RISE), "h", offset=0.0)
    ph.dimension(c, (-1.15, 0.12), (-0.15, 0.12), r"1\ \mathrm{m}", offset=0.0)
    c.text((-0.12, HIP), "phone", pos="left")
    c.text((0.0, H + 0.05), "standing still", pos="above")
    c.text((GAP, H + RISE + 0.05), "at the top", pos="above")
