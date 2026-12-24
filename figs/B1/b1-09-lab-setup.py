"""B1, Chapter 9, fig:mus-lab-setup, Section 6 (the lab). The set-up seen from the side, in mm and to scale except
for the width of the string. A plank 800 mm long and 20 mm thick lies on a table top 40 mm thick, with its right end
at the edge of the table, held by a clamp at its far (left) end. A screw 10 mm proud at x = 60 mm holds the ball end
of the string; the string runs over two pencils of 7.5 mm at x = 110 and 710 mm (L = 600 mm), past a second screw
at x = 790 mm, over the corner of the plank and down to the handle of a bucket that holds water. A phone lies on the
plank between the pencils, beside the string."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A side view. A long thin plank lies on a thick table top that is cut off at the left; the right end of the "
       "plank is at the edge of the table. A clamp holds the left end of the plank to the table. A screw stands "
       "near the left end and another near the right end, each labelled screw. Between them the string runs over "
       "two small round pencils, labelled pencil, and a double arrow above marks the distance between the pencils, "
       "600 mm. A flat phone, labelled phone, lies on the plank between the pencils. Past the right screw the string "
       "bends over the end of the plank and hangs straight down to the handle of a bucket below the table, which is "
       "partly filled with water and labelled bucket of water. The table top is labelled table.")

PT = 20.0                          # the top of the plank
P1, P2 = 110.0, 710.0              # the pencils
RP = 3.75                          # the radius of a pencil
S1, S2 = 60.0, 790.0               # the screws
TOP = PT + 2 * RP                  # the string on the pencils
assert P2 - P1 == 600.0


@figure("b1-09-lab-setup", size=(5.3, 3.05), alt=ALT)
def lab_setup(c):
    c.region([(-160, -40), (800, -40), (800, 0), (-160, 0)], color="muted", k=0.8)
    c.polyline([(-160, 0), (800, 0), (800, -40), (-160, -40)], color="ink", width=0.8)
    c.text((300, -20), "table")
    c.polygon([(0, 0), (800, 0), (800, PT), (0, PT)], fill="white", color="ink", width=0.8)
    # the clamp at the far end: a jaw on the plank, a jaw under the table and the spine between them
    c.polygon([(8, PT), (38, PT), (38, PT + 10), (8, PT + 10)], fill="muted", color="ink", width=0.6)
    c.polygon([(8, -40), (38, -40), (38, -50), (8, -50)], fill="muted", color="ink", width=0.6)
    c.polygon([(38, -50), (48, -50), (48, PT + 10), (38, PT + 10)], fill="muted", color="ink", width=0.6)
    for x in (S1, S2):
        c.polygon([(x - 2, PT), (x + 2, PT), (x + 2, PT + 10), (x - 2, PT + 10)], fill="ink", color="ink", width=0.4)
        c.text((x, PT + 10), "screw", pos="above")
    c.polygon([(300, PT), (450, PT), (450, PT + 7), (300, PT + 7)], fill="muted", color="ink", width=0.6)
    c.text((375, TOP + 4), "phone", pos="above")
    for x in (P1, P2):
        c.circle((x, PT + RP), RP, color="ink", width=0.6)
    c.text((P1 + 2, TOP + 2), "pencil", pos="above right")
    c.text((P2 - 2, TOP + 2), "pencil", pos="above left")
    c.polyline([(S1, PT + 4), (P1, TOP), (P2, TOP), (S2, PT + 4), (801, PT), (801, -190)], color="accent", width=1.0)
    ph.dimension(c, (P1, TOP + 2), (P2, TOP + 2), None, offset=60)
    c.text(((P1 + P2) / 2, TOP + 62), "600 mm", pos="above")
    # the bucket: a tapered pail with its handle and water
    c.curve([(681 + 2.4 * k, -230 + 40 * (1 - ((k - 50) / 50) ** 2)) for k in range(101)], color="ink", width=0.8)
    c.region([(701, -480), (901, -480), (909.8, -370), (692.2, -370)], color="accent", k=0.7)
    c.polygon([(681, -230), (921, -230), (901, -480), (701, -480)], color="ink", width=1.0)
    c.text((676, -340), "bucket of water", pos="left")
    c.view(-170, 960, -500, 135)
