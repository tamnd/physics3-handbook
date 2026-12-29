"""B2, Chapter 4, fig:pwp-pinch, Section 4. The heat recovery steam generator with one pressure of 10 MPa behind the
OGT5-4000F: the temperature of the exhaust and of the water against the heat that the water has taken in, in MW.
The exhaust is 724 kg/s of nitrogen with the JANAF enthalpies (refs/chase1998), linear between the rows of 100 K;
it enters at 599 °C. The water comes from the condenser at 5 kPa (33 °C) through the feed pump, boils at 311 °C and
leaves at 565 °C, from the steam tables of Section 2 (data/B2/steam-tables, refs/lemmon2026). The gas at the pinch
is 10 K hotter than the boiling water. The asserts check the numbers of the text: 223 MW above the pinch,
104.5 kg/s of steam, 132 MW to warm the liquid, the gas out at 149 °C."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import FEED, ISO, K0, SAT, at_T  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M_N2 = 0.0280134
JANAF = [(298.15, 0.0), (300, 0.054), (400, 2.971), (500, 5.911), (600, 8.894), (700, 11.937), (800, 15.046),
         (900, 18.223)]
MG = 724.0


def h_gas(T):
    """kJ/kg of nitrogen above 298.15 K."""
    for (a, ha), (b, hb) in zip(JANAF, JANAF[1:]):
        if a <= T <= b:
            return (ha + (hb - ha) * (T - a) / (b - a)) / M_N2
    raise ValueError(T)


def t_gas(h):
    lo, hi = 298.15, 900.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h_gas(mid) < h else (lo, mid)
    return (lo + hi) / 2


T_IN, T_STEAM = 599 + K0, 565 + K0
c, s10 = SAT["0.005"], SAT["10"]
H_FEED = c["h_l"] + c["v_l"] * (10 * 1000 - 5)
H_STEAM = at_T("10", T_STEAM)[0]
T_PINCH = s10["T_K"] + 10
Q_HI = MG * (h_gas(T_IN) - h_gas(T_PINCH)) / 1000
M_W = Q_HI * 1000 / (H_STEAM - s10["h_l"])
Q_ECO = M_W * (s10["h_l"] - H_FEED) / 1000
Q_ALL = Q_HI + Q_ECO
T_OUT = t_gas(h_gas(T_PINCH) - Q_ECO * 1000 / MG)
Q_BOIL = Q_ECO + M_W * (s10["h_v"] - s10["h_l"]) / 1000
assert round(c["T_K"] - K0) == 33 and round(s10["T_K"] - K0) == 311 and round(Q_HI) == 223
assert round(M_W, 1) == 104.5 and round(Q_ECO) == 132 and round(T_OUT - K0) == 149 and round(T_PINCH - K0) == 321


def q_water(h):
    return M_W * (h - H_FEED) / 1000


liquid = [(0.0, c["T_K"] - K0)] + [(q_water(h), t - K0) for t, h, _ in FEED if t > 316] + \
    [(q_water(h), t - K0) for t, h, _, phase in ISO["10"] if phase == "liquid"]
liquid.append((Q_ECO, s10["T_K"] - K0))
vapour = [(q_water(h), t - K0) for t, h, _, phase in ISO["10"] if phase == "vapor" and t <= T_STEAM + 1e-6]
WATER = liquid + vapour
GAS = [(Q_ALL - MG * (h_gas(T_IN) - h_gas(t)) / 1000, t - K0) for t in
       [T_OUT + (T_IN - T_OUT) * k / 80 for k in range(81)]]
assert abs(WATER[-1][0] - Q_ALL) < 0.5 and abs(GAS[0][0]) < 1e-6

ALT = ("A graph of temperature in degrees Celsius, from 0 to 650, against the heat taken in by the water, in "
       "megawatts, from 0 to 400. The exhaust gas runs as a nearly straight line from 599 degrees at the right, at "
       "355 megawatts, down to 149 degrees at 0 on the left. The water starts at 33 degrees at 0, rises along a "
       "curve to 311 degrees at 132 megawatts, runs flat at 311 degrees while it boils, to about 270 megawatts, and "
       "then rises to 565 degrees at the right. The flat part is labelled boils at 311. Where the flat part begins, the gas is only 10 kelvin above the "
       "water, marked as the pinch.")


@figure("b2-04-pinch", size=(4.5, 2.7), aspect="auto", alt=ALT)
def pinch(c_):
    ph.plot_frame(c_, 0, 400, 0, 650, x="Q", xunit="MW", y="T", yunit="°C", xticks=[0, 100, 200, 300, 400],
                  yticks=[0, 200, 400, 600], grid=False)
    c_.curve(GAS, color="series2", width=style.CURVE)
    c_.curve(WATER, color="series1", width=style.CURVE)
    c_.text((250, 520), "exhaust gas", pos="above left")
    c_.text((210, 200), "water", pos="below")
    c_.text((Q_BOIL + 15, 420), "steam", pos="center")
    c_.text((Q_ALL, T_IN - K0), "599", pos="above")
    c_.text((Q_ALL, T_STEAM - K0), "565", pos="below right")
    c_.text((0, T_OUT - K0), "149", pos="below right")
    c_.text((200, s10["T_K"] - K0), "boils at 311", pos="above")
    c_.point((Q_ECO, s10["T_K"] - K0), r=1.6)
    c_.point((Q_ECO, T_PINCH - K0), r=1.6, color="series2")
    c_.text((Q_ECO - 8, 360), "pinch, 10 K", pos="left")
