---
title: Entropy as a function of state
---

Two friends climb to the same pagoda on a hill. One takes the steep steps, and the other walks up the winding road. At the top their legs tell different stories, but both have risen by the same height. The distance depends on the path, and the height does not. Heat behaves like the distance: a gas can go from one state to another with much heat or with little. This section finds what plays the part of the height.

## Two paths for one gas

Take \qty{0.10}{mol} of air at \qty{300}{K} in \qty{2.5}{L}, state A. We want it at \qty{450}{K} in \qty{5.0}{L}, state B, and we go there slowly and with no friction. @fig:ent-two-paths shows two of the ways.

- *Path 1* expands the gas at \qty{300}{K} first, and then warms it at a fixed volume.
- *Path 2* warms the gas at a fixed volume first, and then expands it at \qty{450}{K}.

On either path the warming takes $C_V\,\Delta T = 2.0785 \times 150 = \qty{311.8}{J}$. The expansion costs more on path 2, since the hotter gas pushes harder. By @eq:hwk-isothermal-work it takes $nRT\ln 2$, which is \qty{172.9}{J} at \qty{300}{K} and \qty{259.3}{J} at \qty{450}{K}. So the gas takes in \qty{484.7}{J} on path 1 and \qty{571.1}{J} on path 2. As expected, the heat depends on the path.

Now divide each small heat by the temperature at which it goes in, and add. In the expansion the temperature is fixed, so the quotient is $nR\ln 2$ on both paths, with no $T$ left in it. In the warming, $\delta Q = C_V\,\mathrm{d}T$, and
$$ \int_{\qty{300}{K}}^{\qty{450}{K}} \frac{C_V\,\mathrm{d}T}{T} = C_V \ln\frac{450}{300} = \qty{0.843}{J/K} , $$
again the same on both. With $nR\ln 2 = \qty{0.576}{J/K}$ the sum is \qty{1.419}{J/K} for path 1 and for path 2. The heats differ by \qty{86}{J}, and the sums do not differ at all.

::: figure fig:ent-two-paths {fig=t1-08-two-paths width=1}
Two reversible paths from A to B for \qty{0.10}{mol} of air. (a) Path 1 (solid) expands at \qty{300}{K} and then warms. Path 2 (dashed) warms and then expands at \qty{450}{K}. (b) The heat that the gas takes in on each path. (c) The sum of $\delta Q/T$ on each path. The dark part of each bar belongs to the warming, and the light part to the expansion.
:::

## Why the sum forgets the path

This was one gas and two paths. Clausius's inequality shows that it holds for every system and for every pair of reversible paths.

::: derivation der:ent-state-function (The sum does not depend on the path)
Let a system go from A to B on a reversible path 1, and back from B to A along a reversible path 2, run backward. The two together are a reversible cycle, so @eq:ent-clausius holds with the equals sign:
$$ \int_{\mathrm{A},\,1}^{\mathrm{B}} \frac{\delta Q}{T} + \int_{\mathrm{B},\,2}^{\mathrm{A}} \frac{\delta Q}{T} = 0 . $$
On a reversible path each small heat changes its sign when the path runs backward. So the second integral is minus the integral from A to B along path 2, and
$$ \int_{\mathrm{A},\,1}^{\mathrm{B}} \frac{\delta Q}{T} = \int_{\mathrm{A},\,2}^{\mathrm{B}} \frac{\delta Q}{T} . $$
Paths 1 and 2 were any two reversible paths. So the integral has one value for all of them, set only by A and B.
:::

::: lean der:ent-state-function
Lean checks the logic of this derivation for any set of states and reversible paths. It assumes that a path run backward changes the sign of the sum, and that the sum round a reversible cycle is zero. Then the sum of $\delta Q/T$ is the same on any two reversible paths between two states.
:::

A quantity whose change depends only on the two end states is a function of state. The internal energy was the first that we met, in @sec:hwk-first-law. Here is a second one.

