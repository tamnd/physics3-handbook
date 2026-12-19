---
title: Solutions
---

## Check yourself

::: answer chk:cur-ready
1. $W = q\,\Delta V = \qty{3.0e-6}{C} \times \qty{12}{V} = \qty{3.6e-5}{J}$. The work is positive, because a positive charge moves to the lower potential.
2. $E = \Delta V/d = \qty{6.0}{V}/\qty{2.0e-3}{m} = \qty{3.0e3}{V/m}$.
3. The acceleration is $F/m$, so $v = Ft/m$.
4. $P = W/t = \qty{600}{J}/\qty{4.0}{s} = \qty{150}{W}$.
:::

::: answer chk:cur-current
1. In one minute the charge $Q = It = \qty{2.0}{A} \times \qty{60}{s} = \qty{120}{C}$ passes, so $N = Q/e = \qty{120}{C}/\const[4]{e} = 7.5 \times 10^{20}$ electrons.
2. No charge collects at the point, so the currents in and out are equal. Wire 3 carries $\qty{3.0}{A} - \qty{1.2}{A} = \qty{1.8}{A}$ away from the point.
3. By @eq:cur-drift, $v_\mathrm{d} = I/(neA)$. With the same $I$ and $A$, the drift speed in wire A is half the drift speed in wire B.
:::

::: answer chk:cur-ohm
1. The volume $LA$ stays the same, so when $L$ doubles, $A$ halves. By @eq:cur-wire-resistance, $R$ grows by $2 \times 2 = 4$, to $\qty{16}{Ω}$.
2. $R = \qty{5.0}{V}/\qty{0.25}{A} = \qty{20}{Ω}$, so $I = \qty{12}{V}/\qty{20}{Ω} = \qty{0.60}{A}$.
3. By @eq:cur-drude-sigma, $\sigma = ne^2\tau/m$, so the conductivity doubles and the resistivity halves.
:::

::: answer chk:cur-emf
1. The internal resistance takes $\qty{1.60}{V} - \qty{1.40}{V} = \qty{0.20}{V}$, so $r = \qty{0.20}{V}/\qty{0.50}{A} = \qty{0.40}{Ω}$.
2. $R = V^2/P = (\qty{230}{V})^2/\qty{60}{W} = \qty{880}{Ω}$. At half the voltage, $P = V^2/R$ is a quarter, $\qty{15}{W}$. In fact the filament is cooler at $\qty{115}{V}$, so its resistance is less and the power a little more than $\qty{15}{W}$.
3. The load $R = r = \qty{2.0}{Ω}$ takes the most power, $\mathcal{E}^2/4r = (\qty{12}{V})^2/(4 \times \qty{2.0}{Ω}) = \qty{18}{W}$.
:::

## Current and current density

::: answer exr:cur-charger
(a) $\qty{1.1e4}{C}$. (b) $6.7 \times 10^{22}$ electrons.
:::

::: solution exr:cur-charger
(a) $Q = It = \qty{2.0}{A} \times 1.5 \times \qty{3600}{s} = \qty{1.08e4}{C}$.

(b) $N = Q/e = \qty{1.08e4}{C}/\const[4]{e} = 6.7 \times 10^{22}$. This is about a tenth of a mole of electrons. They are not used up: the same number goes back to the charger through the other wire.
:::

::: answer exr:cur-beam
(a) $6.2 \times 10^{15}$ each second. (b) $2.1 \times 10^{8}$ in each metre.
:::

::: solution exr:cur-beam
(a) Each second the charge $\qty{1.0e-3}{C}$ arrives, so $N = \qty{1.0e-3}{C}/\const[4]{e} = 6.2 \times 10^{15}$ electrons.

(b) In one second the electrons that arrive fill $\qty{3.0e7}{m}$ of beam. So each metre holds $6.2 \times 10^{15}/(3.0 \times 10^{7}) = 2.1 \times 10^{8}$ electrons. This is the same reasoning as in @der:cur-drift, with the line density in place of the number density: $I = \lambda e v$, where $\lambda$ is the number of electrons per metre.
:::

::: answer exr:cur-step
(a) $\qty{1.6e6}{A/m^2}$ and $\qty{6.4e6}{A/m^2}$. (b) $\qty{1.2e-4}{m/s}$ and $\qty{4.7e-4}{m/s}$. (c) $\qty{0.027}{V/m}$ and $\qty{0.11}{V/m}$. (d) By the continuity equation.
:::

::: solution exr:cur-step
(a) The thick wire has $A = \pi(\qty{1.0e-3}{m})^2 = \qty{3.14e-6}{m^2}$, and $J = I/A = \qty{1.6e6}{A/m^2}$. The thin wire has a quarter of the area, so $J = \qty{6.4e6}{A/m^2}$.

(b) $v_\mathrm{d} = J/(ne)$. For the thick wire, $\qty{1.59e6}{A/m^2}/(\qty{8.47e28}{m^-3} \times \const[4]{e}) = \qty{1.2e-4}{m/s}$, and four times this, $\qty{4.7e-4}{m/s}$, for the thin wire.

