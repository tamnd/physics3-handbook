---
title: "Lab: a tin in a tray of water"
---

In E1 two tins in salt water were the electrodes, a battery drove the current, and the probe mapped the equipotentials between them (@lab:pot-tray-map). Here the tin is the body in the field. Foils at the ends of the tray are the electrodes, and the source is a tone of \qty{1}{kHz} from the headphone output of a laptop or a phone. With an alternating current the bare tin is a conductor and the taped tin an insulator (@sec:bnd-cylinders). The probe is a pair of pins \qty{5}{mm} apart, so the meter reads the field directly: the voltage between the pins divided by \qty{5}{mm}. The lab tests the factor 2 at the front of the bare tin and at the side of the taped tin, and the few per cent of the real tray (@sec:bnd-relaxation).

::: lab lab:bnd-can-in-tray (A tin in a tray of tap water) {kind=home kit=maker}
*Goal.* Measure the field along the axis in front of a bare tin and across at the side of the same tin wrapped in tape, fit each profile with a line against $a^2/s^2$, and compare the field at the surface with $2E_0$ and with the tray computed on a grid.

*Kit.* A clear plastic tray about \qty{36}{cm} by \qty{30}{cm} with a flat bottom, kitchen aluminium foil and four clothes pegs, tap water, a full, unopened food tin of \qty{73}{mm}, a sheet of fine sandpaper, a roll of plastic tape, a sheet of squared paper, a ruler. A laptop or a phone with a headphone output and a tone generator, an old headphone lead with its plug, cut open. A true-RMS multimeter whose AC range is specified to \qty{1}{kHz}, with two leads. Two pins and a strip of stiff card.

*Steps.*

1. Touch the wall of the tin at two places with the leads of the meter on its resistance range. Bare metal reads below about \qty{1}{\ohm}; a lacquered tin reads open. Rub such a tin bright with sandpaper below the water line. Draw on the squared paper the outline of the tray, its centre, the axis from the middle of one short end to the other, and the line across through the centre. Put the paper under the tray.
2. Line each short end with a strip of foil from the bottom up over the rim, and clip it with two pegs. Pour in tap water to a depth of \qty{1.0}{cm}. The tray must stand level.
3. Join the tip and the sleeve of the cut headphone lead to the two foils. Play a tone of \qty{1}{kHz} and set the volume so that the meter, on its AC range, reads about \qty{0.9}{V} between the foils.
4. Push the two pins through the card \qty{5.0}{mm} apart and join them to the leads of the meter. Hold the card upright, with both tips on the bottom and the line between them along the axis. This is the probe (@fig:bnd-lab (a)). Set the meter to an AC range that resolves \qty{0.1}{mV}.
5. With no tin in the tray, read the probe at the centre and at four points \qty{5}{cm} from it. Their mean is $R_0$, and the field of the empty tray is $E_0 = R_0/\qty{5}{mm}$.
6. Stand the bare tin at the centre. Read the probe on the axis in front of the tin, with the centre of the probe at $d = 5$, $7.5$, $10$, $15$, $20$, $30$, $40$, $60$ and \qty{80}{mm} from the surface of the tin, the pins still along the axis. Repeat the closest three points behind the tin as a check.
7. Take out the tin, dry it, and wrap it in two layers of tape from its bottom edge to well above the water. Stand it at the centre again. Read the probe, with the pins along the axis, on the line across at the side of the tin, at the same distances $d$ from its surface.
8. For each reading $R$ find $E/E_0 = R/R_0$ and the distance $s = a + d$ from the axis, with $a = \qty{36.5}{mm}$. Plot $E/E_0$ against $a^2/s^2$ for each tin, and fit a straight line.

::: safety
Use only the headphone output of a laptop or a phone, below \qty{2}{V}, and run the laptop on its battery. Never put a mains lead or a charger near the water. Keep the laptop away from the tray, and wipe up spilled water at once.
:::
:::

