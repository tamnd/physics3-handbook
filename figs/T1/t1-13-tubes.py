"""T1, Chapter 13, fig:rgs-tubes. A sealed tube of carbon dioxide at its critical density as it warms.

Four temperatures of the coexistence data [@lemmon2026] nearest to 5, 19 and 28 °C, and 31 °C. The densities of the
liquid and of the vapour in kg/m3 are printed and set the grey tones. The height of the surface follows from the mass
in the tube: the share of the liquid is (rho_c - rho_v)/(rho_l - rho_v).
"""

from _t1_13 import CRIT, NIST, rect, rows

from phb.figlib import FULL, figure, style, tint

M, RC = CRIT["CO2"]["M_g_mol"], CRIT["CO2"]["rhoc_mol_L"] * CRIT["CO2"]["M_g_mol"]
S = [(r["T_K"] - 273.15, M * r["rho_l"], M * r["rho_v"]) for r in rows(NIST, "coexistence") if r["formula"] == "CO2"]
PICK = [min(S, key=lambda q: abs(q[0] - t)) for t in (5, 19, 28)]
SHARE = [(RC - v) / (x - v) for _, x, v in PICK]
assert round(RC) == 468 and all(0.4 < s < 0.52 for s in SHARE)

ALT = ("Four sealed glass tubes side by side. At 5 degrees Celsius a dark liquid of 895 kilograms per cubic metre "
       "fills the lower 45 per cent under a pale vapour of 115. At 19 degrees the numbers are 786 and 185, and the "
       "tones are closer. At 28 degrees they are 657 and 288, and the surface is faint. At 31 degrees the whole tube "
       "has one tone, 468.")


@figure("t1-13-tubes", size=(FULL, 2.5), alt=ALT)
def tubes(c):
    h, w = 1.6, 0.3
    for k in range(4):
        x = 1.35 * k
        t, dense, thin = PICK[k] if k < 3 else (31.0, RC, RC)
        s = SHARE[k] if k < 3 else 0.5
        rect(c, x, 0, x + w, s * h, tint("ink", 1 - 0.75 * dense / 1000), color=None)
        rect(c, x, s * h, x + w, h, tint("ink", 1 - 0.75 * thin / 1000), color=None)
        if k < 3:
            c.path([(x, s * h), (x + w, s * h)], color="ink", width=style.CONSTR)
            c.label((x + w, s * h / 2), f"{dense:.0f}", pos="right", gap=4, size="footnotesize")
            c.label((x + w, (1 + s) * h / 2), f"{thin:.0f}", pos="right", gap=4, size="footnotesize")
        else:
            c.label((x + w, h / 2), f"{RC:.0f}", pos="right", gap=4, size="footnotesize")
        rect(c, x, 0, x + w, h, width=style.CURVE)
        c.label((x + w / 2, 0), rf"{t:.0f}\ ^\circ\mathrm{{C}}", pos="below", gap=5)
