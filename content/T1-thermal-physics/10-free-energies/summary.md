---
title: Summary
---

- In a room of fixed temperature $T_0$, the most work that a system can give is $T_0\,\Delta S - \Delta U$. The second term is the energy that the system gives up. The first is heat, which the room adds if the entropy of the system grows, or takes if it falls. A mole of gas that expands from \qty{10}{bar} to \qty{1}{bar} gives up to \qty{5.71}{kJ}, and the room pays all of it.
- A system that grows by $\Delta V$ must push away the air, which takes $p_0\,\Delta V$. What is left is the useful work. For the same mole of gas it is \qty{3.48}{kJ}.
- The available work is the most useful work that a system can give on its way to the temperature and the pressure of its surroundings. It is not the energy. A kilogram of water at \qty{40}{°C} has \qty{84}{kJ} more energy than at \qty{20}{°C}, but only \qty{2.73}{kJ} of available work. An empty bottle of \qty{10}{L} has no energy, and \qty{1.0}{kJ} of available work.
- The Helmholtz energy is $F = U - TS$. At a fixed temperature the work that a system gives is at most $-\Delta F$. Its change is $\mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V$, so its slopes are $-S$ and $-p$.
- At a fixed temperature, with no work out, $F$ can only fall. The lowest $F$ is the state of equilibrium. It is a compromise between little energy and much entropy, and the temperature sets the price. A block on a cushion of gas rests where $F$ is lowest, and that is where the forces balance.
- The Gibbs energy is $G = H - TS = U + pV - TS$. At a fixed temperature and pressure the useful work is at most $-\Delta G$. Its change is $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$.
- A process at a fixed temperature and pressure runs by itself only if $\Delta G = \Delta H - T\,\Delta S \le 0$. Ice takes in energy as it melts, and above \qty{0}{°C} its $G$ still falls. At the melting point ice and water have the same Gibbs energy.
- $U$, $H$, $F$ and $G$ are the four thermodynamic potentials. Each holds all that can be known of a gas, if it is written in its own two variables: $S$ and $V$, $S$ and $p$, $T$ and $V$, or $T$ and $p$.
- The Legendre transform swaps a variable for the slope that belongs to it. $F$ at the temperature $T$ is the height at which the tangent of slope $T$ to the curve $U(S)$ meets the axis. No information is lost, and a second transform brings $U$ back.
- A cell keeps the two halves of a reaction apart, so its electrons must go through the wire. At rest its voltage is the electromotive force $\mathcal{E}$, and $\Delta G = -zF_\mathrm{c}\mathcal{E}$. The substances set the voltage, and the size sets how long it lasts. For zinc and manganese dioxide the tables give \qty{1.41}{V}.
- A cell that works slowly gives the work $-\Delta G$ and takes in the heat $T\,\Delta S$ from the room. If the entropy of the reaction falls, this heat goes out. The slope of the voltage against the temperature is $\Delta S/(zF_\mathrm{c})$.
- A hydrogen fuel cell can turn 0.83 of the heat of its reaction into work in a room at \qty{25}{°C}. An engine would need a hot body at \qty{1750}{K} for that. Each has its own limit, and both limits come from the second law.
- In the simulated lab an AA cell gave \qty{11.2}{kJ} to a resistor of \qty{10}{Ω}, \qty{85}{\%} of the $-\Delta G$ in the tables. A part of the rest is lost to the current inside the cell. A slower run loses less.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_0$, $p_0$ | the temperature and the pressure of the surroundings | @sec:fre-available-work |
| $W_\mathrm{max}$ | the most work that a system can give in a room at $T_0$ | @sec:fre-available-work |
| $W_\mathrm{use}$ | the useful work, without the work that pushes the air away | @sec:fre-available-work |
| $W_\mathrm{av}$ | the available work | @sec:fre-available-work |
| $F$ | the Helmholtz energy, $U - TS$ | @sec:fre-helmholtz |
| $G$ | the Gibbs energy, $H - TS$ | @sec:fre-gibbs |
| $g(m)$ | the Legendre transform of a function $f(x)$, with the slope $m$ | @sec:fre-gibbs |
| $F_\mathrm{c}$ | Faraday constant, the charge of one mole of electrons | @sec:fre-cells |
| $z$ | moles of electrons that go round for one mole of the reaction | @sec:fre-cells |
| $\mathcal{E}$ | electromotive force, the voltage of a cell at rest | @sec:fre-cells |
| $T_\mathrm{h}$ | temperature of the hot body of an engine | @sec:fre-cells |
| $R$, $r$ | resistance of the load, and inner resistance of the cell | @sec:fre-cell-lab |
