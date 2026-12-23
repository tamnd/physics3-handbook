---
title: Exercises
---

## The work you can get

::: exercise exr:fre-bath {level=1 kind=computation}
A bath holds \qty{150}{kg} of water at \qty{40}{°C}, in a house at \qty{20}{°C}. Use @ex:fre-three-boxes. (a) Find the energy that the water gives up as it cools to \qty{20}{°C}. (b) Find its available work. (c) An electric heater warmed the bath and used the energy of (a) as electrical work. Which share of that work could you get back?
:::

::: exercise exr:fre-which-work {level=1 kind=context}
Each thing stands in a room at \qty{20}{°C} and \qty{1}{bar}. Say whether it has available work, and name a machine or a trick that could get it out. (a) A bag of ice. (b) A brick at \qty{20}{°C}. (c) A thermos flask that has been pumped empty between its walls. (d) A balloon full of air at \qty{20}{°C}. (e) A brick at \qty{20}{°C} on a high shelf.
:::

::: exercise exr:fre-scuba {level=2 kind=estimation}
The bottle of a diver holds \qty{12}{L} of air at \qty{200}{bar} and \qty{20}{°C}. The air outside is at \qty{1.0}{bar} and \qty{20}{°C}. Treat the air as an ideal gas. (a) First guess how high its available work could lift a diver of \qty{80}{kg}. Then compute the height. (b) A flat AA cell has given about \qty{11}{kJ}. How many cells give as much work as the bottle? (c) Half of the air has been breathed. Has the bottle lost half of its available work? Compute it at \qty{100}{bar}.
:::

::: exercise exr:fre-lukewarm {level=3 kind=derivation}
A body of the fixed heat capacity $C$ differs from the room by a small $\Delta T = T - T_0$. (a) Start from $W_\mathrm{av} = C[\Delta T - T_0\ln(1 + \Delta T/T_0)]$ and show that
$$ W_\mathrm{av} \approx \frac{C\,(\Delta T)^2}{2T_0} . $$
(b) Compare this with the exact \qty{2.73}{kJ} for a kilogram of water at \qty{40}{°C}. (c) Why is the available work of a cold body positive too? (d) Find the share of the energy $C\,\Delta T$ that is available, and compare it with the efficiency of a Carnot engine that starts at $T$.
:::

## The Helmholtz energy

::: exercise exr:fre-two-moles {level=1 kind=computation}
Two moles of an ideal gas expand from \qty{10}{L} to \qty{30}{L} at a fixed \qty{300}{K}. (a) Find $\Delta U$, $\Delta S$ and $\Delta F$. (b) Find the most work that the gas can give. (c) The gas gives \qty{4.0}{kJ} on a real, fast stroke. How much entropy is made?
:::

::: exercise exr:fre-wall {level=2 kind=computation}
A wall slides without a leak in a closed cylinder in a room at \qty{298.15}{K} (@fig:fre-exr-wall). To its left is one mole of an ideal gas, to its right are two moles. Let $x$ be the share of the volume on the left. (a) Show that $F = -RT\left[\ln x + 2\ln(1 - x)\right]$ plus a constant. (b) Find the $x$ at which $F$ is lowest, and compare the pressures there. (c) The wall is held in the middle and let go. How much work is lost when it has come to rest?
:::

::: figure fig:fre-exr-wall {fig=t1-10-exr-wall width=1}
The sliding wall of @exr:fre-wall. (a) The cylinder with the wall in the middle. (b) The Helmholtz energy of the two gases against the share $x$ of the volume on the left, counted from its lowest value.
:::

::: exercise exr:fre-light {level=2 kind=derivation}
A box with hot walls and nothing else in it is filled with light. For this light $F = -\tfrac13 aT^4V$, with a constant $a$. (a) Find the entropy and the pressure with @eq:fre-f-slopes. (b) Find the energy from $U = F + TS$. (c) Show that $p = U/(3V)$. (d) The volume doubles at a fixed $T$. What happens to $U$ and to $p$? Compare with an ideal gas.
:::

## The Gibbs energy

::: exercise exr:fre-potential {level=1 kind=context}
Name the potential whose fall gives the answer, and say why. (a) The heat that a gas flame gives to a pot in an open kitchen. (b) The electrical work of a cell in a torch. (c) The work of a gas that expands in a cylinder with insulation all round. (d) The work of all kinds that a reaction can do in a sealed steel pot in a large water bath.
:::

