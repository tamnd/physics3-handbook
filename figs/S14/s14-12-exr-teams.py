"""S14, Chapter 12, fig:spr-exr-teams (exr:spr-teams). A tug of war at rest. Top: the left team (Chi at the end, Binh,
Anh at the front) and the right team (two people) on the ground, all holding one level rope. Below: the rope again,
with a dot at each hand and the pull of that hand on the rope, drawn to one scale (K inches for each newton): 150, 250
and 200 N to the left (TM_LEFT of _s14_12c.py), 350 N and the unknown pull (250 N, drawn to scale and marked ?) to the
right.
"""

from _s14_12a import kid
from _s14_12c import TM_LEFT, TM_RIGHT

from phb.figlib import figure
from phb.figlib import physics as ph

assert TM_LEFT == {"Chi": 150.0, "Binh": 250.0, "Anh": 200.0} and TM_RIGHT == (350.0, 250.0)

ALT = ("A tug of war. Three stick people on the left, named Chi at the end, Binh and Anh at the front, lean back and "
       "pull a level rope to the left. Two stick people on the right lean back and pull it to the right. Below, the "
       "rope is drawn again with a dot at each hand. From the dots of Chi, Binh and Anh, arrows point left, marked "
       "150 N, 250 N and 200 N. From the dot of the front person on the right, an arrow points right, marked 350 N. "
       "From the dot of the last person on the right, an arrow points right, marked with a question mark.")

H = 0.9
K = 0.0015               # inches for each newton
Y2 = -0.75               # the height of the rope in the lower drawing


@figure("s14-12-exr-teams", size=(5.25, 2.3), alt=ALT)
def teams(c):
    ph.ground(c, -0.1, 5.0, 0.0)
    left = (("Chi", 0.35), ("Binh", 1.15), ("Anh", 1.95))
    hands = []
    for name, x in left:
        hands.append((kid(c, (x, 0.0), h=H, facing=1, lean=0.1), -TM_LEFT[name], None))
        c.text((x, -0.14), name, pos="below", gap=3)
    for x, F, lab in ((3.0, TM_RIGHT[0], r"350\,\mathrm{N}"), (3.8, TM_RIGHT[1], "?")):
        hands.append((kid(c, (x, 0.0), h=H, facing=-1, lean=0.1), F, lab))
    y = hands[0][0][1]
    ph.rope(c, [(hands[0][0][0] - 0.12, y), (hands[-1][0][0] + 0.12, y)])

    ph.rope(c, [(hands[0][0][0] - 0.3, Y2), (hands[-1][0][0] + 0.45, Y2)])
    for k, (h, F, lab) in enumerate(hands):
        p = (h[0], Y2)
        ph.force(c, p, (K * F, 0.0), kind="push")
        c.point(p, r=1.8)
        if lab is None:
            lab = f"{-F:.0f}" + r"\,\mathrm{N}"
        c.label((h[0] + 0.5 * K * F, Y2 + 0.04), lab, pos="above", gap=3)
    c.text((2.4, Y2 - 0.08), "the pulls of the hands on the rope", pos="below", gap=3)
    c.view(-0.15, 5.05, -1.15, 0.95)
