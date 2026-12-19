"""E1, Chapter 4, fig:pot-electronvolt. Energies in electronvolts on a log scale.

Computed: k_B T at 300 K = 0.02585 eV; the electron after 100 V (ex:pot-electron-gun); the rest energies m_e c^2 =
511 keV and m_p c^2 = 938 MeV from constants.yaml; the energy that frees the electron of hydrogen, 13.6 eV, is the
Rydberg energy (in the circle model, ke^2/(2 a0)). Typical values: visible photons 1.8 to 3.1 eV (the mark is at
2.3 eV, green light of 540 nm), an X-ray tube of 100 kV, and about 200 MeV for the fission of a uranium nucleus.
"""

from _e1_04 import A0, C_LIGHT, E_CHARGE, K, K_B, M_E, M_P, log_scale

from phb.figlib import FULL, figure

KT = K_B * 300 / E_CHARGE
RY = K * E_CHARGE / (2 * A0)
MEC2 = M_E * C_LIGHT**2 / E_CHARGE
MPC2 = M_P * C_LIGHT**2 / E_CHARGE
assert abs(KT - 0.02585) < 1e-4 and abs(RY - 13.606) < 1e-3
assert abs(MEC2 - 510999) < 1 and abs(MPC2 - 938.272e6) < 1e3

ITEMS = [(KT, "heat at 300 K", "above"), (2.3, "visible light", "below", -0.85), (RY, "freeing H", "above"),
         (100.0, "electron, 100 V", "below", -1.35), (1e5, "X-ray tube", "above"), (MEC2, "electron mc²", "below"),
         (2e8, "uranium fission", "above"), (MPC2, "proton mc²", "below")]

ALT = ("A horizontal scale of energy in electronvolts, from 10 to the minus 2 to 10 to the 9. Marked from left to "
       "right: the thermal energy at room temperature, 0.026; a photon of visible light, about 2; the energy to free "
       "the electron of hydrogen, 13.6; an electron accelerated through 100 volts, 100; an X-ray tube, 100 thousand; "
       "the rest energy of the electron, 511 thousand; the fission of a uranium nucleus, 200 million; and the rest "
       "energy of the proton, 938 million.")


@figure("e1-04-electronvolt", size=(FULL, 1.6), alt=ALT)
def electronvolt(c):
    c.view(-0.5, 12.4, -1.7, 1.3)
    log_scale(c, -2, 9, 11.4, ITEMS, r"E\ (\mathrm{eV})")
