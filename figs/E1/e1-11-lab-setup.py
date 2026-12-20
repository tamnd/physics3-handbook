"""E1, Chapter 11, fig:lac-lab-setup. (a) The nail transformer of lab:lac-nail-transformer. The nail (15 cm long,
6 mm thick) and the length of the coils (7 cm) are to scale; the windings are drawn thicker than they are (one layer
of 0.3 mm wire for the primary, two for the secondary). The secondary starts at the left end of the coil, its first
layer runs to the right with taps at 50, 100 and 200 turns, and its second layer runs back, so its end (400 turns) is
at the left too. The phone drives the primary through Rs = 33 ohm; the meter reads V_R, V_1 and V_2 in turn.
(b) The circuit of lab:lac-nail-lc: the whole secondary L_2 in parallel with C, fed from the phone through
Rf = 1.0 kohm, with the meter across the pair."""

from _e1_11_ac import ac_source

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = 0.25                        # drawing units per cm
NAIL, D, X0, LC = 15.0, 0.6, 3.5, 7.0
TAPS = [(0, X0), (50, X0 + LC * 50 / 200), (100, X0 + LC * 100 / 200), (200, X0 + LC)]
assert [round(x, 2) for _, x in TAPS] == [3.5, 5.25, 7.0, 10.5] and X0 + LC < NAIL - 1

ALT = ("Two panels. The first shows an iron nail lying across, with its head on the left and its point on the right. "
       "Over the middle half of the nail are two shaded bands, the primary coil next to the nail and the secondary "
       "over it. Wires come up from the secondary: its start, its taps at 50, 100 and 200 turns, and its end at 400 "
       "turns. The voltage V 2 is read between the start and a tap. Two wires come down from the ends of the primary "
       "to a loop with the phone, drawn as an alternating source, and a resistor R s. The voltage V 1 is read across "
       "the primary and V R across the resistor. The second panel is a circuit: the phone, a resistor R f, and then a "
       "coil L 2, a capacitor C and a voltmeter side by side in parallel.")


@figure("e1-11-lab-setup", size=(FULL, 2.4), panels=2, share=False, ratios=(1.45, 1), alt=ALT)
def lab_setup(a, b):
    r = D / 2 * U
    # the nail: head, body, point
    a.region([(-0.05, -2.2 * r), (0, -2.2 * r), (0, 2.2 * r), (-0.05, 2.2 * r)], color="muted", k=0.4, edge="ink",
             width=style.CTRL)
    a.region([(0, -r), ((NAIL - 1.2) * U, -r), (NAIL * U, 0), ((NAIL - 1.2) * U, r), (0, r)], color="muted", k=0.6,
             edge="ink", width=style.CTRL)
    t1, t2 = 2.3 * r, 3.8 * r
    x0, x1 = X0 * U, (X0 + LC) * U
    a.region([(x0, -t1), (x1, -t1), (x1, t1), (x0, t1)], color="accent", k=0.6, edge="ink", width=style.CTRL)
    a.region([(x0, t1), (x1, t1), (x1, t2), (x0, t2)], color="accent", k=0.3, edge="ink", width=style.CTRL)
    a.region([(x0, -t2), (x1, -t2), (x1, -t1), (x0, -t1)], color="accent", k=0.3, edge="ink", width=style.CTRL)
    # the leads of the secondary, up
    top = 0.75
    leads = [(0, x0 + 0.04), (400, x0 - 0.1)] + [(n, x * U) for n, x in TAPS[1:]]
    for n, x in leads:
        a.segment((x, t2), (x, top), color="ink", width=style.CTRL)
        a.text((x, top), str(n), pos="above" if n != 400 else "above left", size="small")
    a.arrow((x0 + 0.04, top - 0.18), (TAPS[1][1] * U, top - 0.18), color="ink", width=style.CTRL, both=True)
    a.label(((x0 + TAPS[1][1] * U) / 2, top - 0.18), "V_2", pos="below")
    # the primary, down to the phone and Rs
    y = -1.05
    ph.wire(a, [(x0 + 0.06, -t1), (x0 + 0.06, y)])
    ph.wire(a, [(x1 - 0.06, -t1), (x1 - 0.06, y)])
    ac_source(a, (x0 + 0.06, y), (x1 - 0.06 - 0.9, y), "phone", side=-1, words=True)
    ph.resistor(a, (x1 - 0.06 - 0.9, y), (x1 - 0.06, y), r"R_\mathrm{s}", size=0.5, side=-1)
    a.arrow((x0 + 0.2, -0.45), (x1 - 0.2, -0.45), color="ink", width=style.CTRL, both=True)
    a.label(((x0 + x1) / 2, -0.45), "V_1", pos="above")
    a.arrow((x1 - 0.92, y + 0.22), (x1 - 0.1, y + 0.22), color="ink", width=style.CTRL, both=True)
    a.label((x1 - 0.51, y + 0.22), "V_R", pos="above")
    a.caption = "the nail transformer"

    ac_source(b, (0, 0), (0, 1.6), "phone", side=1, words=True)
    ph.wire(b, [(0, 1.6), (0.25, 1.6)])
    ph.resistor(b, (0.25, 1.6), (1.15, 1.6), r"R_\mathrm{f}", size=0.6)
    ph.wire(b, [(1.15, 1.6), (2.9, 1.6)])
    ph.wire(b, [(0, 0), (2.9, 0)])
    ph.inductor(b, (1.45, 1.6), (1.45, 0), "L_2", size=0.9, loops=5, side=-1)
    ph.capacitor(b, (2.05, 1.6), (2.05, 0), "C", side=1)
    ph.meter(b, (2.9, 1.6), (2.9, 0), "V", side=-1)
    for x in (1.45, 2.05):
        ph.junction(b, (x, 1.6))
        ph.junction(b, (x, 0))
    b.caption = "the LC circuit"
