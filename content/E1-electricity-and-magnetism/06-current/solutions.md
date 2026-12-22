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

::: answer chk:cur-circuits
1. The pair in parallel has $(\qty{3.0}{Ω} \times \qty{6.0}{Ω})/\qty{9.0}{Ω} = \qty{2.0}{Ω}$, and in series with $\qty{4.0}{Ω}$ this gives $\qty{6.0}{Ω}$.
2. By @eq:cur-divider, $V_\text{out} = \qty{12}{V} \times 2.2/6.9 = \qty{3.8}{V}$.
3. The ammeter is a short circuit across the battery: $I = \qty{12}{V}/(\qty{0.05}{Ω} + \qty{0.02}{Ω}) \approx \qty{170}{A}$. The meter takes $I^2R \approx \qty{1.5}{kW}$. Its fuse blows at once, or, with no fuse, the meter burns. An ammeter goes in series, never across a source.
:::

::: answer chk:cur-rc
1. $RC = \qty{47e-6}{F} \times \qty{22e3}{Ω} = \qty{1.03}{s}$, and 90 % takes $2.30\,RC = \qty{2.4}{s}$.
2. All the energy of the capacitor, $\frac12 CV^2 = \frac12 \times \qty{10e-6}{F} \times (\qty{100}{V})^2 = \qty{0.050}{J}$, becomes heat. It does not depend on $R$: a small $R$ takes it fast and a large $R$ slowly.
3. The capacitor is fully charged, so $I = 0$. The voltage across $R$ is $IR = 0$, and the capacitor has the full emf $\mathcal{E}$.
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

(b) $v_\mathrm{d} = J/(ne)$. For the thick wire, $\qty{1.59e6}{A/m^2}/(\qty{8.47e28}{m^-3} \times \const[4]{e}) = \qty{1.17e-4}{m/s}$, and four times this, $\qty{4.7e-4}{m/s}$, for the thin wire.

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
(a) $I = \sigma Q/\epsilon_0$. (b) The current out is the rate at which the charge falls, $I = -\mathrm{d}Q/\mathrm{d}t$, so $\mathrm{d}Q/\mathrm{d}t = -\sigma Q/\epsilon_0 = -Q/\tau$. (c) $Q = Q_0\,\mathrm{e}^{-t/\tau}$, with $\tau = \epsilon_0/\sigma \approx \qty{900}{s}$, or 15 minutes. (d) On a damp day a thin film of water covers the surfaces of the insulators that hold the rod and the leaves. The film conducts much better than the air, so the charge leaks away along the surfaces.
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
(a) $R = \rho L/(\pi ab)$. (b) For $b = a$ it gives $\rho L/(\pi a^2)$, the wire of @eq:cur-wire-resistance. (c) $\qty{1.1e-3}{Ω}$. (d) No. Near the slanted wall the current flows along the wall, so it has a part along the radius, and the current density is not uniform over a slice. The result is a good approximation when the radius changes slowly, $|b - a| \ll L$.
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
(a) A load $R$ takes $P = \mathcal{E}^2R/(R + r)^2$. Equal powers give $R_1(R_2 + r)^2 = R_2(R_1 + r)^2$, which becomes $(R_2 - R_1)(R_1R_2 - r^2) = 0$. So for $R_1 \neq R_2$ the powers are equal if and only if $R_1R_2 = r^2$. (b) $\qty{4.0}{Ω}$. (c) $\mathcal{E} = \qty{8.5}{V}$; the efficiency is 33 % with $\qty{1.0}{Ω}$ and 67 % with $\qty{4.0}{Ω}$.
:::

::: hint exr:cur-two-loads
Set $R_1/(R_1 + r)^2 = R_2/(R_2 + r)^2$, multiply out, and take all terms to one side. The factor $R_2 - R_1$ comes out. For (c), first find the current in the load of $\qty{1.0}{Ω}$ from $P = I^2R$.
:::

## Circuits

