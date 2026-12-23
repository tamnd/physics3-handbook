"""S14, Chapter 13, fig:nla-slope-pulley (05-nla-slope-pulley; the still of the moving figure nla-slope-pulley). The
block of ex:nla-slope (2.0 kg) on a ramp of rise 3, base 4 and length 5 (SP_* of _s14_13b.py), joined by a light string
over a light smooth pulley at the top to a hanging mass; mu_s = 0.30, mu_k = 0.20. (a) A hanging mass of 1.8 kg pulls
the block up the slope: kinetic friction 3.139 N down the slope. (b) A hanging mass of 0.4 kg: the block slides down,
kinetic friction 3.139 N up the slope. (c) A hanging mass of 1.0 kg: both at rest, static friction 1.962 N up the
slope. The friction is drawn to one scale, K units for each newton; the size of each hanging block grows with its
mass. Open arrows show the motion.
"""

from _s14_02a import open_arrow
from _s14_10a import ramp
from _s14_13b import G, SP_CASES, SP_FK, SP_H, SP_L, SP_M1, SP_PAR, SP_STATIC, slope_pulley, weight_block

from phb.figlib import figure
from phb.figlib import physics as ph

assert SP_M1 == 2.0 and SP_CASES == (1.8, 0.4, 1.0)

ALT = ("Three panels, each with the same ramp that rises to the right, a pulley at its top and a block on the slope. "
       "A string runs from the block up the slope, over the pulley, and down to a hanging block beside the upright "
       "back of the ramp. (a) A large hanging block. Open arrows show the block on the slope moving up the slope and "
       "the hanging block moving down. A short friction arrow on the lower end of the block points down the slope. "
       "(b) A small hanging block. Open arrows show the block on the slope moving down the slope and the hanging "
       "block moving up. The friction arrow on the upper end of the block points up the slope. (c) A middle-sized "
       "hanging block, with no open arrows. A shorter friction arrow on the upper end of the block points up the "
       "slope.")

S = 2.0                  # units of the drawing for each metre of the ramp
K = 0.08                 # units of the drawing for each newton of friction
BW, BH = 0.24, 0.14      # the block on the slope


def scene(c, m2, friction, up, moves):
    """One case: the hanging mass m2 (kg), the friction (N) on the block, up the slope (up=True) or down, and
    moves = +1 (the block goes up the slope), -1 (down) or 0 (at rest)."""
    s = ramp(c, 0.0, S * SP_L, S * SP_H, ground=(0.1, 0.45))
    b = ph.block_on(c, s, 0.48 * S * SP_L, w=BW, h=BH)
    pul = slope_pulley(c, s, BH / 2, r=0.06, over=0.1)
    hx = pul.center[0] + pul.r
    side = 0.1 + 0.07 * m2
    top = (hx, 0.44)
    ph.rope_over(c, pul, tuple(b.side("right")), top)
    hb = weight_block(c, top, side, side)
    if up:
        ph.force(c, b.corner("bottom right") + 0.03 * s.n, K * friction * s.u, kind="friction")
    else:
        ph.force(c, b.corner("bottom left") + 0.03 * s.n, -K * friction * s.u, kind="friction")
    if moves:
        p = b.center + 0.24 * s.n - moves * 0.17 * s.u
        open_arrow(c, tuple(p), tuple(p + moves * 0.34 * s.u), color="ink", w=0.025, head=0.08)
        y0 = hb.center[1] + moves * 0.17
        x = hx + side / 2 + 0.11
        open_arrow(c, (x, y0), (x, y0 - moves * 0.34), color="ink", w=0.025, head=0.08)
    c.view(-0.12, 1.32, -0.12, 0.95)


@figure("s14-13-slope-pulley", size=(5.25, 1.75), panels=3, alt=ALT)
def slope_pulley_fig(a, b, c):
    a.caption = "pulled up"
    scene(a, SP_CASES[0], SP_FK, up=False, moves=1)
    b.caption = "slides down"
    scene(b, SP_CASES[1], SP_FK, up=True, moves=-1)
    c.caption = "at rest"
    scene(c, SP_CASES[2], SP_STATIC, up=True, moves=0)
    assert abs(SP_STATIC - (SP_PAR - SP_CASES[2] * G)) < 1e-12
