"""S15, Chapter 3, fig:kpe-throw-bars (ex:kpe-throw, sec:kpe-bar-charts). The ball of 0.50 kg thrown straight up
at 8.0 m/s with no drag, the level of zero at the hand (THROW_* of _s15_03b.py). Left: the hand, the ball as it
leaves the hand with the open arrow v_0, the dashed path and the ball at the top, h = 3.262 m higher (1 unit of the
drawing for each metre). Right: the bars of K and U_g as the ball leaves the hand (K = 16 J), at the top
(U_g = 16 J) and back at the hand (K = 16 J), scaled so that the bar of U_g at the top stands as high as the top.
"""

from _s15_03a import open_arrow
from _s15_03b import TH_H, TH_K0, TH_M, G, stage_bars

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{TH_K0:g}" == "16" and f"{TH_H:.3f}" == "3.262"
R = 0.13

ALT = ("Left: a ball rests in a cupped hand on a dashed line marked level of zero. An open arrow v_0 points up "
       "beside it. A dashed vertical path rises to a second ball at the top, marked v = 0, with a double arrow h "
       "from the level of zero to the top. Right: three groups of two bars, K and U_g, headed leaves the hand, at "
       "the top and back at the hand. K is 16 J as the ball leaves the hand and back at the hand, with no bar of "
       "U_g. At the top U_g is 16 J, as tall as the height of the top, and K has no bar.")


@figure("s15-03-throw-bars", size=(5.2, 3.0), alt=ALT)
def throw_bars(c):
    c.path([(-0.75, 0.0), (1.0, 0.0)], color="muted", width=style.CTRL, dash="dashed")
    c.text((-0.75, -0.48), "level of zero", pos="right")
    c.arc((0.0, 0.0), 0.2, 200, 340, color="ink", width=style.CURVE)
    c.text((0.22, -0.12), "hand", pos="right")
    c.path([(0.0, R), (0.0, TH_H - R)], color="muted", width=style.CONSTR, dash="dashed")
    ph.ball(c, (0.0, 0.0), r=R, fill="muted", k=0.7)
    ph.ball(c, (0.0, TH_H), r=R, fill="muted", k=0.85)
    open_arrow(c, (-0.32, 0.15), (-0.32, 1.0))
    c.label((-0.4, 0.75), "v_0", pos="left", gap=2)
    c.label((0.0, TH_H), "v = 0", pos="left", gap=7)
    ph.dimension(c, (0.6, TH_H), (0.6, 0.0), "h")
    s = 1.0 / (TH_M * G)
    st = [{"K": TH_K0}, {"Ug": TH_K0}, {"K": TH_K0}]
    vals = [{"K": r"16\,\mathrm{J}"}, {"Ug": r"16\,\mathrm{J}"}, {"K": r"16\,\mathrm{J}"}]
    stage_bars(c, [2.5, 4.3, 6.1], 0.0, st, keys=("K", "Ug"), scale=s, w=0.4, gap=0.3, values=vals,
               heads=("leaves the hand", "at the top", "back at the hand"), head_y=-0.42)