::: answer exr:cur-network
(a) $\qty{9.0}{Ω}$. (b) $\qty{1.33}{A}$. (c) $R_1$: $\qty{1.33}{A}$ and $\qty{10.7}{W}$; $R_2$: $\qty{0.33}{A}$ and $\qty{1.3}{W}$; $R_3$: $\qty{1.0}{A}$ and $\qty{4.0}{W}$.
:::

::: solution exr:cur-network
(a) By @eq:cur-parallel the pair has $(\qty{12}{Ω} \times \qty{4.0}{Ω})/\qty{16}{Ω} = \qty{3.0}{Ω}$. In series with $R_1$, @eq:cur-series gives $R_\text{eq} = \qty{9.0}{Ω}$.

(b) $I = \qty{12}{V}/\qty{9.0}{Ω} = \qty{1.33}{A}$.

(c) All of this current goes through $R_1$, which takes $\qty{1.33}{A} \times \qty{6.0}{Ω} = \qty{8.0}{V}$ and the power $I^2R_1 = \qty{10.7}{W}$. The pair has the other $\qty{4.0}{V}$. So $R_2$ carries $\qty{4.0}{V}/\qty{12}{Ω} = \qty{0.33}{A}$ with $\qty{1.3}{W}$, and $R_3$ carries $\qty{4.0}{V}/\qty{4.0}{Ω} = \qty{1.0}{A}$ with $\qty{4.0}{W}$. The currents of the pair add to $\qty{1.33}{A}$, as the junction rule needs, and the powers add to $\qty{16}{W} = \qty{12}{V} \times \qty{1.33}{A}$.
:::

::: answer exr:cur-meter-design
(a) $\qty{0.050}{Ω}$. (b) $\qty{9.95}{kΩ}$. (c) The ammeter has $\qty{0.050}{Ω}$ and the voltmeter $\qty{10.0}{kΩ}$.
:::

::: solution exr:cur-meter-design
(a) At full scale the coil takes $\qty{1.0}{mA}$ and has the voltage $\qty{1.0e-3}{A} \times \qty{50}{Ω} = \qty{0.050}{V}$. The parallel resistor has the same voltage and must take the rest of the current, $\qty{0.999}{A}$. So it is $\qty{0.050}{V}/\qty{0.999}{A} = \qty{0.050}{Ω}$.

(b) At full scale the current is $\qty{1.0}{mA}$ for $\qty{10}{V}$, so the total resistance is $\qty{10}{V}/\qty{1.0e-3}{A} = \qty{10.0}{kΩ}$, and the series resistor is $\qty{10.0}{kΩ} - \qty{50}{Ω} = \qty{9.95}{kΩ}$.

(c) The ammeter is $\qty{50}{Ω}$ and $\qty{0.050}{Ω}$ in parallel, which is $\qty{0.050}{Ω}$. It is small, so the meter changes the current of a branch little. The voltmeter has $\qty{10.0}{kΩ}$. It is large compared with most resistors of a circuit, so it takes little current. A digital meter of $\qty{10}{MΩ}$ is better by a factor of a thousand.
:::

::: answer exr:cur-bridge
(b) $\qty{330}{Ω}$.
:::

::: solution exr:cur-bridge
(a) With no current in the meter, each pair is a divider with no load. By @eq:cur-divider the two points have the voltages $\mathcal{E}R_2/(R_1 + R_2)$ and $\mathcal{E}R_4/(R_3 + R_4)$ above the negative terminal. No current flows if and only if these are equal, so $R_2/(R_1 + R_2) = R_4/(R_3 + R_4)$. Take the reciprocals and subtract 1 from each side: $R_1/R_2 = R_3/R_4$.

(b) $R_4 = R_2R_3/R_1 = \qty{150}{Ω} \times \qty{220}{Ω}/\qty{100}{Ω} = \qty{330}{Ω}$.

(c) The condition contains only the four resistances. The emf multiplies both voltages by the same factor, and when no current flows the meter is not part of the circuit. So a cheap source and a sensitive meter of any resistance compare an unknown resistor with known ones to a high precision.
:::

