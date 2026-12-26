"""S15, Chapter 5 (Power), part W2: the numbers of the sections sec:pwr-efficiency, sec:pwr-stairs-lab and
sec:pwr-misconceptions, and the drawing helpers of their figures s15-05-... The numbers need no phb and no numpy, so
`python3 _s15_05b.py` prints every number that the text gives; the helpers at the end draw with phb and take the
colours of the stores from _s15_03a.py. g is \\const{g}, 9.81 m/s^2. The motor is a made-up case, the efficiencies of
real machines come from the sources named below, and the lab readings are simulated.

MOTOR (ex:pwr-motor, fig:pwr-ex-motor): an electric motor lifts a load of 10 kg by 2.0 m and takes in 300 J of
electrical energy, in 4.0 s. Useful energy out: U_g = m g h = 196.2 J, so eta = 196.2 / 300 = 0.654, about 65 %, and
103.8 J (34.6 %) becomes thermal energy. In powers: P_in = 300 J / 4.0 s = 75 W, P_out = 49.05 W, the same ratio.
CAR (fig:pwr-car): a petrol engine turns about 30 % of the chemical energy of its fuel into work (urone2022, Table
7.2, "gasoline engine 30"); for each 100 J of fuel, 30 J of work and 70 J of thermal energy.
LAMPS (fig:pwr-lamps): a 60 W filament lamp gives out about 5 W as light and 55 W as thermal energy (urone2022,
Section 7.7), eta = 5 / 60 = 0.0833, about 8 %. An LED lamp from the
Energy Star list gives out 81 lm for each watt (doe2022ssl, Table 2.3), and the luminous efficacy of radiation of a
typical white LED is 323 lm/W (doe2022ssl, p. 107), so eta = 81 / 323 = 0.251, about 25 %; the figure draws 25 %.
MUSCLE: about 20 % for cycling and climbing (urone2022, Table 7.2). Large electric motors: about 98 % (same table).
CHAIN (ex:pwr-chain, fig:pwr-chain, the still of the moving figure pwr-sankey): a coal power station, eta = 0.42
(urone2022, Table 7.2), the power lines, eta = 0.95 (eia2023td: about 5 % of the electricity is lost in transmission
and distribution), and the motor of ex:pwr-motor, eta = 0.654. eta = 0.42 x 0.95 x 0.654 = 0.260946, about 26 %.
For the 300 J that the motor takes in, the station sends 300 / 0.95 = 315.79 J and burns 315.79 / 0.42 = 751.88 J of
the chemical energy of coal. Wasted: 436.09 J at the station, 15.79 J in the lines, 103.8 J in the motor; useful
196.2 J; 196.2 / 751.88 = 0.260946 again.
LAB (sec:pwr-stairs-lab, lab:pwr-stairs, fig:pwr-lab-setup, fig:pwr-lab-plot, the still of the moving figure
pwr-stairs): simulated readings. A pupil of 55.0 kg (bathroom scale) climbs a flight of 16 steps, each 0.170 m high
(tape measure), so Delta h = 2.72 m. The model: at a steady pace one climb takes 8.0 s; each reading is 8.0 s plus a
Gaussian scatter of standard deviation 0.25 s (the pace and the hand timing change from climb to climb), with the
seed LAB_SEED, rounded to 0.01 s. Five climbs. The mean, the half range (the rule of S14 sec:msr-how-sure), the
result t = 8.0 s +- 0.3 s, and P = m g Delta h / t with the same relative uncertainty, 3.75 %.
"""

import math
import random

G = 9.81

# ---- MOTOR ----
MO_M, MO_H, MO_EIN, MO_T = 10.0, 2.0, 300.0, 4.0
MO_UG = MO_M * G * MO_H
MO_ETA = MO_UG / MO_EIN
MO_ETH = MO_EIN - MO_UG
MO_PIN, MO_POUT = MO_EIN / MO_T, MO_UG / MO_T
assert f"{MO_UG:.1f}" == "196.2" and f"{MO_ETA:.3f}" == "0.654" and round(100 * MO_ETA) == 65
assert f"{MO_ETH:.1f}" == "103.8" and round(100 * MO_ETH / MO_EIN) == 35
assert f"{MO_PIN:.0f}" == "75" and f"{MO_POUT:.2f}" == "49.05" and abs(MO_POUT / MO_PIN - MO_ETA) < 1e-12
# estimate: m g h with g about 10, eta about 200 / 300 = 2/3
assert abs(MO_M * 10 * MO_H / MO_EIN - 2 / 3) < 1e-12

