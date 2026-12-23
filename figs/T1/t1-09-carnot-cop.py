"""T1, Chapter 9, fig:frg-carnot-cop. The Carnot limits of a fridge and of a heat pump against the lift.

With the hot side at T_h = 294.15 K (21 °C) and the lift L = T_h - T_c, the limits are K_hp = T_h/L
(eq:frg-hp-limit) and K_fr = T_c/L = K_hp - 1 (eq:sdl-fridge-limit). The curves are cut at 20. The dots mark the
house of ex:frg-winter-limit, with a lift of 26 K: 11.3 for the heat pump and 10.3 for the fridge. The figure uses
the series colours. Asserted: the two values at 26 K and the gap of 1 between the curves.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH, LIFT, TOP = 294.15, 26.0, 20.0


def hp(lift):
    return TH / lift


def fr(lift):
    return (TH - lift) / lift


assert round(hp(LIFT), 1) == 11.3 and round(fr(LIFT), 1) == 10.3
assert all(abs(hp(x) - fr(x) - 1) < 1e-12 for x in (5, 26, 60))

ALT = ("A graph of the Carnot limit against the lift, the difference of temperature, from 0 to 60 kelvins, with the "
       "hot side at 21 degrees Celsius. Two falling curves, one above the other, a heat pump above and a fridge "
       "below, 1 apart everywhere. Both rise steeply at small lifts and fall to about 4.9 and 3.9 at 60 kelvins. "
       "Two dots at a lift of 26 kelvins mark 11.3 for the heat pump and 10.3 for the fridge.")


@figure("t1-09-carnot-cop", size=(WIDE, 2.4), alt=ALT)
def carnot_cop(c):
    f = ph.Frame(c, (0, 60), (0, 20), box=(0, 0, 3.2, 1.8))
    f.axes(r"T_\mathrm{h} - T_\mathrm{c}", "K", "K", "", xticks=[0, 20, 40, 60], yticks=[0, 5, 10, 15, 20],
           grid=True, over=0.12)
    f.curve(hp, TH / TOP, 60, color="series5", label=r"K_\mathrm{hp}", at=0.75, pos="above right")
    f.curve(fr, TH / (TOP + 1), 60, color="series1", label=r"K_\mathrm{fr}", at=0.75, pos="below left")
    c.path([f(LIFT, 0), f(LIFT, hp(LIFT))], color="muted", width=style.CTRL, dash="dashed")
    f.point(LIFT, hp(LIFT), color="series5", r=2.0)
    f.point(LIFT, fr(LIFT), color="series1", r=2.0)
    c.label(f(LIFT, hp(LIFT)), "11.3", pos="above right", gap=3)
    c.label(f(LIFT, fr(LIFT)), "10.3", pos="below left", gap=3)
