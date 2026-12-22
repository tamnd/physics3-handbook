---
title: The first law of thermodynamics
---

A gas takes in some heat, and at the same time a piston does some work on it. How much does its internal energy grow? The answer seems plain: add the two. But that answer is a law of nature, and it needed evidence. This section states the law, fixes its signs and follows the energy of a ball that bounces until it stops.

## Work with no heat

The evidence came from experiments that kept heat out. Wrap a system in an adiabatic wall, so that no heat crosses its boundary. Then do work on it in any way you like, and watch how its state changes.

::: experiment xp:hwk-joule-materials (Joule's work on water, mercury and iron)
Joule put water in a closed can that let little heat through, and turned a paddle in it with falling weights. He measured the work of the weights and the rise of the temperature, with a small correction for the heat lost. He then did the same with mercury in place of water. In a third set he rubbed two rings of cast iron against each other under mercury. For each method he found the work needed to give one unit of warming. The values from the paddle in water, the paddle in mercury and the iron rings agreed to better than \qty{1}{\%} [@joule1850].
:::

Joule and others also used electric currents and the squeezing of gases, with the same result. The method of the work does not matter. Only the start and the end count. Take a system from one state to another inside an adiabatic wall, and every path needs the same work.

That fact lets us measure the internal energy of @sec:hwk-internal-energy. With no heat, the change of the internal energy is the work done on the system, $\Delta U = W$. Since this work does not depend on the path, $U$ depends only on the state.

## The law

Now let heat cross the boundary too. The internal energy changes by the work, and also by the heat. We have met this kind of account before. In M1 the energy of a system changes by the work that outside forces do on it. Thermodynamics adds one more way in.

::: law law:hwk-first (The first law of thermodynamics) {evidence=xp:hwk-joule-materials}
The **first law of thermodynamics**: the internal energy of a system changes by the heat given to it plus the work done on it,
$$ \Delta U = Q + W . $$ {#eq:hwk-first-law}
:::

Here $Q$ is the heat that goes into the system and $W$ is the work that the surroundings do on it, as in @sec:hwk-heat-and-work. Either one can be negative. Heat that leaves the system makes $Q$ negative. Work that the system does on its surroundings, such as a gas that pushes a piston out, makes $W$ negative. With these signs, every way in counts as plus. This is the choice of Schroeder [@schroeder2000, Section 1.4], and the whole of T1 keeps it.

Many books on engines make the other choice. They count the work $W_{\text{by}}$ that the system does on its surroundings, since an engine exists to do work. Then $W_{\text{by}} = -W$, and the law reads $\Delta U = Q - W_{\text{by}}$. The physics is the same, so before you use a formula from another book, check which work it means.

::: example ex:hwk-gas-accounts (The accounts of a gas)
(a) A gas takes in \qty{500}{J} of heat while a piston does \qty{200}{J} of work on it. Find the change of its internal energy. (b) The same gas takes in \qty{500}{J} of heat and pushes the piston out, doing \qty{200}{J} of work on it. Find the change again. (c) The gas in (b) is \qty{1.0}{mol} of a monatomic ideal gas. Find the change of its temperature.

*Solve.* (a) Both ways bring energy in, so $Q = \qty{500}{J}$, $W = \qty{200}{J}$, and
$$ \Delta U = \qty{500}{J} + \qty{200}{J} = \qty{700}{J} . $$
(b) Now the gas does the work, so $W = \qty{-200}{J}$ and $\Delta U = \qty{500}{J} - \qty{200}{J} = \qty{300}{J}$. (c) For a monatomic ideal gas $U = \tfrac{3}{2} nRT$, so
$$ \Delta T = \frac{2\,\Delta U}{3nR} = \frac{2 \times \qty{300}{J}}{3 \times \qty{1.0}{mol} \times \qty{8.314}{J/(mol.K)}} = \qty{24}{K} . $$

*Check.* In (b) part of the heat leaves again as work, so the gas warms less than in (a). The units in (c) reduce to kelvins.
:::

## No engine for nothing

For centuries inventors tried to build a machine that would run for ever and give out work, with no fuel. Such a device is a *perpetual motion machine of the first kind*. The first law shows why every one of them failed.

A machine that runs for ever must work in a cycle. At the end of each turn it is back in the state where it began, so its internal energy is the same, and $\Delta U = 0$. The first law then gives $Q + W = 0$. The work that the machine gives out in one turn is $-W$, and it equals $Q$, the heat that it takes in. With no heat, and no fuel to burn, it can give out no work at all. Each joule that an engine delivers must come in from somewhere.

Claims of such machines still arrive, and every one that has been tested has failed.

## The bouncing ball

The first law also says where energy goes when motion seems to vanish. Drop a tennis ball of \qty{57}{g} from \qty{1.00}{m} onto a hard floor. It rises to about \qty{0.55}{m}, then to \qty{0.30}{m}, and after a few more bounces it lies still.

Take as the system the ball, the floor, the air and the Earth. No heat crosses its boundary in the short time of the fall, and nothing outside does work on it. So the first law says that the total energy of the system stays the same. The gravitational potential energy at the start is $mgh = \qty{0.559}{J}$. At each moment it is shared between three accounts (@fig:hwk-ball). They are the kinetic energy of the ball, its potential energy and the internal energy of the ball, the floor and the air.

::: figure fig:hwk-ball {fig=t1-03-ball width=1}
The energy accounts of a tennis ball of \qty{57}{g} dropped from \qty{1.00}{m}, which keeps \qty{55}{\%} of its height at each bounce. Each bar shows the kinetic energy, the potential energy and the internal energy gained by the ball, the floor and the air. The total stays at \qty{0.559}{J}.
:::

At each bounce the ball squashes, and it does not spring back as hard as it was pushed in. The rubber and the floor warm a little, and some energy leaves as sound. The sound fades in the air and ends as internal energy there too. At the end the ball is at rest on the floor, and the whole \qty{0.559}{J} is internal energy. It warms the ball by a tiny amount. Why that energy never gathers itself up and throws the ball back up is a question for Chapter 7.

## Who found the law

The first law came from several people within a few years. In 1842 Julius Robert Mayer, a German doctor, argued that heat and motion turn into each other in a fixed ratio [@mayer1842]. From data on the heating of air, he found that a weight falling about \qty{365}{m} could warm an equal weight of water by \qty{1}{K}. That is \qty{3.6}{kJ} for each kilogram and kelvin, about \qty{14}{\%} below the modern value, because the data on air were poor.

From 1843 James Prescott Joule measured the same ratio in the laboratory. He used electric currents, the squeezing of air and, from 1845, the paddle wheel [@joule1845]. His full account of 1850 gave a value within \qty{0.7}{\%} of the modern one [@joule1850].

In 1847 Hermann Helmholtz, then a young army surgeon, read a paper to the Physical Society of Berlin [@helmholtz1847]. He showed that one quantity is kept through mechanics, heat, electricity and magnetism. He called it Kraft, the German word for force, but it is what we now call energy.

::: check chk:hwk-first-law
1. A gas takes in \qty{800}{J} of heat and does \qty{300}{J} of work on a piston. What is the change of its internal energy?
2. A piston does \qty{150}{J} of work on an ideal gas while the gas gives \qty{150}{J} of heat to its surroundings. What happens to its internal energy, and to its temperature?
3. An inventor shows a sealed machine that runs in a cycle, takes in no heat and gives out \qty{50}{J} of work at each turn. Which law does it break, and how?
4. A book on engines writes $\Delta U = Q - W$. What does its $W$ mean? What value would it give to the work in item 1?
5. In @fig:hwk-ball the ball falls from \qty{1.00}{m} and rises to \qty{0.55}{m}. How much internal energy does the first bounce make?
:::
