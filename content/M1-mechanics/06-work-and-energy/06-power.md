---
title: Power
---

Two people of the same mass climb the same stairs, one in \qty{4}{s} and one in \qty{12}{s}. Gravity does the same work on each of them, so the same energy goes into their height. Yet the fast climber is out of breath and the slow one is not. What differs is the rate at which the energy changes form. A motor, a cyclist and a lift are judged by that rate too.

## Work per unit time

::: definition def:power (Power)
The **power** of a force is the rate at which it does work:
$$ P = \frac{\mathrm{d}W}{\mathrm{d}t} . $$ {#eq:power}
The [average power]{.idx} over a time $\Delta t$ is $W/\Delta t$. The SI unit of power is the [watt]{.idx}: $\qty{1}{W} = \qty{1}{J/s}$.
:::

A [kilowatt-hour]{.idx}, the unit on an electricity bill, is the energy of \qty{1000}{W} for one hour: $1\,\mathrm{kWh} = \qty{3.6e6}{J}$. It is a unit of energy, not of power.

::: derivation der:power-force-velocity (Power from force and velocity)
In a short time $\mathrm{d}t$ a body moves by $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$, and a force $\mathbf{F}$ on it does the work $\mathrm{d}W = \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ (@eq:work-line-integral). Divide by $\mathrm{d}t$:
$$ P = \mathbf{F}\cdot\mathbf{v} . $$ {#eq:power-force-velocity}
:::

A force along the motion has the power $Fv$. A force against the motion, such as friction or drag, has a negative power: it takes energy away at the rate $Fv$. A force at a right angle to the motion has zero power. For the net force, the work-energy theorem gives $P_\text{net} = \mathrm{d}K/\mathrm{d}t$.

## Climbing stairs

@fig:stairs-power shows a person who runs up a flight of stairs. At each step the stair under the foot pushes up on the person, and the weight pulls down. Over the whole climb the speed hardly changes, so the kinetic energy at the top is the same as at the bottom. The energy goes into the potential energy $mgh$. The muscles supply it, and @sec:energy-of-systems shows why the force of the steps supplies none of it.

::: figure fig:stairs-power {fig=m1-06-stairs-power width=1}
(a) A person runs up 15 steps of \qty{0.17}{m}, a height $h = \qty{2.55}{m}$. (b) The free-body diagram of the person, as a point at the centre of mass: the weight $\mathbf{F}_g$ and the force $\mathbf{F}_N$ of the step on the foot. Over a whole step the average of $F_N$ equals $mg$.
:::

::: example ex:stairs-power (The power of a stair climb)
A person of \qty{70}{kg} runs up the stairs of @fig:stairs-power, \qty{2.55}{m} high, in \qty{3.5}{s}. What average power do the muscles put into the height?

*Estimate.* The weight is about \qty{700}{N}, the height about \qty{2.5}{m}, so the work is about \qty{1800}{J}. In \qty{3.5}{s} that is about \qty{500}{W}.

*Solution.* The potential energy grows by $mgh = \qty{70}{kg} \times \const{g} \times \qty{2.55}{m} = \qty{1.75}{kJ}$. The average power is
$$ P = \frac{mgh}{\Delta t} = \frac{\qty{1751}{J}}{\qty{3.5}{s}} = \qty{500}{W} . $$

*Check.* This is the power that goes into the height only. The legs also move up and down, and the muscles warm up. The power of the food that the body burns is several times larger.
:::

## The power of a cyclist

Ride a bicycle on a level road at constant speed, and you gain neither kinetic energy nor potential energy. Yet the legs of a [cyclist]{.idx sub="power of a"} must work, because two forces take energy away all the time. The air drag of Chapter 4 is $F_D = \tfrac12 C_\mathrm{D}\rho A v^2$. The [rolling resistance]{.idx} of the tyres is $F_r = C_\text{rr}\,mg$, where the coefficient $C_\text{rr}$ depends on the tyre and the road, about 0.005 for a racing tyre on smooth asphalt [@wilson2020]. @fig:cyclist-power-vs-v shows the forces. Each takes energy at the rate force times speed, so at constant speed the legs must supply
$$ P = \left(\tfrac12 C_\mathrm{D}\rho A v^2 + C_\text{rr}\,mg\right) v . $$ {#eq:cyclist-power}
The drag term grows as $v^3$. Twice the speed needs eight times the power against the air. Measurements with power meters on the road agree with @eq:cyclist-power to a few percent, once a term for the kinetic energy and one for the slope are added [@martin1998].

::: figure fig:cyclist-power-vs-v {fig=m1-06-cyclist-power-vs-v width=1}
(a) The free-body diagram of a cyclist at constant velocity on a level road. The forces are the weight $\mathbf{F}_g$, the normal forces of the road $\mathbf{F}_N$, the forward force $\mathbf{F}_f$ of the road on the rear tyre, the drag $\mathbf{F}_D$ and the rolling resistance $\mathbf{F}_r$. (b) The power of @eq:cyclist-power against the speed, for $m = \qty{80}{kg}$, $C_\mathrm{D}A = \qty{0.40}{m^2}$, $\rho = \qty{1.2}{kg/m^3}$ and $C_\text{rr} = 0.005$. The drag part (dashed) grows as $v^3$ and soon dominates the rolling part (dotted).
:::

::: example ex:cyclist-power (The power of a cyclist at 10 m/s)
<!-- phb:allow N001 C_D A is one input, the product of the drag coefficient and the area -->
A rider and bicycle of \qty{80}{kg} ride on a level road at \qty{10}{m/s}, \qty{36}{km/h}, with no wind. The rider sits up, so $C_\mathrm{D}A = \qty{0.40}{m^2}$. The air has $\rho = \qty{1.2}{kg/m^3}$, and $C_\text{rr} = 0.005$. What power must the rider give?

*Solution.* The drag is $F_D = \tfrac12 \times 0.40 \times \qty{1.2e2}{N} = \qty{24}{N}$. The rolling resistance is $F_r = 0.005 \times \qty{80}{kg} \times \const{g} = \qty{3.9}{N}$. @eq:cyclist-power gives
$$ P = (24 + 3.9)\,\mathrm{N} \times \qty{10}{m/s} = \qty{2.8e2}{W} . $$
The air takes 86 percent of it.

*Check.* A fit amateur keeps up about \qty{200}{W} for an hour [@wilson2020]. At \qty{200}{W} @eq:cyclist-power gives \qty{8.8}{m/s}, a little more than \qty{30}{km/h}, which is what such riders do on a flat road. A rider who bends low cuts $C_\mathrm{D}A$ and goes faster with the same power.
:::

## Efficiency

Touch the case of an electric drill after a long job, and it is warm. A machine takes power in one form and gives it out in another. An electric motor takes electric power and gives mechanical power. The muscles take chemical power from food and give mechanical power. The machine never gives out more than it takes in. The rest becomes internal energy, and the machine warms up. The [efficiency]{.idx} of the machine is the ratio of the power it gives to the power it takes, $P_\text{out}/P_\text{in}$. A large electric motor reaches more than 90 percent. The muscles reach about 25 percent [@wilson2020]. So the rider of @ex:cyclist-power burns food at about $\qty{280}{W}/0.25 = \qty{1.1}{kW}$. One hour of that ride uses about \qty{4.0}{MJ}, nearly 1000 food calories.

::: check chk:power
1. A crane lifts a load of \qty{500}{kg} at a constant \qty{0.40}{m/s}. What power does the cable give the load?
2. A cyclist doubles her speed on a flat road with no wind. By what factor does the power against the air grow? The power against the rolling resistance?
3. The normal force on a car on a level road does no work. What is its power?
4. A motor with an efficiency of 80 percent gives \qty{400}{W}. What power does it take, and what happens to the difference?
:::