::: exercise exr:fre-diamond {level=2 kind=data}
The table gives the values of carbon at \qty{298.15}{K} and \qty{1}{bar} for one mole [@robie1995]. The enthalpy is counted from graphite.

| | $H$ (kJ) | $S$ (J/K) | $V$ (cm³) |
| --- | --- | --- | --- |
| graphite | 0 | 5.74 | 5.298 |
| diamond | 1.9 | 2.38 | 3.417 |

(a) Find $\Delta G$ for the change of graphite into diamond at \qty{1}{bar}. Which of the two is stable? (b) Why do the diamonds in a shop not turn into graphite? (c) Use @eq:fre-dg at a fixed temperature to find the pressure at which the two have the same $G$ (@fig:fre-exr-diamond). Treat the volumes as fixed. (d) The pressure in the Earth grows by about \qty{0.03}{GPa} for each kilometre. At how many kilometres is that pressure reached? The rock there is hot, so the true depth is larger.
:::

::: figure fig:fre-exr-diamond {fig=t1-10-exr-diamond width=0.8}
The Gibbs energy of a mole of graphite and of a mole of diamond at \qty{298.15}{K} against the pressure, for @exr:fre-diamond. Both are counted from graphite at \qty{1}{bar}. The slope of each line is a volume.
:::

::: exercise exr:fre-vapour {level=3 kind=data}
At \qty{298.15}{K} and \qty{1}{bar}, one mole of liquid water that turns into vapour takes in \qty{44.00}{kJ}, and its entropy grows by \qty{118.9}{J/K} [@cox1989]. (a) Find $\Delta G$. Does water boil away in a room at \qty{1}{bar} of vapour? (b) Show with @eq:fre-dg that the Gibbs energy of a mole of an ideal gas at a fixed temperature changes by $RT\ln(p_2/p_1)$. (c) At which pressure of the vapour do the water and the vapour have the same $G$? Neglect the change of $G$ of the liquid. (d) At which temperature does $\Delta G$ vanish at \qty{1}{bar}, if $\Delta H$ and $\Delta S$ stay fixed? Compare with the kettle.
:::

::: exercise exr:fre-spring-transform {level=2 kind=derivation}
A spring stores the energy $f(x) = \tfrac12 kx^2$ when it is stretched by $x$. (a) What does the slope $m$ mean here? (b) Find the Legendre transform $g(m)$. (c) Check that $\mathrm{d}g/\mathrm{d}m = -x$. (d) A weight hangs on the spring and pulls with the force $m$. Show that $g$ is the energy of the spring and the weight together at rest. (e) Transform $g$ once more, with $x' = \mathrm{d}g/\mathrm{d}m$, and find $f$ again.
:::

## Cells and reactions

::: exercise exr:fre-cup {level=1 kind=estimation}
An AA cell gives about \qty{11}{kJ} before it is flat. (a) Guess how many cells it takes to heat a cup of water, \qty{0.25}{kg}, from \qty{20}{°C} to \qty{100}{°C} with a small wire. Then compute the number. (b) The battery of a phone holds \qty{15}{W.h}. How many AA cells is that? (c) A cell weighs \qty{23}{g}. How many kilojoules does it give for each kilogram? Butter has \qty{30}{MJ/kg}.
:::

::: exercise exr:fre-daniell {level=1 kind=computation}
The cell that ran the first telegraphs has a zinc plate and a copper plate in solutions of their salts. The reaction is $\mathrm{Zn + Cu^{2+} \to Zn^{2+} + Cu}$, with $\Delta H = \qty{-218.3}{kJ/mol}$ and $\Delta S = \qty{-20.3}{J/(mol.K)}$ at \qty{298.15}{K} [@cox1989]. (a) Find $\Delta G$ and the voltage. (b) How much heat does the ideal cell give to the room for each mole of zinc? (c) By how much does the voltage change if the cell stands in a cellar that is \qty{10}{K} colder?
:::

::: exercise exr:fre-recharge {level=1 kind=context}
A cell that can be charged takes in \qty{2.2}{A.h} at \qty{1.42}{V}. Later it gives \qty{1.9}{A.h} at \qty{1.22}{V}. (a) How much work goes in, and how much comes out? (b) Where is the rest? (c) Why must the voltage of the charger be higher than that of the cell at rest? (d) Your friend says that charging puts electrons into the cell. What do you answer?
:::

