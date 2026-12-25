---
title: Energy per time
---

Two pupils of the same mass climb the same stairs. One walks up, and the other runs. At the top both have gained the same gravitational potential energy, so their legs did the same work. The runner did it in less time. This section gives that rate of transfer its own name and unit.

## Energy per time

The **power** of a machine or a body is the energy that it transfers, divided by the time that the transfer takes:
$$ P = \frac{\Delta E}{\Delta t} . $$ {#eq:pwr-power}
Here $\Delta E$ is the energy transferred in the time $\Delta t$. When a force does the work, $\Delta E$ is the work $W$ of the force, and $P = W / \Delta t$. @eq:pwr-power gives the mean power over $\Delta t$. When the transfer goes on at a steady rate, the power is the same at every moment.

The unit of power is the joule per second, which has its own name, the **watt** (W), after the engineer James Watt:
$$ \qty{1}{W} = \qty{1}{J/s} . $$ {#eq:pwr-watt}
A kilowatt (kW) is \qty{1000}{W}, a megawatt (MW) is a million watts and a gigawatt (GW) is a thousand million watts. Powers range from a pocket calculator to a rocket, @fig:pwr-ladder. Each tick of its scale is a factor of 1000.

::: figure fig:pwr-ladder {fig=s15-05-ladder width=1}
A ladder of powers. Each tick is a factor of 1000. Filled dots are from a table of powers [@urone2022, Section 7.7], and open dots are cases of this chapter. Find the pupil on the stairs and the kettle.
:::

::: example ex:pwr-stairs (A pupil runs up the stairs)
A pupil of \qty{60}{kg} runs up a flight of stairs \qty{3.0}{m} high in \qty{4.0}{s}, @fig:pwr-stairs. Find the mean power that her legs give to her gravitational potential energy.

Inputs: $m = \qty{60}{kg}$; $\Delta h = \qty{3.0}{m}$; $\Delta t = \qty{4.0}{s}$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, the work is about $60 \times 10 \times 3 = 1800$ joules, and $1800 / 4 = 450$ watts.

*The energy.* The work against gravity is the gain of $U_g$, as for the porter of @ex:wrk-stairs:
$$ \Delta E = m g \Delta h = \qty{60}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{1765.8}{J} . $$

*The power.* By @eq:pwr-power,
$$ P = \frac{\Delta E}{\Delta t} = \frac{\qty{1765.8}{J}}{\qty{4.0}{s}} = \qty{441.45}{W} \approx \qty{441}{W} . $$

Units: $\mathrm{J/s} = \mathrm{W}$.

Check: if she walks up in \qty{10}{s}, the energy is the same and $P = \qty{1765.8}{J} / \qty{10}{s} \approx \qty{177}{W}$. A longer time gives a smaller power, and a time near zero would need a huge power. The result agrees with the estimate.
:::

::: figure fig:pwr-stairs {fig=s15-05-stairs width=0.5}
The pupil of @ex:pwr-stairs runs up the stairs. Only the height counts for the work against gravity, not the length of the flight.
:::

The power of a person on the stairs leaves out the energy that the muscles turn into thermal energy. How large is your own power on the stairs? In the lab of this chapter you measure it in this way.

An older unit, the horsepower (hp), is still used for car engines: $1~\text{hp} \approx \qty{746}{W}$ [@urone2022, Section 7.7]. The engine of the opening gives $\qty{110000}{W} / \qty{746}{W} \approx 147$ horsepower.

## The kilowatt hour

An electricity bill does not count energy in joules, because a joule is a small amount. It counts in the **kilowatt hour** (kW h), the energy that a power of \qty{1}{kW} transfers in one hour [@urone2022, Section 7.7]:
$$ \qty{1}{kW h} = \qty{1000}{W} \times \qty{3600}{s} = \qty{3.6e6}{J} = \qty{3.6}{MJ} . $$ {#eq:pwr-kwh}
Is the kilowatt hour a unit of power, then? No. The kilowatt measures power, a rate. The kilowatt hour measures energy, an amount. The label on a kettle gives its power, and the meter in the house counts the energy, @fig:pwr-kettle.

::: example ex:pwr-kettle (The cost of boiling a kettle)
A kettle of \qty{2.0}{kW} runs for \qty{3.0}{min}. Find the energy that it takes, in kilowatt hours and in joules, and its cost at a price of 20 cents for each kilowatt hour. The price is an example, not a real tariff.

Inputs: $P = \qty{2.0}{kW}$; $\Delta t = \qty{3.0}{min} = \qty{0.050}{h} = \qty{180}{s}$; the price, 20 cents for each kW h.

Estimate: 3 minutes is a twentieth of an hour, so the energy is a twentieth of \qty{2}{kW h}, a tenth of a kilowatt hour.

*The energy.* From @eq:pwr-power, $\Delta E = P \Delta t$:
$$ \Delta E = \qty{2.0}{kW} \times \qty{0.050}{h} = \qty{0.10}{kW h} . $$
In watts and seconds the same energy is
$$ \Delta E = \qty{2000}{W} \times \qty{180}{s} = \qty{360000}{J} = \qty{360}{kJ} . $$

*The cost.* $0.10 \times 20 = 2$ cents.

Units: $\mathrm{kW} \times \mathrm{h} = \mathrm{kW\,h}$, and $\mathrm{W} \times \mathrm{s} = \mathrm{J}$.

Check: the two answers agree, since $0.10 \times \qty{3.6}{MJ} = \qty{0.36}{MJ}$ by @eq:pwr-kwh. Twice the time takes twice the energy and costs twice as much.
:::

::: figure fig:pwr-kettle {fig=s15-05-kettle width=0.75}
The kettle of @ex:pwr-kettle and an electricity meter. The plate on the kettle gives a power, in watts. The meter counts an energy, in kilowatt hours.
:::

## A sprinter's first second

The same idea gives the power of a sprinter. The 10 m split times of the Berlin final of 2009 give the speed of Usain Bolt [@graubner2011], as in @fig:msr-bolt-splits. Each split time has an uncertainty of \qty{0.02}{s}.

::: example ex:pwr-bolt (Bolt's first second)
Bolt reached the mark at 10 m \qty{1.734}{s} after he pushed off the blocks. Take his mass as \qty{94}{kg}, the estimate of @ex:snd-bolt, since the data do not give it. Find his kinetic energy near the end of his first second, and the mean power that gave it, @fig:pwr-bolt.

Inputs: $\Delta x = \qty{10}{m}$; $\Delta t = \qty{1.734}{s}$; $m = \qty{94}{kg}$.

Estimate: his mean speed is about \qty{6}{m/s}, so $K \approx \frac{1}{2} \times 100 \times 36 = 1800$ joules, gained in about a second: near \qty{2}{kW}.

*The speed.* His mean speed over the first 10 m is
$$ v = \frac{\Delta x}{\Delta t} = \frac{\qty{10}{m}}{\qty{1.734}{s}} = \qty{5.767}{m/s} . $$
Take this as his speed at the middle of that time, \qty{0.867}{s} after the push, as @fig:snd-bolt-speed did. For a steady acceleration this is exact.

*The energy.* At that moment
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{94}{kg} \times (\qty{5.767}{m/s})^2 = \qty{1563}{J} . $$

*The power.* He started at rest, so he gained $\Delta K = \qty{1563}{J}$ in $\Delta t = \qty{0.867}{s}$:
$$ P = \frac{\Delta K}{\Delta t} = \frac{\qty{1563}{J}}{\qty{0.867}{s}} = \qty{1803}{W} \approx \qty{1.8}{kW} . $$

Units: $\mathrm{kg\,m^2/s^2} = \mathrm{J}$, and $\mathrm{J/s} = \mathrm{W}$.

Check: the result agrees with the estimate, and it is about four times the power of the pupil on the stairs. It leaves out the work against drag, the rise and fall of his body and the swing of his legs. It also leaves out the thermal energy in his muscles. His acceleration falls during the split, so his speed at \qty{0.867}{s} is a little more than the mean speed. All of these make the true power of his legs larger than \qty{1.8}{kW}.
:::

::: figure fig:pwr-bolt {fig=s15-05-bolt width=0.8}
The kinetic energy of Bolt at the middle of each 10 m of the final, from the split times and a mass of \qty{94}{kg}. The error bars come from the uncertainty of the split times. The slope of the dashed line is the mean power of @ex:pwr-bolt. Find where the energy stops growing.
:::

@fig:pwr-bolt shows $K$ for every 10 m. The kinetic energy grows fastest in the first two seconds. After about \qty{5}{s} it hardly changes, so the power into kinetic energy is near zero. Where does the work of his legs go then? It goes into the work against drag and into the swing of the legs.

::: check chk:pwr-energy-per-time
1. A motor does \qty{6000}{J} of work in \qty{20}{s}. Find its mean power.
2. Two pupils of the same mass climb the same stairs, one in \qty{5}{s} and one in \qty{10}{s}. Compare their work and their power.
3. Change \qty{75}{kW} into horsepower.
4. A heater of \qty{1.5}{kW} runs for \qty{2.0}{h}. Find the energy in kilowatt hours and in megajoules.
5. A bill says 300 kW h. Is that a power or an energy?
:::