::: answer exr:cur-mixed-cells
(a) The new cell gives $\qty{0.731}{A}$, the old cell takes $\qty{4.6}{mA}$ in the wrong direction, and the lamp has $\qty{0.727}{A}$. (b) $\qty{0.15}{A}$; the internal resistances waste $\qty{0.023}{W}$, and the new cell loses $\qty{0.24}{W}$.
:::

::: hint exr:cur-mixed-cells
Call $V$ the voltage across the lamp. Write the current of each cell in terms of $V$, and use the junction rule at the top of the lamp.
:::

::: solution exr:cur-mixed-cells
(a) Let $V$ be the voltage across the lamp. The currents out of the positive terminals are $I_1 = (\mathcal{E}_1 - V)/r_1$ and $I_2 = (\mathcal{E}_2 - V)/r_2$, and the junction rule gives $I_1 + I_2 = V/R$, as in @ex:cur-two-loop. So
$$ V = \frac{\mathcal{E}_1/r_1 + \mathcal{E}_2/r_2}{1/r_1 + 1/r_2 + 1/R} . $$
With the emfs in volts and the resistances in ohms, this is $(8.000 + 1.8125)/(5.00 + 1.25 + 0.50) = 1.4537$, so $V = \qty{1.4537}{V}$. Then $I_1 = (\qty{1.60}{V} - \qty{1.4537}{V})/\qty{0.20}{Ω} = \qty{0.731}{A}$, $I_2 = (\qty{1.45}{V} - \qty{1.4537}{V})/\qty{0.80}{Ω} = \qty{-4.6}{mA}$, and the lamp has $\qty{1.4537}{V}/\qty{2.0}{Ω} = \qty{0.727}{A}$. The old cell gives nothing: a small current goes into its positive terminal.

(b) With no lamp, one loop is left, with the emfs opposed: $I = (\qty{1.60}{V} - \qty{1.45}{V})/(\qty{0.20}{Ω} + \qty{0.80}{Ω}) = \qty{0.15}{A}$. The internal resistances take $I^2(r_1 + r_2) = \qty{0.023}{W}$. The new cell gives $\mathcal{E}_1I = \qty{0.24}{W}$, and the old cell takes $\mathcal{E}_2I = \qty{0.22}{W}$, which only heats it, because a dry cell cannot be charged.

(c) The old cell adds nothing to the lamp and drains the new cell even when the torch is off. At $\qty{0.15}{A}$, a new AA cell of about $\qty{2.5}{A h}$ would be flat in less than a day, and a dry cell that is forced to take a current can leak.
:::

## The RC circuit

::: answer exr:cur-wiper
(a) $\qty{4.7}{s}$. (b) $\qty{3.3}{s}$. (c) $\qty{310}{kΩ}$.
:::

::: solution exr:cur-wiper
(a) $RC = \qty{100e3}{Ω} \times \qty{47e-6}{F} = \qty{4.7}{s}$.

(b) By @eq:cur-rc-charge, $1 - e^{-t/RC} = 1/2$ gives $t = RC\ln 2 = \qty{3.3}{s}$.

(c) $R = t/(C\ln 2) = \qty{10}{s}/(\qty{47e-6}{F} \times 0.693) = \qty{310}{kΩ}$. The knob of the delay is a variable resistor.
:::

::: answer exr:cur-rc-record
(a) $\qty{1.07}{s}$. (b) $\qty{0.74}{s}$. (c) $\qty{1.34}{mJ}$ and $\qty{0.21}{mJ}$; the difference became heat in the resistor.
:::

::: solution exr:cur-rc-record
(a) By @eq:cur-rc-discharge, $N_0/N = e^{t/RC}$, so $RC = t/\ln(N_0/N) = \qty{2.0}{s}/\ln(1023/157) = \qty{1.07}{s}$. Two readings give a value that depends on the random errors of those two readings. The fit uses 66 readings, so their errors partly cancel, and the plot shows whether the points lie on a straight line, which tests the model.

