---
title: Two heat capacities of a gas
---

Warm a gas in a closed steel can, and then warm the same gas under a free piston. Which needs more heat for each kelvin? For a solid the two ways hardly differ. A gas expands a great deal when it warms, so the answer matters. It gives a gas two heat capacities, and their ratio is the $\gamma$ of Chapter 3.

## Heating at a fixed volume

Lock the piston with pins, so that the volume cannot change (@fig:cal-two-heatings a). The gas does no work, and none is done on it, so $W = 0$. The first law then gives $Q = \Delta U$: all the heat goes into the internal energy. The heat capacity measured in this way is the *heat capacity at constant volume*, $C_V$. For a small heating,
$$ \delta Q = \mathrm{d}U = C_V \,\mathrm{d}T . $$

For an ideal gas this fixes $C_V$. Chapter 3 found $U = \tfrac32 nRT$ for a monatomic gas, so $C_V = \tfrac32 nR$. A diatomic gas such as nitrogen or the air near room temperature has $U = \tfrac52 nRT$, so $C_V = \tfrac52 nR$. The internal energy of an ideal gas depends on its temperature and on nothing else. So $\mathrm{d}U = C_V\,\mathrm{d}T$ holds in any process, even one in which the volume changes.

::: figure fig:cal-two-heatings {fig=t1-04-two-heatings width=0.9}
One gas heated in two ways. (a) Pins lock the piston, so the volume stays fixed and no work is done. The heat $Q = C_V\,\Delta T$ all goes into the internal energy. (b) The piston is free under a weight, so the pressure stays fixed. The gas lifts the piston and does the work $W' = p\,\Delta V$, so it needs the larger heat $Q = C_p\,\Delta T$.
:::

## Heating at a fixed pressure

Now take out the pins and put a weight on the piston (@fig:cal-two-heatings b). The pressure of the gas stays at the value $p$ that holds up the weight. As the gas warms, it expands by $\Delta V$ and lifts the piston. The work done on the gas is $W = -p\,\Delta V$, and the gas does the work $W' = p\,\Delta V$ on the piston. The first law gives $\Delta U = Q - p\,\Delta V$, so
$$ Q = \Delta U + p\,\Delta V . $$
The heat must pay for the rise of the internal energy and also for the work on the piston. The heat capacity measured in this way is the *heat capacity at constant pressure*, $C_p$. It is larger than $C_V$.

