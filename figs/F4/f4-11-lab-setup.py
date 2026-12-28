"""F4, Chapter 11, fig:grn-lab-setup. The set-up of lab:grn-elastic-cord, drawn to a scale of 2 units per metre.

(a) From the front: two posts 1.20 m apart standing on a table, the cord between them with tape flags at 30, 60 and
90 cm, a bag of coins on a hook at the middle flag (the dip drawn many times deeper), and a ruler standing upright
on a book behind the cord there. (b) From the side, looking along the cord: the cord end on (a dot) with the bag
below it, the ruler on its book just behind it, and the phone at the height of the cord about 50 cm in front,
its line of sight dashed.
"""

from _f4_11 import bag

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = 2.0                 # units of the drawing per metre
H = 1.0                 # the height of the cord above the table
DIP = 0.12              # the dip at the middle, drawn
FLAGS = (0.30, 0.60, 0.90)
assert round(S * 1.20, 2) == 2.4 and round(S * 0.50, 2) == 1.0

ALT = ("(a) From the front: two upright posts on a table, 1.2 metres apart, with a cord tied between them. Three small "
       "tape flags mark a quarter, a half and three quarters of the way; a bag of coins hangs from a hook at the "
       "middle flag and pulls the cord into a shallow vee, and a ruler stands upright on a book behind the cord "
       "there. (b) From the side: the cord seen end on as a dot, with the bag below it and the ruler just behind it, "
       "and a phone held at the height of the cord about 50 centimetres in front, looking straight at the ruler.")


def ruler(c, x, y0, y1, w=0.07):
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], color="ink", width=style.CTRL,
           closed=True, fill=tint("ink", 0.95))
    y = y0 + 0.05
    while y < y1 - 0.02:
        c.path([(x - w / 2, y), (x - w / 2 + w * 0.45, y)], color="ink", width=style.CONSTR)
        y += 0.05


def book(c, x, w=0.26, h=0.45):
    c.path([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, h), (x - w / 2, h)], color="ink", width=style.CTRL,
           closed=True, fill=tint("ink", 0.9))


def post(c, x, y1, w=0.06):
    c.path([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, y1), (x - w / 2, y1)], color="ink", width=style.CTRL,
           closed=True, fill=tint("ink", 0.8))


@figure("f4-11-lab-setup", size=(FULL, 1.7), panels=2, ratios=(1.4, 0.6), share=False, alt=ALT)
def lab_setup(a, b):
    L = 1.20 * S
    a.path([(-0.25, 0), (L + 0.25, 0)], color="ink", width=style.VECTOR)
    post(a, 0, H + 0.12)
    post(a, L, H + 0.12)
    mid = L / 2
    book(a, mid + 0.1)
    ruler(a, mid + 0.1, 0.45, H + 0.08)
    a.path([(0, H), (mid, H - DIP), (L, H)], color="accent", width=style.CURVE)
    for x in FLAGS:
        p = (S * x, H - DIP * min(S * x, L - S * x) / mid)
        a.path([p, (p[0] + 0.07, p[1] + 0.05), (p[0] + 0.07, p[1] - 0.02), p], color="ink", width=style.CONSTR,
               closed=True, fill=tint("accent", 0.4))
    bag(a, (mid, H - DIP), s=0.13, drop=0.1)
    a.text((0, H + 0.12), "post", pos="above", size="small")
    a.text((mid + 0.14, 0.7), "ruler", pos="right", size="small")
    a.text((mid + 0.23, 0.22), "book", pos="right", size="small")
    a.text((mid - 0.08, H - DIP - 0.2), "bag of coins", pos="left", size="small")
    a.text((S * 0.90 + 0.07, H - DIP / 2 + 0.03), "flag", pos="above right", size="small")
    ph.dimension(a, (0, -0.05), (L, -0.05), "1.20\\,\\mathrm{m}", offset=-0.18)
    a.caption = "from the front"

    cord = (0.35, H)
    b.path([(0.0, 0), (0.65, 0)], color="ink", width=style.VECTOR)
    book(b, 0.22, w=0.18)
    ruler(b, 0.22, 0.45, H + 0.08)
    b.point(cord, color="accent", r=2.2)
    bag(b, cord, s=0.13, drop=0.1)
    phone = (cord[0] + 0.50 * S, H)
    b.rounded_rect(phone[0] - 0.035, phone[1] - 0.16, phone[0] + 0.035, phone[1] + 0.16, 0.02, color="ink",
                   width=style.CTRL, fill=tint("ink", 0.8))
    b.path([cord, (phone[0] - 0.05, phone[1])], color="ink", width=style.CONSTR, dash="dashed")
    b.text((phone[0], phone[1] + 0.16), "phone", pos="above", size="small")
    ph.dimension(b, (cord[0], 0.25), (phone[0], 0.25), "50\\,\\mathrm{cm}", offset=0.0)
    b.caption = "from the side"
