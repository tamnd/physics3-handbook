---
title: The Helmholtz energy
---

Take a syringe with no needle, close its end with a finger, and push. The plunger gives way, and when you let go it jumps back. It feels like a steel spring. The spring stores your work as energy, so you would say the same of the air. But wait half a minute until the squeezed air has the temperature of your room again. It now has no more energy than before you pushed, and it still pushes back. The syringe is a spring that holds no extra energy. Something about it has grown all the same, and this section gives it a name.

## A spring made of air

The room has a fixed temperature, and the air in the syringe has the same one before and after. Call it $T$. Then the $T_0$ of @eq:fre-max-work is $T$, and it can go inside the change:
$$ W_\mathrm{max} = T\,\Delta S - \Delta U = -\Delta\left(U - TS\right) . $$
The bracket holds only quantities of state. So it is a quantity of state itself. It does for a gas at a fixed temperature what the stored energy does for a spring.

::: definition def:fre-helmholtz (Helmholtz energy)
The **Helmholtz energy** $F$ of a system is its internal energy less its temperature times its entropy,
$$ F = U - TS . $$ {#eq:fre-helmholtz}
It is a function of state, measured in joules. It is also called the Helmholtz free energy.
:::

Take a system that trades heat only with surroundings at the temperature $T$, and that has this temperature at the start and at the end. The work that it gives out is at most the fall of its Helmholtz energy:
$$ W_\mathrm{out} \le -\Delta F . $$ {#eq:fre-work-f}
The equals sign holds for a reversible change. Turned round, it says that at least $\Delta F$ of work is needed to bring the system back.

::: example ex:fre-syringe (The syringe)
A syringe holds \qty{20}{mL} of air at \qty{100}{kPa} and \qty{293.15}{K}. You push the plunger in slowly to \qty{10}{mL}, and the temperature stays fixed. Find the changes of $U$, $S$ and $F$. You let go, and the plunger returns. How much work can the air give?

*Solve.* The energy of an ideal gas at a fixed temperature does not change, so $\Delta U = 0$. For the entropy we need $nR = pV/T$, which is $2.0/293.15 = \qty{6.82}{mJ/K}$. The volume is halved, so
$$ \Delta S = nR\ln\tfrac12 = -6.82 \times 0.693 = \qty{-4.73}{mJ/K} . $$
Then $\Delta F = -T\,\Delta S = 293.15 \times 0.00473 = \qty{1.39}{J}$. The air can give back at most \qty{1.39}{J}.

*Check.* The product $pV$ is \qty{2.0}{J}, and \qty{1.39}{J} is a little less than that. The pressure of the air doubled over \qty{10}{mL}. A mean of about \qty{140}{kPa} times \qty{10}{mL} gives \qty{1.4}{J}. If you let go suddenly, you get less. The plunger flies out and rubs on the wall, and entropy is made.
:::

Hermann von Helmholtz split the energy into these two parts in 1882 [@helmholtz1882]. He called $F$ the *free* energy, because it is free to become work, and $TS$ the *bound* energy. The word does not mean that it costs nothing. You paid for the free energy of the syringe with the push of your thumb.

## What the slopes of $F$ say

A spring is known completely once we know its energy as a function of its length. The force is the slope. The Helmholtz energy does the same for a gas.

::: derivation der:fre-df (The change of the Helmholtz energy)
Take a small change of $F = U - TS$. Both factors of the product can change, so
$$ \mathrm{d}F = \mathrm{d}U - T\,\mathrm{d}S - S\,\mathrm{d}T . $$
Put in $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ from @eq:ent-fundamental. The two terms with $T\,\mathrm{d}S$ cancel:
$$ \mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V . $$ {#eq:fre-df}
:::

::: lean der:fre-df
Lean checks this derivation along any path on which $T$, $S$ and $V$ have derivatives. It assumes @eq:ent-fundamental on this path. With the product rule of Mathlib it shows that the derivative of $U - TS$ is $-S$ times that of $T$, less $p$ times that of $V$.
:::

The temperature and the volume are the variables that go with $F$. These two are what you can set with a water bath and a piston. Change one and hold the other, and @eq:fre-df gives the slopes:
$$ p = -\frac{\partial F}{\partial V} \ \text{at fixed } T , \qquad S = -\frac{\partial F}{\partial T} \ \text{at fixed } V . $$ {#eq:fre-f-slopes}

For $n$ moles of an ideal gas at a fixed temperature, @eq:ent-ideal-gas gives $F = F_1 - nRT\ln(V/V_1)$, where $F_1$ is the value at the volume $V_1$. The slope is $-nRT/V$, so the pressure is $nRT/V$. The gas law was inside $F$ all the time. @fig:fre-slope shows it as a picture.

::: figure fig:fre-slope {fig=t1-10-slope width=0.85}
The Helmholtz energy of a mole of an ideal gas at \qty{298.15}{K} against its volume, counted from its value at \qty{24.8}{L}. The straight lines touch the curve at \qty{12.4}{L} and at \qty{24.8}{L}. Their slopes are \qty{-200}{J/L} and \qty{-100}{J/L}. A joule per litre is a kilopascal, so the pressures are \qty{200}{kPa} and \qty{100}{kPa}.
:::

One function of $T$ and $V$ thus holds the pressure, the entropy and the energy $U = F + TS$ of a substance. @exr:fre-light uses this for a box that is filled with nothing but light.

## The lowest point

Now leave the system to itself at a fixed temperature. It gives out no work, so @eq:fre-work-f reads $0 \le -\Delta F$. The Helmholtz energy can only fall:
$$ \Delta F \le 0 \quad \text{at fixed } T \text{, with no work out.} $$ {#eq:fre-f-falls}
When it has reached the lowest value that the walls allow, nothing more can happen. That is equilibrium.

For a system with no heat flow the rule was that the entropy grows. The new rule is the same law for a system in a room. If $F$ falls while no work is done, the entropy of the system and the room together grows by $-\Delta F/T$.

A block that rests on a cushion of gas shows how the rule works (@fig:fre-minimum). A cylinder with an area of \qty{10}{cm^2} holds \qty{0.010}{mol} of gas in a room at \qty{298.15}{K}. A piston with a block on it, \qty{2.3}{kg} in all, closes the gas in. Together with the air above, this load presses on the gas with $p_1 = \qty{123.9}{kPa}$. Take the gas, the block and the air above as one system, with the piston at the height $h$.

- The *energy* wants the block at the bottom. The lower the load, the less energy it has: \qty{12.4}{J} less for each \qty{10}{cm}.
- The *entropy* wants the block at the top. The more room the gas has, the larger its entropy.

::: figure fig:fre-minimum {fig=t1-10-minimum width=1 interactive=fre-minimum}
A block that rests on a cushion of gas. (a) The cylinder. (b) The energy $U$ of the load, the term $-TS$ of the gas, counted from its value at \qty{20}{cm}, and their sum $F$, against the height of the piston. The energy pulls to the left and the entropy to the right. The sum has its lowest point at \qty{20}{cm}, and there the block rests.
:::

Neither of the two gets its way. The sum $F$ falls from both sides to a lowest point.

::: example ex:fre-piston (Where the block rests)
Find the height at which the Helmholtz energy of @fig:fre-minimum is lowest. Then find the height when the room is at \qty{373.15}{K}.

*Solve.* The load pushes with the force $p_1A = \qty{123.9}{N}$, so its energy is $p_1Ah$. The energy of the gas does not depend on $h$. The gas has the volume $Ah$, so its entropy is $nR\ln h$ plus a constant. So
$$ F = p_1Ah - nRT\ln h + \text{const} , \qquad \frac{\partial F}{\partial h} = p_1A - \frac{nRT}{h} . $$
The slope is zero at $h = nRT/(p_1A)$. In the cool room this is $0.010 \times 8.314 \times 298.15/123.9 = \qty{0.200}{m}$. At \qty{373.15}{K} it is \qty{0.250}{m}.

*Check.* At the lowest point $nRT/h = p_1A$. Divide both sides by the area $A$. On the left stands $nRT/V$, the pressure of the gas, and on the right the pressure of the load. So the minimum of $F$ is the balance of forces that you would have written down at once.
:::

People often say that things go to the state of least energy. A ball does roll to the bottom of a bowl. But if that were the whole rule, the block would lie on the floor of the cylinder, and so would the air of your room. In a room of fixed temperature the winner is the state of least $F = U - TS$, a compromise between little energy and much entropy. The temperature sets the price. When it is cold the term $TS$ counts for little, and energy wins: vapour turns to water, and water to ice. When it is hot entropy wins, and things melt, boil and spread.

::: check chk:fre-helmholtz
1. A gas at a fixed \qty{300}{K} takes in \qty{600}{J} of heat, slowly, and its energy stays the same. Find $\Delta S$ and $\Delta F$.
2. The Helmholtz energy of a system falls by \qty{40}{J} at a fixed temperature, and \qty{25}{J} of work comes out. Is this possible? Is it reversible?
3. $F$ of a gas is $-C\,T\ln V$ plus a term with only $T$ in it, where $C$ is a constant. Find the pressure.
4. The block of @fig:fre-minimum is held at \qty{30}{cm} and let go. In the end it rests again. Where does the lost $F$ go?
5. You heat the gas of @fig:fre-slope and hold its volume. Does $F$ rise or fall?
:::
