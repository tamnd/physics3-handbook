"""E2, Chapter 4, fig:trn-saturation. The load line of the relay coil of the opening, 70 ohm from 5.0 V, on the output
curves of the 2N3904 model (beta = 150) for base currents of 0.1 to 0.4 mA and 6.7 mA.

The three points of the switch: off, with no base current, at 5.0 V and no current; half on, with 0.2 mA, at 2.85 V
and 30.7 mA, where the transistor takes 87 mW; on, with 6.7 mA, saturated at 0.17 V and 69 mA, where it takes 12 mW.
"""

from _e2_04 import R_COIL, V_CC, ic_of, on_load_line

from phb.figlib import figure, style
from phb.figlib import physics as ph

IBS = (0.1e-3, 0.2e-3, 0.3e-3, 0.4e-3)
IB_ON = 6.7e-3
VB, IB_ = on_load_line(0.2e-3, V_CC, R_COIL)
VC, IC_ = on_load_line(IB_ON, V_CC, R_COIL)
assert abs(VB * IB_ - 0.0875) < 0.001 and abs(VC * IC_ - 0.0117) < 0.001 and abs(IC_ - 0.069) < 0.0005

ALT = ("A graph of the collector current, from 0 to 100 milliamperes, against the voltage from collector to "
       "emitter, from 0 to 6 volts. Four flat curves for base currents of 0.1 to 0.4 milliamperes lie at about 15, "
       "30, 45 and 60 milliamperes. A fifth curve, for 6.7 milliamperes, rises almost straight up at the left edge. "
       "A straight load line falls from 71 milliamperes at no voltage to no current at 5 volts. Three dots on it are "
       "marked off, at 5 volts and no current; half on, at 2.85 volts and 31 milliamperes, 87 milliwatts; and on, "
       "at 0.17 volts and 69 milliamperes, 12 milliwatts.")


@figure("e2-04-saturation", size=(4.4, 2.4), alt=ALT)
def saturation(c):
    f = ph.Frame(c, (0, 6.0), (0, 100), box=(0, 0, 3.0, 2.0))
    f.axes(r"V_\mathrm{CE}", r"I_\mathrm{C}", "V", "mA", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 20, 40, 60, 80, 100],
           grid=False)
    for ib in IBS:
        f.curve(lambda v, ib=ib: max(0.0, 1e3 * ic_of(ib, v)), 0, 6.0, color="muted", width=style.VECTOR, n=240)
        c.label(f(6.0, 1e3 * ic_of(ib, 6.0)), f"{ib * 1e3:.1f}" + r"\ \mathrm{mA}", pos="right", size="scriptsize",
                color="muted")
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if ic_of(IB_ON, m) > 0.1 else (m, hi)
    f.curve(lambda v: max(0.0, 1e3 * ic_of(IB_ON, v)), 0, lo, color="muted", width=style.VECTOR, n=200)
    c.label(f(lo, 100), r"6.7\ \mathrm{mA}", pos="right", size="scriptsize", color="muted")
    f.curve(lambda v: 1e3 * (V_CC - v) / R_COIL, 0, V_CC, color="accent", width=style.CURVE)
    c.text(f(3.9, 1e3 * (V_CC - 3.9) / R_COIL), "load line", pos="above right", size="footnotesize",
           color="accent", halo=True)
    f.point(V_CC, 0, r=1.9)
    c.text(f(V_CC, 0), "off", pos="above right", size="footnotesize")
    f.point(VB, 1e3 * IB_, r=1.9)
    c.text(f(VB + 0.1, 1e3 * IB_), "half on, 87 mW", pos="above right", size="footnotesize", halo=True)
    f.point(VC, 1e3 * IC_, r=1.9)
    c.text(f(VC + 0.12, 1e3 * IC_ + 4), "on, 12 mW", pos="above right", size="footnotesize", halo=True)