# ---- CAR and LAMPS (for each 100 J that goes in) ----
CAR_ETA = 0.30
CAR_W, CAR_TH = 100 * CAR_ETA, 100 * (1 - CAR_ETA)
LA_P, LA_LIGHT = 60.0, 5.0
LA_TH = LA_P - LA_LIGHT
LA_ETA = LA_LIGHT / LA_P
assert f"{LA_ETA:.4f}" == "0.0833" and round(100 * LA_ETA) == 8 and LA_TH == 55
LED_LM, LED_LER = 81.0, 323.0  # lm/W of the lamp, lm/W of its light (doe2022ssl)
LED_ETA = round(LED_LM / LED_LER, 2)
assert LED_ETA == 0.25
FIL_DRAW = 8.0                 # J of light for each 100 J, as drawn (8.3 % of urone2022)
MUSCLE = 0.20
MOTOR_BIG = 0.98

# ---- CHAIN ----
CH_ST, CH_LINE, CH_MO = 0.42, 0.95, MO_ETA
CH_ETA = CH_ST * CH_LINE * CH_MO
CH_SENT = MO_EIN / CH_LINE
CH_COAL = CH_SENT / CH_ST
CH_WST, CH_WLINE, CH_WMO = CH_COAL - CH_SENT, CH_SENT - MO_EIN, MO_ETH
assert f"{CH_ETA:.6f}" == "0.260946" and round(100 * CH_ETA) == 26
assert f"{CH_SENT:.2f}" == "315.79" and f"{CH_COAL:.2f}" == "751.88" and round(CH_COAL) == 752
assert f"{CH_WST:.2f}" == "436.09" and f"{CH_WLINE:.2f}" == "15.79" and f"{CH_WMO:.1f}" == "103.8"
assert abs(MO_UG / CH_COAL - CH_ETA) < 1e-12
assert abs(CH_WST + CH_WLINE + CH_WMO + MO_UG - CH_COAL) < 1e-9
# per 100 J of coal, for the shares in the figure
CH_SHARES = [100 * x / CH_COAL for x in (CH_WST, CH_WLINE, CH_WMO, MO_UG)]
assert [round(x) for x in CH_SHARES] == [58, 2, 14, 26]

# ---- LAB (simulated) ----
LAB_SEED = 21
LAB_M, LAB_N, LAB_STEP = 55.0, 16, 0.170
LAB_DH = LAB_N * LAB_STEP
LAB_TRUE, LAB_SIG = 8.0, 0.25
_r = random.Random(LAB_SEED)
LAB_T = [round(_r.gauss(LAB_TRUE, LAB_SIG), 2) for _ in range(5)]
assert LAB_T == [8.19, 8.33, 7.81, 7.79, 8.09]
LAB_SUM = sum(LAB_T)
LAB_MEAN = LAB_SUM / 5
LAB_HALF = (max(LAB_T) - min(LAB_T)) / 2
assert f"{LAB_DH:.2f}" == "2.72" and f"{LAB_SUM:.2f}" == "40.21" and f"{LAB_MEAN:.3f}" == "8.042"
assert f"{max(LAB_T) - min(LAB_T):.2f}" == "0.54" and f"{LAB_HALF:.2f}" == "0.27"
LAB_TR, LAB_DT = 8.0, 0.3        # the result: half the range to one figure, the mean to the same place
assert round(LAB_HALF, 1) == LAB_DT and round(LAB_MEAN, 1) == LAB_TR
LAB_WEIGHT = LAB_M * G
LAB_E = LAB_WEIGHT * LAB_DH
LAB_P = LAB_E / LAB_TR
LAB_REL = LAB_DT / LAB_TR
LAB_DP = LAB_P * LAB_REL
assert f"{LAB_WEIGHT:.2f}" == "539.55" and f"{LAB_E:.1f}" == "1467.6" and round(LAB_E) == 1468
assert f"{LAB_P:.2f}" == "183.45" and f"{100 * LAB_REL:.2f}" == "3.75" and f"{LAB_DP:.2f}" == "6.88"
assert round(LAB_P) == 183 and round(LAB_DP) == 7
# estimate: 550 N x 2.7 m / 8 s, about 190 W
assert round(550 * 2.7 / 8) == 186
# the power of each climb, all inside 183 W +- 7 W
LAB_PS = [LAB_E / t for t in LAB_T]
assert all(176 <= p <= 190 for p in LAB_PS)
# the other uncertainties: the scale to 0.5 kg, each step to 1 mm
LAB_RM, LAB_RH = 0.5 / LAB_M, 0.001 / LAB_STEP
assert f"{100 * LAB_RM:.1f}" == "0.9" and f"{100 * LAB_RH:.1f}" == "0.6"
# what the power leaves out: K at the top below 1/2 m (1 m/s)^2; the body takes in about P / 0.20
LAB_KMAX = 0.5 * LAB_M * 1.0 ** 2
assert LAB_KMAX == 27.5 and f"{100 * LAB_KMAX / LAB_E:.1f}" == "1.9"
LAB_BODY = LAB_P / MUSCLE
assert round(LAB_BODY) == 917