::: exercise exr:fre-button {level=2 kind=data}
A hearing aid runs on a button cell that breathes (@fig:fre-exr-button). Its zinc takes the oxygen from the air: $\mathrm{Zn + \tfrac12\,O_2 \to ZnO}$, with $z = 2$. The entropy of a mole of oxygen is \qty{205.15}{J/K} [@cox1989], and the other numbers stand in @ex:fre-cell-voltage. (a) Find $\Delta G$ and the voltage of the ideal cell. (b) A real one gives \qty{650}{mA.h} at \qty{1.25}{V}. How much zinc does it use up? (c) How much oxygen does it breathe in, and does the cell get lighter or heavier? (d) Which share of $-\Delta G$ reaches the hearing aid? (e) For its size it lasts far longer than an alkaline cell. Why?
:::

::: figure fig:fre-exr-button {fig=t1-10-exr-button width=0.75}
The zinc-air cell of @exr:fre-button, cut through and drawn much larger than it is. A sticker closes the holes until the cell is used.
:::

::: exercise exr:fre-weston {level=2 kind=data}
For most of the last century the volt was kept in glass cells with cadmium and mercury, in a bath of fixed temperature (@fig:fre-exr-weston). Their reaction sends round $z = 2$ electrons. Between \qty{0}{°C} and \qty{40}{°C} the voltage of such a cell at rest is
$$ \mathcal{E} = \qty{1.01830}{V} - (\qty{40.6}{\micro V/K})(\theta - \qty{20}{°C}) - (\qty{0.95}{\micro V/K^2})(\theta - \qty{20}{°C})^2 , $$
where $\theta$ is the temperature in degrees Celsius [@hamer1965]. (a) Find $\mathcal{E}$ and its slope at \qty{25}{°C}. (b) Find $\Delta G$, $\Delta S$ and $\Delta H$ of the reaction at \qty{25}{°C}. (c) A bath drifts by \qty{0.01}{K} near \qty{25}{°C}. By which fraction does the volt change? (d) No heat was measured here. How could you find $\Delta H$ all the same?
:::

::: figure fig:fre-exr-weston {fig=t1-10-exr-weston width=0.8}
The voltage of a cadmium cell at rest against its temperature, less its value at \qty{20}{°C}, for @exr:fre-weston. The straight line touches the curve at \qty{25}{°C}.
:::

::: exercise exr:fre-inner {level=2 kind=computation}
A cell shows \qty{1.50}{V} at rest and has the inner resistance $r = \qty{0.30}{Ω}$. (a) Show that the share $R/(R + r)$ of $-\Delta G$ reaches a load with the resistance $R$. (b) Find the share and the power in the load for $R = \qty{10}{Ω}$, \qty{1.0}{Ω} and \qty{0.30}{Ω}. (c) The load of \qty{0.30}{Ω} gets the most power. Why does nobody build a torch like that? (d) What happens to the share when the ends are joined with a thick wire?
:::

::: exercise exr:fre-engine-limit {level=3 kind=derivation}
A reaction gives out heat, $\Delta H < 0$, and its entropy falls, $\Delta S < 0$. An engine and a fuel cell use it in a room at $T_0$. (a) Show that the limit of the cell is $\Delta G/\Delta H = 1 - T_0\,\Delta S/\Delta H$. (b) From which temperature $T_\mathrm{h}$ of its hot body on would the engine have a higher limit? Compute it for hydrogen with the numbers of @ex:fre-fuel-cell. (c) Take $\Delta H$ and $\Delta S$ as fixed. What is $\Delta G$ of the reaction at this temperature, and what does that mean for the flame? (d) A hydrogen flame in air reaches about \qty{2400}{K}. Why does an engine on this flame not beat the fuel cell after all?
:::

::: exercise exr:fre-pressure {level=3 kind=derivation}
A bus carries its hydrogen in bottles under high pressure. (a) First guess: the pressure goes up from \qty{1}{bar} to \qty{100}{bar}. Does the voltage of the fuel cell grow a hundredfold, or double, or hardly change? (b) Use $\Delta G = RT\ln(p_2/p_1)$ from @exr:fre-vapour to show that hydrogen at the pressure $p$ raises the voltage by $\dfrac{RT}{2F_\mathrm{c}}\ln\dfrac{p}{\qty{1}{bar}}$. (c) Compute this at \qty{298.15}{K} for \qty{100}{bar}. (d) The oxygen comes from the air, where its own pressure is \qty{0.21}{bar}. By how much does this lower the voltage? (e) Now leave out the oxygen. Put hydrogen at \qty{100}{bar} on one side of the film and hydrogen at \qty{1}{bar} on the other. Is there a voltage? If so, where does the work come from?
:::