::: derivation der:cal-cp-cv (The difference of the two heat capacities)
Take $n$ moles of an ideal gas at the fixed pressure $p$, and warm it by $\Delta T$. Its internal energy depends only on $T$, so $\Delta U = C_V\,\Delta T$, as at a fixed volume. The ideal-gas law $pV = nRT$ at a fixed $p$ gives $p\,\Delta V = nR\,\Delta T$. So
$$ Q = C_V\,\Delta T + nR\,\Delta T = C_p\,\Delta T , $$
and
$$ C_p - C_V = nR . $$ {#eq:cal-cp-cv}
:::

For one mole the two molar heat capacities differ by $R = \qty{8.314}{J/(mol.K)}$. The difference is the work that one mole does on the piston for each kelvin. Warm \qty{1}{mol} of nitrogen by \qty{10}{K}. At a fixed volume it takes \qty{208}{J}. At a fixed pressure it takes \qty{292}{J}, and the extra \qty{84}{J} lifts the piston.

## Enthalpy

At a fixed pressure, the heat $Q = \Delta U + p\,\Delta V$ is the change of a single quantity. Since $p$ does not change, $p\,\Delta V = \Delta(pV)$, and $Q = \Delta(U + pV)$.

::: definition def:cal-enthalpy (Enthalpy)
The **enthalpy** $H$ of a system is its internal energy plus the product of its pressure and its volume,
$$ H = U + pV . $$ {#eq:cal-enthalpy}
It is a function of state, measured in joules. In a process at a fixed pressure, with no work other than $p\,\mathrm{d}V$, the heat equals the change of the enthalpy, $Q = \Delta H$.
:::

So $C_p$ is the rise of the enthalpy for each kelvin at a fixed pressure. In the same way, $C_V$ is the rise of the internal energy for each kelvin at a fixed volume. Most processes in a kitchen or a laboratory happen open to the air, at a fixed pressure. That is why chemists tabulate the enthalpy and not the internal energy. The heat of melting and of boiling in @sec:cal-latent-heat is also a change of enthalpy.

## The ratio of the heat capacities

The **ratio of the heat capacities** gets a symbol of its own, since it sets how steep an adiabat is.

$$ \gamma = \frac{C_p}{C_V} . $$ {#eq:cal-gamma}

For a monatomic ideal gas, $C_V = \tfrac32 nR$ and $C_p = \tfrac52 nR$, so $\gamma = 5/3$. For a diatomic gas, $C_V = \tfrac52 nR$ and $C_p = \tfrac72 nR$, so $\gamma = 7/5 = 1.40$. These are the values that Chapter 3 used in @eq:hwk-adiabat. Air is mostly nitrogen and oxygen, so it has $\gamma = 1.40$ near room temperature.

@fig:cal-gas-heat-capacities tests these values on the tables of NIST [@lemmon2026]. Per mole, helium has $C_V = \qty{12.473}{J/(mol.K)}$ and $C_p = \qty{20.786}{J/(mol.K)}$, which are $1.500R$ and $2.500R$, at every temperature shown. Nitrogen at \qty{300}{K} has \qty{20.819}{J/(mol.K)} and \qty{29.172}{J/(mol.K)}, so $\gamma = 1.401$. Carbon dioxide at \qty{300}{K} has \qty{29.018}{J/(mol.K)} and \qty{37.524}{J/(mol.K)}, and $\gamma = 1.293$. For every gas the difference $C_p - C_V$ stays close to $R$, within \qty{4}{\%} even for carbon dioxide at \qty{250}{K}.

::: figure fig:cal-gas-heat-capacities {fig=t1-04-gas-heat-capacities width=1}
Helium, nitrogen and carbon dioxide at \qty{1}{atm}, from \qty{250}{K} to \qty{1000}{K} [@lemmon2026]. (a) The molar heat capacities in units of $R$: $C_p$ solid and $C_V$ dashed. The two lines of each gas stay about $R$ apart. (b) Their ratio $\gamma$.
:::

The heat capacities of nitrogen and carbon dioxide rise with the temperature. At \qty{1000}{K} one mole of nitrogen has $C_V = \qty{24.386}{J/(mol.K)}$, or $2.93R$, and carbon dioxide has \qty{46.000}{J/(mol.K)}. The atoms in these molecules can vibrate against each other. At room temperature most molecules have too little energy to start the vibration, and at higher temperatures more of them do. Classical physics cannot explain this waking up. Q1 shows that it comes from the quantum rules for the energy of a vibration. As $C_V$ grows, $\gamma$ falls, to 1.34 for nitrogen and 1.18 for carbon dioxide at \qty{1000}{K}.

## The adiabat

Chapter 3 stated without proof that an ideal gas in a quasi-static adiabatic process keeps $pV^\gamma$ fixed. With $C_V$ and $\gamma$ in hand, we can now derive this law.

::: derivation der:cal-adiabat (The adiabat of an ideal gas)
Take $n$ moles of an ideal gas with a fixed $C_V$. In a small quasi-static step with no heat, the first law gives $\mathrm{d}U = -p\,\mathrm{d}V$. For an ideal gas $\mathrm{d}U = C_V\,\mathrm{d}T$ and $p = nRT/V$, so
$$ C_V\,\mathrm{d}T = -\frac{nRT}{V}\,\mathrm{d}V . $$
Divide by $C_V T$. By @eq:cal-cp-cv and @eq:cal-gamma, $nR/C_V = (C_p - C_V)/C_V = \gamma - 1$, so
$$ \frac{\mathrm{d}T}{T} = -(\gamma - 1)\,\frac{\mathrm{d}V}{V} . $$
This is a separable differential equation (math3:N1). Integrate each side from state 1 to state 2. Each gives a logarithm, $\ln(T_2/T_1) = -(\gamma - 1)\ln(V_2/V_1)$. So for any two states on an adiabat
$$ T_1 V_1^{\gamma - 1} = T_2 V_2^{\gamma - 1} . $$ {#eq:cal-adiabat-temp}
Put $T = pV/(nR)$ into each side, and multiply by $nR$. Then $p_1 V_1^\gamma = p_2 V_2^\gamma$, which is @eq:hwk-adiabat.
:::

::: lean der:cal-adiabat
Lean checks this derivation for an ideal gas with a fixed $C_V \ne 0$. From the first law with no heat, at each volume $V > 0$, it shows that $TV^{\gamma-1}$ and $pV^\gamma$ have the same values at any two volumes. The gas law, $U = C_V T$ and @eq:cal-cp-cv are assumptions here. Lean also checks @der:cal-cp-cv from the same laws.
:::

The derivation needs $\gamma$ to stay fixed over the process. That holds well for helium at any temperature, and for air between about \qty{250}{K} and \qty{500}{K}, by @fig:cal-gas-heat-capacities.

@fig:cal-adiabat draws an adiabat and an isotherm of air through the same state. The adiabat is the steeper. When we squeeze the gas with no heat out, the work done on it warms it, and the warmer gas pushes back harder. At half the volume the isotherm reaches \qty{200}{kPa}, while the adiabat reaches \qty{264}{kPa}.

::: figure fig:cal-adiabat {fig=t1-04-adiabat width=0.8 interactive=cal-adiabat}
An isotherm (grey) and an adiabat (coloured) of air, with $\gamma = 1.40$, through the state \qty{100}{kPa} and \qty{1.0}{L}. At \qty{0.5}{L} the isotherm gives \qty{200}{kPa} and the adiabat \qty{264}{kPa}.
:::

::: example ex:cal-pump (The bicycle pump once more)
Take the pump of @ex:hwk-pump. It holds air at \qty{20}{°C}, and you push its handle fast, to half the volume, with the outlet closed. Find the final temperature from @eq:cal-adiabat-temp.

*Solve.* In @eq:cal-adiabat-temp, $\gamma - 1 = 0.4$ for air. So
$$ T_2 = T_1 \left(\frac{V_1}{V_2}\right)^{0.4} = \qty{293.15}{K} \times 2^{0.4} = \qty{386.8}{K} , $$
which is \qty{113.7}{°C}.

*Check.* @ex:hwk-pump found about \qty{114}{°C} from the pressure and the ideal-gas law, the same answer by another road. A fast push of a real pump stops short of this. Heat leaks into the barrel during the stroke, and the air in the hose adds to the volume.
:::

::: check chk:cal-cp-cv
1. Find $C_V$ and $C_p$ of \qty{2.0}{mol} of argon, a monatomic gas.
2. You warm \qty{1.0}{mol} of air by \qty{20}{K}, once at a fixed volume and once at a fixed pressure. Find the heat in each case, with $C_V = \tfrac52 nR$.
3. Use the NIST values for carbon dioxide at \qty{300}{K} to find $C_p - C_V$. Compare it with $R$.
4. Helium is squeezed fast from \qty{300}{K} to a third of its volume. Find its final temperature.
:::