(b) $V$ halves in $RC\ln 2 = \qty{1.071}{s} \times 0.693 = \qty{0.74}{s}$. In two such times, $\qty{1.48}{s}$, the reading should fall to $1023/4 = 256$; the table gives 251 at $\qty{1.5}{s}$.

(c) By @eq:cap-energy, $\frac12 CV^2 = \frac12 \times \qty{107e-6}{F} \times (\qty{5.00}{V})^2 = \qty{1.34}{mJ}$ at the start, and $\frac12 \times \qty{107e-6}{F} \times (\qty{1.965}{V})^2 = \qty{0.21}{mJ}$ at $\qty{1.0}{s}$. The difference, $\qty{1.13}{mJ}$, became heat in the resistor, and a small part in the output pin of the board.
:::

::: answer exr:cur-rc-steps
(b) $\frac14 C\mathcal{E}^2$, half the heat of one step. (c) Charge slowly, with a source whose voltage rises a little above the voltage of the capacitor.
:::

::: hint exr:cur-rc-steps
In (a) the voltage across the resistor starts at $V_b - V_a$ and falls as $e^{-t/RC}$. Integrate $I^2R$ over the time, as in @der:cur-rc-energy.
:::

::: solution exr:cur-rc-steps
(a) The voltage across the resistor starts at $V_b - V_a$ and falls as $e^{-t/RC}$, by the same steps as in @der:cur-rc-charge. So $I = [(V_b - V_a)/R]\,e^{-t/RC}$, and the heat is $\int_0^\infty I^2R\,\mathrm{d}t = [(V_b - V_a)^2/R] \times RC/2 = \frac12 C(V_b - V_a)^2$. For $V_a = 0$ and $V_b = \mathcal{E}$ this is @eq:cur-rc-heat.

(b) Each step has $V_b - V_a = \mathcal{E}/2$, so each gives $\frac12 C\mathcal{E}^2/4$, and the two give $\frac14 C\mathcal{E}^2$. This is half the heat of a single step, while the capacitor ends with the same energy $\frac12 C\mathcal{E}^2$.

(c) Each of the $N$ steps has $V_b - V_a = \mathcal{E}/N$, so the heat is $N \times \frac12 C(\mathcal{E}/N)^2 = \frac12 C\mathcal{E}^2/N$. It goes to zero as $N$ grows. A source that stays a little above the voltage of the capacitor all the time, and rises slowly with it, loses almost nothing. Some circuits that must use little energy charge their capacitors in this way.
:::

::: answer exr:cur-pwm
(a) $\qty{0.10}{s}$ and $\qty{2.04}{ms}$. (b) $\qty{2.513}{V}$ and $\qty{2.487}{V}$. (c) $\qty{25.5}{mV}$ by both.
:::

::: solution exr:cur-pwm
(a) $RC = \qty{10e3}{Ω} \times \qty{10e-6}{F} = \qty{0.10}{s}$, and $T_\mathrm{p} = 1/\qty{490}{Hz} = \qty{2.04e-3}{s}$.

(b) $\beta = e^{-T_\mathrm{p}/(2RC)} = e^{-0.0102} = 0.98985$. By @eq:cur-rc-square, $V_\text{max} = \qty{5.0}{V}/1.98985 = \qty{2.513}{V}$ and $V_\text{min} = \qty{2.513}{V} \times 0.98985 = \qty{2.487}{V}$.

(c) The change is $V_\text{max} - V_\text{min} = \qty{25.5}{mV}$, and $V_0T_\mathrm{p}/(4RC) = \qty{5.0}{V} \times \qty{2.04e-3}{s}/\qty{0.40}{s} = \qty{25.5}{mV}$. The two agree to better than 0.1 %, because $T_\mathrm{p}$ is much less than $RC$. The output is a steady $\qty{2.5}{V}$ with a small ripple, the mean of the square wave. With a longer time on than off, the mean is higher: this is how a microcontroller makes a steady voltage from a pin that is only on or off.
:::