# ---- MISCONCEPTIONS ----
TWICE = 2 ** (1 / 3)
assert f"{TWICE:.2f}" == "1.26"
# a kettle of 2.0 kW for 3 min against a phone charger of 5 W for 2 h (power is not energy)
KET_E, CHG_E = 2000 * 180, 5 * 7200
assert KET_E == 360000 and CHG_E == 36000

try:                            # the drawing helpers need phb and numpy; the numbers above do not
    import numpy as np
    from _s15_03a import BAR_COLORS
    from phb.figlib import style
except ImportError:             # plain python3: print the numbers only
    np = style = None
    BAR_COLORS = {"K": "series5", "Ug": "series1", "Us": "series4", "W": "muted", "Eth": "series2"}

# the colours of the bands: the stores of _s15_03a.py, and three more for this chapter
FLOW = dict(BAR_COLORS, chem="series3", elec="muted", light="series4")


# ---- the drawing helpers ----

def sankey_chain(c, p, total, steps, scale, xe, drop, first, head=0.14, r0=0.1):
    """A Sankey diagram of several steps, flowing to the right, in the style of sankey of _s15_04b.py: a band
    `scale` * total wide (upright) whose lower edge starts at p, with its top edge level all the way. steps is a
    list of (xs, loss, key, loss_key): at x = xs a band of `loss` leaves from the bottom of the band, bends down
    through a quarter turn and runs down to y = p[1] - drop, filled in the colour of loss_key, and the band that runs
    on takes the colour of key. first is the colour key of the band that enters. The band left after the last step
    runs on to x = xe. Each band ends in an arrow head `head` long. Gives back the middle of the straight end and a
    list of the middles of the ends of the bent bands."""
    x0, y0 = float(p[0]), float(p[1])
    top = y0 + scale * total
    keep, x, col = float(total), x0, FLOW[first]
    tips = []
    yb_end = y0 - drop
    for xs, loss, key, lkey in steps:
        w = scale * keep
        yb = top - w
        c.path([(x, yb), (xs, yb), (xs, top), (x, top)], color=col, width=style.CTRL, closed=True,
               fill=f"{col}!35")
        wr = scale * loss
        r = 0.25 * w + r0
        cx, cy = xs, yb - r
        lc = FLOW[lkey]
        inner = [(cx + r * math.sin(math.radians(a)), cy + r * math.cos(math.radians(a))) for a in range(0, 91, 5)]
        outer = [(cx + (r + wr) * math.sin(math.radians(a)), cy + (r + wr) * math.cos(math.radians(a)))
                 for a in range(90, -1, -5)]
        lx, rx = cx + r, cx + r + wr
        end = [(lx, yb_end), (lx - 0.06, yb_end), ((lx + rx) / 2, yb_end - head), (rx + 0.06, yb_end), (rx, yb_end)]
        c.path(inner + end + outer, color=lc, width=style.CTRL, closed=True, fill=f"{lc}!35")
        tips.append((cx + r + wr / 2, yb_end - head))
        keep -= loss
        x, col = xs, FLOW[key]
    w = scale * keep
    yb = top - w
    pts = [(x, yb), (xe, yb), (xe, yb - 0.06), (xe + head, yb + w / 2), (xe, top + 0.06), (xe, top), (x, top)]
    c.path(pts, color=col, width=style.CTRL, closed=True, fill=f"{col}!35")
    return (xe + head, yb + w / 2), tips