(c) $E = \rho J$: $\qty{1.68e-8}{Ω m} \times \qty{1.59e6}{A/m^2} = \qty{0.027}{V/m}$ in the thick wire and $\qty{0.11}{V/m}$ in the thin wire.

(d) In a steady state the charge between any two cross sections does not change. By @eq:cur-continuity the current that enters a closed surface round the join equals the current that leaves it. The electrons go faster in the thin wire, as water goes faster in a narrow part of a pipe.
:::

::: answer exr:cur-aluminium-drift
(a) $\qty{1.81e29}{m^-3}$. (b) $\qty{1.1e-4}{m/s}$. (c) Less, about half.
:::

::: solution exr:cur-aluminium-drift
(a) One cubic metre holds $\qty{2.70e3}{kg}/\qty{0.02698}{kg/mol} = \qty{1.001e5}{mol}$ of atoms, or $\qty{1.001e5}{mol} \times \const[4]{N_A} = 6.03 \times 10^{28}$ atoms. With three electrons each, $n = \qty{1.81e29}{m^-3}$.

(b) $A = \pi(\qty{1.0e-3}{m})^2 = \qty{3.14e-6}{m^2}$, and $v_\mathrm{d} = I/(neA) = \qty{10}{A}/(\qty{1.81e29}{m^-3} \times \const[4]{e} \times \qty{3.14e-6}{m^2}) = \qty{1.1e-4}{m/s}$.

(c) Copper has $n = \qty{8.47e28}{m^-3}$, so the same current needs $\qty{2.3e-4}{m/s}$ there, about twice as much. Aluminium has more free electrons in each cubic metre, so each of them needs to drift less to carry the same charge each second.
:::

::: answer exr:cur-leaky-sphere
(a) $I = \sigma Q/\epsilon_0$. (c) $Q = Q_0\,\mathrm{e}^{-t/\tau}$, with $\tau \approx \qty{900}{s}$, or 15 minutes.
:::

::: hint exr:cur-leaky-sphere
By Gauss's law the flux of $\mathbf{E}$ through any sphere round the charge is $Q/\epsilon_0$, whatever its radius. Multiply by $\sigma$ to get the flux of $\mathbf{J}$, which is the current out. The current out is the rate at which $Q$ falls. For (d), think of the surfaces of the insulators, not of the air.
:::

## Resistance and resistivity

::: answer exr:cur-pt100
(a) $\qty{100}{°C}$. (b) $\qty{24.9}{°C}$. (c) About $\qty{1}{K}$ too high.
:::

::: solution exr:cur-pt100
(a) $R = R_0(1 + \alpha\,\Delta T)$ gives $\Delta T = (R/R_0 - 1)/\alpha = 0.385/\qty{3.85e-3}{1/K} = \qty{100}{K}$, so the temperature is $\qty{100}{°C}$. This is the point that sets $\alpha$ for this kind of thermometer.

(b) $\Delta T = 0.096/\qty{3.85e-3}{1/K} = \qty{24.9}{K}$, so $\qty{24.9}{°C}$.

(c) Each kelvin changes the resistance by $\qty{100}{Ω} \times \qty{3.85e-3}{1/K} = \qty{0.385}{Ω/K}$. So $\qty{0.4}{Ω}$ of extra wire reads as $\qty{1.0}{K}$ too much. Good meters measure the voltage with a second pair of wires that carry no current.
:::

::: answer exr:cur-filament
(a) $\qty{880}{Ω}$. (b) $\qty{59}{Ω}$; $\qty{3.9}{A}$ and $\qty{900}{W}$. (c) About $\qty{0.8}{m}$.
:::

::: solution exr:cur-filament
(a) $R = V^2/P = (\qty{230}{V})^2/\qty{60}{W} = \qty{882}{Ω}$.

(b) Cold, the resistivity is 15 times less, so $R = \qty{882}{Ω}/15 = \qty{59}{Ω}$. At the instant of switching on, $I = \qty{230}{V}/\qty{59}{Ω} = \qty{3.9}{A}$ and $P = (\qty{230}{V})^2/\qty{59}{Ω} = \qty{900}{W}$, 15 times the normal power. The filament heats in a few hundredths of a second, and the current falls to its normal value, $\qty{0.26}{A}$.

(c) The hot resistivity is $15 \times \qty{5.28e-8}{Ω m} = \qty{7.9e-7}{Ω m}$, and the area is $\pi(\qty{15e-6}{m})^2 = \qty{7.1e-10}{m^2}$. By @eq:cur-wire-resistance, $L = RA/\rho = \qty{882}{Ω} \times \qty{7.1e-10}{m^2}/\qty{7.9e-7}{Ω m} = \qty{0.79}{m}$. A straight filament of this length would not fit in the bulb, and in a coil each turn warms its neighbours, so less heat is lost and the filament needs less power to stay hot.
:::

::: answer exr:cur-drude-aluminium
(a) $\qty{7.4e-15}{s}$. (b) $\qty{15}{nm}$, about 60 times the distance between the atoms.
:::

