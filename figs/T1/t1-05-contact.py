"""T1, Chapter 5, fig:htr-contact. The temperature near the surface of contact of a finger and a thick body.

The finger at 33 degrees C touches (a) stainless steel and (b) oak at 20 degrees C. The exact solution for two thick
bodies: on each side T = T_c + (T_i - T_c) erf(|x| / sqrt(4 D t)), with D = k/(rho c) of that side and T_c the contact
temperature, 21.8 and 29.3 degrees C (from _t1_05). Curves at 0.1, 1 and 3 s.
"""

import math

from _t1_05 import contact, diffusivity, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TIMES = [(0.1, "series1", "solid"), (1.0, "series2", "dashed"), (3.0, "series3", "dotted")]
ALT = ("Two graphs of the temperature against the position, with the skin on the left of the surface of contact and "
       "the touched body on the right, after 0.1, 1 and 3 seconds. All curves of a graph pass through the contact "
       "temperature at the surface. (a) Steel: the contact is at 21.8 degrees. The skin near it falls from 33 "
       "degrees, and the change reaches further in as time goes on. The steel is hardly warmer than 20 degrees. (b) "
       "Oak: the contact is at 29.3 degrees, and the wood falls to 20 degrees within about a millimetre.")


def panel(c, body, name):
    tc = contact("skin", 33, body, 20)
    f = ph.Frame(c, (-3, 3), (18, 34), box=(0, 0, 2.0, 1.6))
    rect(c, *f(-3, 18), *f(0, 34), fill=tint("series2", 0.88), color=None)
    f.axes("x", "T", "mm", r"^\circ\mathrm{C}", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[20, 25, 30], over=0.15)
    c.path([f(0, 18), f(0, 34)], color="ink", width=style.AXIS)
    for t, col, dash in TIMES:
        ls, lb = (1000 * math.sqrt(4 * diffusivity(m) * t) for m in ("skin", body))
        f.curve(lambda x, a=ls: tc + (33 - tc) * math.erf(-x / a), -3, 0, color=col, dash=dash, n=80)
        f.curve(lambda x, a=lb: tc + (20 - tc) * math.erf(x / a), 0, 3, color=col, dash=dash, n=80)
    c.point(f(0, tc), color="ink", r=2.2)
    c.label(f(0, tc), rf"T_\mathrm{{c}} = {tc:.1f}\ {{}}^\circ\mathrm{{C}}", pos="above right", gap=4)
    c.text(f(-1.5, 18), "skin", pos="above", gap=3)
    c.text(f(1.5, 18), name, pos="above", gap=3)
    return f


@figure("t1-05-contact", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def contact_profiles(a, b):
    fa = panel(a, "steel", "steel")
    for i, (t, col, dash) in enumerate(TIMES):
        y = 32.3 - 2.0 * i
        a.path([fa(0.9, y), fa(1.6, y)], color=col, width=style.CURVE, dash=dash)
        a.label(fa(1.65, y), rf"{t:g}\ \mathrm{{s}}", pos="right", gap=2, size="small")
    a.caption = "a finger on steel"
    panel(b, "oak", "oak")
    b.caption = "a finger on oak"