def motor(c, p, w=0.5, h=0.34, drum=0.09):
    """An electric motor seen from the side: a box w by h with its centre at p, a drum of radius `drum` on its
    shaft in front, and two leads out of the back. Gives back the centre of the drum and the end of the leads."""
    x, y = float(p[0]), float(p[1])
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.04, color="ink", width=style.VECTOR,
                   fill="muted!35")
    for k in (-1, 1):
        c.path([(x - w / 2 + 0.1, y + k * 0.06), (x + w / 2 - 0.1, y + k * 0.06)], color="ink",
               width=style.CONSTR)
    d = (x + w / 2 + drum, y)
    c.path([(x + w / 2, y), d], color="ink", width=style.VECTOR)
    c.circle(d, drum, color="ink", width=style.VECTOR, fill="white")
    lead = (x - w / 2 - 0.35, y)
    for k in (-1, 1):
        c.path([(x - w / 2, y + k * 0.05), (x - w / 2 - 0.12, y + k * 0.05), lead], color="ink",
               width=style.CTRL)
    return d, lead


def stopwatch(c, p, r=0.1):
    """A stopwatch with its centre at p: a round face of radius r with a button on top and one hand."""
    x, y = float(p[0]), float(p[1])
    c.path([(x, y + r), (x, y + r + 0.04)], color="ink", width=style.VECTOR)
    c.path([(x - 0.03, y + r + 0.05), (x + 0.03, y + r + 0.05)], color="ink", width=style.VECTOR)
    c.circle((x, y), r, color="ink", width=style.VECTOR, fill="white")
    c.path([(x, y), (x + 0.6 * r, y + 0.5 * r)], color="ink", width=style.CTRL)


if __name__ == "__main__":
    print(f"motor: U_g = {MO_UG:.4f} J, eta = {MO_ETA:.5f}, E_th = {MO_ETH:.4f} J, P_in = {MO_PIN:.3f} W,"
          f" P_out = {MO_POUT:.4f} W")
    print(f"car: {CAR_W:.0f} J work, {CAR_TH:.0f} J thermal per 100 J; lamp: eta = {LA_ETA:.5f}, thermal {LA_TH} W;"
          f" LED drawn {LED_ETA:.2f}")
    print(f"chain: eta = {CH_ETA:.6f}, sent {CH_SENT:.4f} J, coal {CH_COAL:.4f} J, wasted {CH_WST:.4f},"
          f" {CH_WLINE:.4f}, {CH_WMO:.4f} J, useful {MO_UG:.4f} J; shares {[round(x, 2) for x in CH_SHARES]}")
    print(f"lab: dh = {LAB_DH:.3f} m, times {LAB_T}, sum {LAB_SUM:.2f}, mean {LAB_MEAN:.4f}, half range"
          f" {LAB_HALF:.4f}, result {LAB_TR} +- {LAB_DT} s")
    print(f"  weight {LAB_WEIGHT:.3f} N, energy {LAB_E:.4f} J, P = {LAB_P:.4f} W, rel {100 * LAB_REL:.3f} %,"
          f" dP = {LAB_DP:.4f} W, each climb {[round(x, 2) for x in LAB_PS]}")
    print(f"  m {100 * LAB_RM:.3f} %, step {100 * LAB_RH:.3f} %, K max {LAB_KMAX} J = {100 * LAB_KMAX / LAB_E:.3f} %,"
          f" body {LAB_BODY:.2f} W")
    print(f"twice the power: speed x {TWICE:.5f}; kettle {KET_E} J, charger {CHG_E} J")
