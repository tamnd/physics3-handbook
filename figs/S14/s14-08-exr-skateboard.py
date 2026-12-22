"""S14, Chapter 8, fig:trd-exr-skateboard (exr:trd-skateboard, made up: the boy and the board 52 kg, the push 78 N
for 0.40 s). A boy on a skateboard faces a wall on his left and pushes it with his arm level. At his hand, the two
forces of the interaction pair, drawn a little above and below each other with one stroke each: the push of the boy
on the wall (F_BW, to the left, over the wall) and the push of the wall on the boy (F_WB, to the right). The wall is
a tall light block on the ground. One canvas in inches.
"""

from _s14_08c import SKATE_F, kid

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.34                       # the length of each arrow of the pair
DY = 0.055                     # the two arrows sit this far above and below the hand
WX = 0.7                       # the face of the wall
HB = 1.3                       # the height of the boy
LEAN = 0.08
assert SKATE_F == 78.0

ALT = ("A stick boy stands on a skateboard on the ground and faces a tall wall on his left. His arm is level, and "
       "his hand touches the wall. At the hand two arrows of the same length, each with one small stroke. The upper "
       "arrow points left into the wall, marked F B W. The lower arrow points right, away from the wall, marked "
       "F W B.")


@figure("s14-08-exr-skateboard", size=(3.0, 1.95), alt=ALT)
def skateboard(c):
    ph.ground(c, 0.0, 2.6, 0.0)
    ph.block(c, (WX / 2, 0.9), w=WX, h=1.8, fill="muted")
    c.text((WX / 2, 1.62), "wall", pos="center")
    # the boy faces left: his hand touches the face of the wall
    reach = 0.32 * HB
    foot = WX + reach + LEAN
    hand, feet = kid(c, (foot, 0.14), h=HB, facing=-1, arm=0.0, lean=LEAN)
    # the board and its wheels
    c.rounded_rect(foot - 0.3, 0.09, foot + 0.3, 0.14, 0.025, color="ink", width=style.VECTOR, fill="muted!40")
    for x in (foot - 0.2, foot + 0.2):
        c.circle((x, 0.045), 0.045, color="ink", width=style.CTRL, fill="white")
    hx, hy = float(hand[0]), float(hand[1])
    assert abs(hx - WX) < 1e-9
    a = (hx, hy + DY)
    b = (hx, hy - DY)
    c.arrow(a, (hx - F, hy + DY), color="ink", width=style.VECTOR)
    c.arrow(b, (hx + F, hy - DY), color="ink", width=style.VECTOR)
    c.equal_marks(a, (hx - F, hy + DY), 1)
    c.equal_marks(b, (hx + F, hy - DY), 1)
    c.label((hx - F / 2, hy + DY), r"\mathbf{F}_\text{BW}", pos="above", gap=3)
    c.label((hx + F / 2, hy - DY), r"\mathbf{F}_\text{WB}", pos="below", gap=3)
