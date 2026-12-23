"""T1, Chapter 5, fig:htr-contact-curve. The contact temperature of a finger at 33 degrees C with a body at 20 degrees C.

T_c = (b_s 33 + b 20)/(b_s + b) with b_s = 1180 for skin, against the effusivity b on a logarithmic axis from 10 to
100000 J/(m^2 K s^0.5). The dots are the materials of _t1_05.
"""

import math

from _t1_05 import b, contact

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

NAMES = [("foam", "polystyrene foam", "above right"), ("cork", "cork", "below left"), ("oak", "oak", "above right"),
         ("brick", "brick", "above right"), ("concrete", "concrete", "above right"),
         ("steel", "stainless steel", "above right"), ("aluminium", "aluminium", "below left"),
         ("copper", "copper", "above right")]
BS = b("skin")
assert round(BS, -1) == 1180 and round(b("copper") / b("steel")) == 5 and contact("skin", 33, "steel", 20) < 22
ALT = ("A graph of the contact temperature, from 20 to 33 degrees Celsius, against the thermal effusivity on a "
       "logarithmic axis from 10 to 100000. The curve starts near 33 degrees, falls steeply around 1000 and flattens "
       "out near 20 degrees. Dots mark polystyrene foam at 32.5 degrees, cork at 32.1, oak at 29.3, brick at 26.8, "
       "concrete at 25.4, stainless steel at 21.8, aluminium at 20.6 and copper at 20.4.")


@figure("t1-05-contact-curve", size=(WIDE, 2.6), alt=ALT)
def contact_curve(c):
    f = ph.Frame(c, (1, 5), (18, 34), box=(0, 0, 3.3, 1.9))
    f.axes("", r"T_\mathrm{c}", "", r"^\circ\mathrm{C}", xticks=[1, 2, 3, 4, 5],
           xticklabels=[f"10^{{{i}}}" for i in range(1, 6)], yticks=[20, 25, 30], over=0.15)
    c.label((1.65, -0.22), r"b\ (\mathrm{J}/(\mathrm{m}^2\,\mathrm{K}\,\mathrm{s}^{0.5}))", pos="below", gap=3)
    f.curve(lambda lg: (BS * 33 + 10 ** lg * 20) / (BS + 10 ** lg), 1, 5)
    for m, name, pos in NAMES:
        p = f(math.log10(b(m)), contact("skin", 33, m, 20))
        c.point(p, color="ink", r=2.2)
        c.text(p, name, pos=pos, gap=3, size="small")