::: solution exr:cur-drude-aluminium
(a) By @eq:cur-drude-sigma, $\tau = m/(ne^2\rho) = \const[4]{m_e}/(\qty{1.81e29}{m^-3} \times (\const[4]{e})^2 \times \qty{2.65e-8}{Ω m}) = \qty{7.4e-15}{s}$.

(b) $\ell = v\tau = \qty{2.0e6}{m/s} \times \qty{7.4e-15}{s} = \qty{1.5e-8}{m}$. The atoms have $n_\mathrm{a} = 6.03 \times 10^{28}$ in each cubic metre, so $n_\mathrm{a}^{-1/3} = \qty{2.6e-10}{m}$. The electron passes about 60 atoms between collisions. As for copper, the electrons do not hit every ion: the quantum theory shows that a perfect grid of ions does not scatter them at all.
:::

::: answer exr:cur-tapered
(a) $R = \rho L/(\pi ab)$. (c) $\qty{1.1e-3}{Ω}$.
:::

::: hint exr:cur-tapered
The radius at $x$ is $a + (b - a)x/L$, and the slice has the resistance $\rho\,\mathrm{d}x/(\pi(a + (b - a)x/L)^2)$. Integrate from $0$ to $L$ with the new variable $u = a + (b - a)x/L$. For (d), think about the direction of the current near the slanted wall.
:::

## Emf and power

::: answer exr:cur-extension-cord
(a) $\qty{0.45}{Ω}$. (b) $\qty{4.5}{V}$. (c) $\qty{45}{W}$.
:::

::: solution exr:cur-extension-cord
(a) The current goes through $\qty{40}{m}$ of copper, so $R = \rho L/A = \qty{1.68e-8}{Ω m} \times \qty{40}{m}/\qty{1.5e-6}{m^2} = \qty{0.45}{Ω}$.

(b) $V = IR = \qty{10}{A} \times \qty{0.45}{Ω} = \qty{4.5}{V}$, about 2 percent of $\qty{230}{V}$.

(c) $P = I^2R = (\qty{10}{A})^2 \times \qty{0.45}{Ω} = \qty{45}{W}$.

(d) The $\qty{45}{W}$ heats the cord. Unrolled, the cord gives this heat to the air along its $\qty{20}{m}$. On the drum the turns lie on each other, the heat stays in, and the plastic can melt.
:::

::: answer exr:cur-ohm-formula
(a) $a = k\mathcal{E}A/\rho$ and $b = rA/\rho$. (b) The emf depends on the temperatures; the resistances do not.
:::

::: solution exr:cur-ohm-formula
(a) The test wire has the resistance $\rho x/A$. By @eq:cur-loop-current, $I = \mathcal{E}/(r + \rho x/A)$. Multiply the top and the bottom by $A/\rho$:
$$ X = kI = \frac{k\mathcal{E}A/\rho}{rA/\rho + x} . $$
This is Ohm's formula with $a = k\mathcal{E}A/\rho$ and $b = rA/\rho$. So $b$ is the length of test wire that has the same resistance as the thermocouple and the rest of the circuit.

(b) The emf of a thermocouple depends on the difference of the temperatures of its joints, so $a$ changed with them. The resistances $r$ and $\rho x/A$ hardly depend on the temperatures of the joints, so $b$ stayed the same.
:::

::: answer exr:cur-cell-record
(a) $\qty{9.8}{A}$ and $\qty{3.9}{W}$. (b) $\qty{0.50}{A}$, $\qty{0.75}{W}$ and 95 %. (c) $\qty{0.43}{W}$.
:::

::: solution exr:cur-cell-record
(a) $I = \mathcal{E}/r = \qty{1.582}{V}/\qty{0.161}{Ω} = \qty{9.8}{A}$. By @eq:cur-max-power, $P_\mathrm{max} = \mathcal{E}^2/4r = (\qty{1.582}{V})^2/(4 \times \qty{0.161}{Ω}) = \qty{3.9}{W}$, with a load of $\qty{0.161}{Ω}$.

(b) $I = \qty{1.582}{V}/(\qty{3.0}{Ω} + \qty{0.161}{Ω}) = \qty{0.50}{A}$, $P = I^2R = \qty{0.75}{W}$, and $\eta = R/(R + r) = 3.0/3.161 = 0.95$.

(c) $I = \qty{1.48}{V}/\qty{3.9}{Ω} = \qty{0.38}{A}$ and $P = I^2R = \qty{0.43}{W}$, a little more than half. The lamp is much dimmer, though the open voltages differ by only 7 %.
:::

::: answer exr:cur-two-loads
(b) $\qty{4.0}{Ω}$. (c) $\mathcal{E} = \qty{8.5}{V}$; the efficiency is 33 % with $\qty{1.0}{Ω}$ and 67 % with $\qty{4.0}{Ω}$.
:::

::: hint exr:cur-two-loads
Set $R_1/(R_1 + r)^2 = R_2/(R_2 + r)^2$, multiply out, and take all terms to one side. The factor $R_2 - R_1$ comes out. For (c), first find the current in the load of $\qty{1.0}{Ω}$ from $P = I^2R$.
:::
