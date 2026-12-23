"""S14, Chapter 11, fig:drg-parachute-fbd (03-drg-raindrops). The forces on the skydiver of _s14_11a.py (80 kg) with
her parachute, to one scale: (a) before the opening, at 56.0 m/s, the drag equals the weight; (b) while the canopy
fills, at the largest drag, 7.6 times the weight (0.3 s after the opening starts, at about 43 m/s); (c) at the new
terminal speed, 5.11 m/s, the drag equals the weight again. The weight acts at the middle of the skydiver (a dot), the
drag is drawn from the top of the body or of the canopy. The body is drawn in grey, so that the short weight arrow
shows over it. The open arrow of the velocity points down in all panels; its length shows the speed only roughly
(the last one is longer than to scale, so that it shows).
"""

from _s14_02a import open_arrow
from _s14_11a import PARA_PEAK, canopy, skydiver

from phb.figlib import figure
from phb.figlib import physics as ph

KW = 0.25                # units of the drawing for the weight
S = 0.8                  # the size of the skydiver

ALT = ("Three panels. (a) A skydiver falls flat on her belly with arms and legs spread. A blue arrow marked weight "
       "points down from a dot at her middle, and a red arrow of the same length, marked drag of the air, points up from her "
       "back. A long open arrow marked velocity points down. (b) The skydiver hangs upright under a parachute that is "
       "filling. The red arrow points up from the top of the canopy and is several times as long as the blue weight "
       "arrow. The open arrow of the velocity still points down and is a little shorter. (c) The parachute is open, the "
       "two arrows are equal again, and the open arrow of the velocity is short.")


@figure("s14-11-parachute-fbd", size=(5.1, 3.2), panels=3, share=True, alt=ALT)
def parachute_fbd(a, b, c):
    for p, cap, k, vlen in ((a, "parachute closed", 1.0, 0.7), (b, "the canopy fills", PARA_PEAK, 0.55),
                            (c, "parachute open", 1.0, 0.2)):
        p.caption = cap
        if p is a:
            skydiver(p, (0.0, 0.0), s=S, arms="out", color="muted!55")
            top = (0.0, 0.03)
        else:
            skydiver(p, (0.0, 0.0), s=S, arms="up", color="muted!55")
            hands = [(-0.16 * S, 0.5 * S), (0.16 * S, 0.5 * S)]
            half, h = (0.38, 0.4) if p is b else (0.6, 0.28)
            canopy(p, (0.0, 0.95), half=half, h=h, hands=hands)
            top = (0.0, 0.95 + h)
        ph.force(p, (0.0, 0.0), (0.0, -KW), kind="weight")
        ph.force(p, top, (0.0, KW * k), kind="drag")
        p.point((0.0, 0.0))
        if p is a:
            p.text((0.0, -KW), "weight", pos="below", gap=3, color=ph.FORCES["weight"])
        else:
            p.text((-0.12, -0.15), "weight", pos="left", gap=3, color=ph.FORCES["weight"])
        p.text((top[0], top[1] + KW * k), "drag of the air", pos="above", gap=8 if p is a else 3,
               color=ph.FORCES["drag"])
        open_arrow(p, (0.95, 0.3), (0.95, 0.3 - vlen), color="ink", w=0.03, head=0.12)
        p.text((0.95, 0.3 - vlen), "velocity", pos="below", gap=3)
        p.view(-1.1, 1.35, -0.75, 3.6)