::: definition def:ent-entropy (Entropy)
The **entropy** $S$ of a system is the function of state whose small change is
$$ \mathrm{d}S = \frac{\delta Q_\mathrm{rev}}{T} , $$ {#eq:ent-definition}
where $\delta Q_\mathrm{rev}$ is the heat that the system takes in on a reversible path at the temperature $T$. Between two states of equilibrium A and B,
$$ S_\mathrm{B} - S_\mathrm{A} = \int_\mathrm{A}^\mathrm{B} \frac{\delta Q_\mathrm{rev}}{T} . $$ {#eq:ent-change}
It is measured in \unit{J/K}. The entropy of a body made of parts is the sum of the entropies of its parts.
:::

Clausius gave it this name in 1865. He took it from the Greek word for a transformation, and he made it sound like *energy* on purpose, since he held the two to be close relatives [@clausius1865]. The definition fixes only changes of entropy, as @eq:ent-change shows. That is enough for this whole chapter.

The word *reversible* in the definition needs care. A real process from A to B may be as violent as you like, and still the entropy changes by $S_\mathrm{B} - S_\mathrm{A}$. But you cannot find that change from the heat of the real process. You must think of some reversible path between the same two states and integrate along that one. Any will do, so choose the easiest.

## How much is a joule per kelvin?

A person who sits still gives about \qty{100}{W} of heat to the room. With the room at \qty{293}{K}, its entropy grows by $100/293 = \qty{0.34}{J/K}$ each second. The ice cube of @fig:ent-opening gains \qty{33.9}{J/K} as it melts and warms, which the person takes about 100 seconds to give to the room.

The division by $T$ says that the same joule counts for more in a cold body than in a hot one. One joule adds \qty{3.4}{mJ/K} to a room at \qty{293}{K}. It adds only \qty{1.2}{mJ/K} to steam at \qty{820}{K}. This is all that drives an ice cube to melt in a glass of water.

## The first law with entropy in it

The first law in small steps is $\mathrm{d}U = \delta Q + \delta W$. On a reversible path of a gas both terms on the right have a simple form. The heat is $\delta Q = T\,\mathrm{d}S$, by @eq:ent-definition. The work done on the gas is $\delta W = -p\,\mathrm{d}V$, by @eq:hwk-work. So
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V . $$ {#eq:ent-fundamental}

Look at what stands in this equation. Every letter in it is a property of the state: $U$, $T$, $S$, $p$ and $V$. The heat and the work, which depend on the path, are gone. So @eq:ent-fundamental holds for any small step from one state of equilibrium to another, reversible or not. It holds for a system of one substance with a fixed amount, on which the only work is that of pressure. Later chapters build on it, and it is often called the *fundamental relation* of thermodynamics.

It also gives temperature a new meaning. At a fixed volume $\mathrm{d}U = T\,\mathrm{d}S$, so $T$ is the energy that a body needs for each unit of entropy that it gains. A hot body asks a high price in joules for one joule per kelvin, and a cold body sells it cheaply. When the two touch, the hot one gives up energy, loses little entropy, and the cold one gains more with the same energy.

::: example ex:ent-stir (Entropy without heat)
A paddle wheel like Joule's does \qty{500}{J} of work on \qty{1.0}{kg} of water at \qty{20}{°C}, in a can that lets no heat through. How much does the entropy of the water change?

*Solve.* No heat goes into the water, so it is tempting to answer zero. But the stirring is not reversible: no one has seen warm water turn a wheel and cool down. Find a reversible path between the same two states. The water could also gain its \qty{500}{J} as heat, little by little, from a body hardly warmer than itself. It warms by only $500/4186 = \qty{0.12}{K}$, so the temperature is \qty{293}{K} all through, and
$$ \Delta S = \frac{\qty{500}{J}}{\qty{293}{K}} = \qty{1.71}{J/K} . $$

*Check.* @eq:ent-fundamental gives the same at once. The volume is fixed, so $\mathrm{d}S = \mathrm{d}U/T$, and the energy of the water rose by \qty{500}{J} by whatever road it came in. The heat was zero and the entropy still grew, so $\delta Q/T$ of a real process is not the change of entropy.
:::

::: check chk:ent-state-function
1. A gas goes from A to B on a reversible path and takes in \qty{600}{J}, all at \qty{300}{K}. It could also go from A to B on a reversible path at which it takes in heat only at \qty{400}{K}. How much heat would it take in then?
2. A gas goes round a cycle that is not reversible and comes back to its first state. What is the change of its entropy?
3. Which has a definite value for a cup of tea on the table: its heat, its entropy, or its work?
4. A litre of water at \qty{20}{°C} has the entropy $S$ above some fixed state. What is the entropy of three litres of the same water?
5. A gas expands reversibly with no heat. What happens to its entropy, and what does @eq:ent-fundamental say of its energy?
:::
