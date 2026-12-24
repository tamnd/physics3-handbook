"""F1, Chapter 12, fig:san-sn-events (lab:san-neutrino-speed). The neutrino events of SN 1987A from
data/A1/sn1987a-neutrinos (hirata1988, bratton1988, as printed by fiorillo2023): the energy of each event with its
error bar against its time after the first event of the same detector. Kamiokande II in filled dots in the accent,
IMB in larger open circles, and the five events of Kamiokande II flagged as background (event 6 and the late events
13 to 16) in small grey dots. The two brackets at the top give the time over which each detector saw its events
without the background, 12.44 s and 5.58 s.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _f1_01 import Frame
from _f1_12 import sn_events

EV = sn_events()
KII = [e for e in EV if e["detector"] == "Kamiokande II" and not e["background"]]
IMB = [e for e in EV if e["detector"] == "IMB"]
BG = [e for e in EV if e["background"]]
assert len(KII) == 11 and len(IMB) == 8 and len(BG) == 5 and not any(e["background"] for e in IMB)
assert min(e["energy_mev"] for e in KII + IMB) == 7.5 and max(e["energy_mev"] for e in KII + IMB) == 39
SPAN_K, SPAN_I = max(e["t_s"] for e in KII), max(e["t_s"] for e in IMB)
assert abs(SPAN_K - 12.44) < 0.005 and abs(SPAN_I - 5.58) < 0.005

ALT = ("A graph of the energy of each neutrino event, from 0 to 58 MeV up, against the time after the first event of "
       "each detector, from 0 to 25 seconds across. Eleven filled dots with error bars are the events of Kamiokande "
       "II: eight within the first 2 seconds, from 7.5 to 35 MeV, and three at 9.2, 10.4 and 12.4 seconds, from 9 to "
       "13 MeV. Eight open circles are the events of IMB, all within 5.6 seconds, from 19 to 39 MeV. Five small grey "
       "dots, one at 0.7 seconds and four from 17 to 24 seconds, all below 7 MeV, are the events taken as background."
       " Brackets at the top mark 12.44 seconds for Kamiokande II and 5.58 seconds for IMB.")


def bars(c, f, evs, **kw):
    pts = [f(e["t_s"], e["energy_mev"]) for e in evs]
    ph.errorbars(c, [p[0] for p in pts], [p[1] for p in pts], yerr=[e["energy_err"] * f.ky for e in evs], cap=2.0,
                 **kw)


def bracket(c, f, t1, y, words):
    a, b = f(0, y), f(t1, y)
    c.path([(a[0], a[1] - 0.05), a, b, (b[0], b[1] - 0.05)], color="ink", width=style.CTRL)
    c.text(b, words, pos="right", gap=4)


@figure("f1-12-sn-events", size=(FULL, 2.6), alt=ALT)
def sn_events_fig(c):
    f = Frame(c, (0.0, 25.0), (0.0, 58.0), (0.5, 0.4, 5.0, 2.4))
    f.axes(xlabel="time (s)", ylabel="energy (MeV)", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 10, 20, 30, 40, 50],
           grid=False)
    bars(c, f, BG, color="muted", r=1.3, hollow=True)
    bars(c, f, IMB, color="ink", r=2.5, hollow=True)
    bars(c, f, KII, color="accent", r=1.8)
    bracket(c, f, SPAN_K, 55.0, f"Kamiokande II, {len(KII)} events in {SPAN_K:.2f} s")
    bracket(c, f, SPAN_I, 50.0, f"IMB, {len(IMB)} events in {SPAN_I:.2f} s")
    c.text(f(20.7, 11.0), "background", pos="above", gap=2, color="mutedtext")