::: figure fig:bnd-lab {fig=e4-01-lab width=1}
(a) The set-up seen from above: the tray with the foils at the two short ends joined to the headphone output, the tin at the centre, and the probe of two pins \qty{5}{mm} apart joined to the meter. The dots mark the places of the probe in steps 6 and 7, on the axis in front of the bare tin and on the line across at the side of the taped tin. (b) The simulated readings $E/E_0$ against $a^2/s^2$ for the bare tin (ink dots) and the taped tin (accent dots), with their fitted lines, the line $1 + a^2/s^2$ of open water (dashed), and the computed tray (thin lines). The fitted lines reach 2.07 and 1.93 at the surface, $a^2/s^2 = 1$.
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They were computed from the field of the tray of @sec:bnd-relaxation for a probe \qty{5}{mm} long, with $R_0 = \qty{12.5}{mV}$, a random error of \qty{0.3}{mm} in the place of the probe and \qty{0.05}{mV} in the reading, rounded to \qty{0.1}{mV}. With no tin the five readings were 12.4, 12.4, 12.6, 12.5 and \qty{12.5}{mV}, so $R_0 = \qty{12.48}{mV}$ and $E_0 = \qty{2.50}{V/m}$. Make your own tray and use your own numbers.

| $d$ (\unit{mm}) | $a^2/s^2$ | bare tin, front (\unit{mV}) | taped tin, side (\unit{mV}) |
| --- | --- | --- | --- |
| 5 | 0.774 | 23.0 | 21.4 |
| 7.5 | 0.688 | 22.0 | 20.4 |
| 10 | 0.616 | 20.7 | 19.7 |
| 15 | 0.502 | 19.4 | 18.2 |
| 20 | 0.417 | 18.2 | 17.2 |
| 30 | 0.301 | 16.8 | 15.8 |
| 40 | 0.228 | 15.9 | 15.0 |
| 60 | 0.143 | 14.8 | 14.1 |
| 80 | 0.098 | 14.4 | 13.6 |

*The fit.* In open water the field of the bare tin on the axis is $E_0(1 + Ka^2/s^2)$ with $K = 1$, and the field at the side of the taped tin is $E_0(1 - Ka^2/s^2)$ with $K = -1$ (@eq:bnd-contrast). So a line $E/E_0 = c_0 + c_1a^2/s^2$ should have $c_0 = 1$ and $c_1 = \pm K$. The least-squares lines through the nine points of each tin [@taylor1997] are
$$ \text{bare:}\quad c_0 = 1.040(8) , \quad c_1 = 1.029(16) ; \qquad \text{taped:}\quad c_0 = 0.992(4) , \quad c_1 = 0.935(9) , $$
and the points scatter about them by 0.011 and 0.006. At the surface, $a^2/s^2 = 1$, the lines give $c_0 + c_1 = 2.069(10)$ for the bare tin and $1.927(6)$ for the taped tin. The ratio $c_1/c_0$ is $0.99(2)$ for the bare tin, against $K = 1$, and $0.94(1)$ for the taped tin, against $-K = 1$.

*What the lab shows.* Near the tins the field nearly doubles: the readings at \qty{5}{mm} are 1.84 and 1.71 times $E_0$, and the lines reach 2.07 and 1.93 at the surface. So a tin of metal is a conductor at \qty{1}{kHz}, and the same tin in tape an insulator, as @eq:bnd-surface-layer says. The readings also go beyond open water. Far from the bare tin they stay above the line $1 + a^2/s^2$: at \qty{80}{mm} the reading is $1.154E_0$, where open water gives $1.098E_0$ for this probe, and $c_0 = 1.040(8)$ instead of 1. The bare tin is a short cut in the water, so the same voltage between the foils drives more current through the tray, and the field rises everywhere. For the taped tin $c_0$ is below 1 for the same reason the other way round. The computed tray gives the lines $c_0 = 1.042$, $c_1 = 1.020$ and $c_0 = 0.987$, $c_1 = 0.949$, within one or two of their uncertainties of the fits, and the field at the surface $2.064E_0$ and $1.946E_0$ (@tbl:bnd-tray). The lines miss the surface values by up to 1 %, because the field of the tray is not exactly linear in $a^2/s^2$ and because the probe of \qty{5}{mm} averages a field that changes fast near the tin (@exr:bnd-probe-length). On a real tray, a profile in front of the tin that differs from the one behind it is the mark of a tray that does not stand level, or of a tin off the centre.
