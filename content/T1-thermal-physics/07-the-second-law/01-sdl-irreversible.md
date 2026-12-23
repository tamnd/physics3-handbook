---
title: Processes that go one way
---

The cooling tea is not a rare case, since most of what happens around us would look wrong in a film run backward. Before we state a law, we collect the processes that go only one way and look for what they share.

## Four processes that go one way

Friction is the first: a block slides on a floor, slows down and stops, and the block and the floor grow a little warmer. The bouncing ball of @sec:hwk-first-law does the same: its \qty{0.559}{J} ends as internal energy of the ball, the floor and the air. Nobody has seen a warm block cool down and start to slide.

Heat that flows across a difference of temperature is the second. The tea gives heat to the air because the tea is hotter. Fourier's law, @eq:htr-fourier, says that the flow is in proportion to the difference, and always from hot to cold. Put a hot brick against a cold one and they end at one temperature, never the other way round.

Mixing is the third. Pour \qty{0.20}{kg} of water at \qty{80}{°C} into \qty{0.20}{kg} at \qty{20}{°C}, and you get \qty{0.40}{kg} at \qty{50}{°C}. Stir the mixture as long as you like, and it will not part into a hot half and a cold half. A drop of ink in a glass of water spreads in the same way, and it never gathers itself up again. @fig:sdl-one-way draws the three.

::: figure fig:sdl-one-way {fig=t1-07-one-way width=1}
Three processes that go one way. (a) A block slides and stops, and the block and the floor grow warm. (b) Heat flows from a hot brick to a cold one until both are at the same temperature. (c) Water at \qty{80}{°C} and at \qty{20}{°C} mixes to water at \qty{50}{°C}. In each case the first law allows the reverse.
:::

The fourth is the free expansion of a gas. A box with rigid walls that let no heat through has a wall across its middle. The left half holds a gas, and the right half is empty. Pull out the wall, and the gas rushes into the right half and fills the box (@fig:sdl-free-expansion). It pushes nothing, so it does no work, and no heat flows either. By the first law its internal energy stays the same, and for an ideal gas so does its temperature.

::: figure fig:sdl-free-expansion {fig=t1-07-free-expansion width=0.8 interactive=sdl-free-expansion}
The free expansion of a gas. (a) The gas fills the left half of a box, and the right half is empty. (b) After the wall is pulled out, the gas fills the whole box, at the same temperature. Each molecule spends half its time in each half, so all $N$ of them are in the left half at one moment with the chance $(1/2)^N$.
:::

Why does the gas never go back to the left half by itself? Each molecule moves at random, and at any moment it is in the left half with the chance $1/2$. All $N$ molecules are there at once with the chance $(1/2)^N$. For four molecules that is one look in sixteen. For \qty{0.10}{mol}, with $N = 6.0 \times 10^{22}$, the chance is $10^{-1.8 \times 10^{22}}$, and nobody will ever see it. Chapter 14 follows this argument with care.

::: example ex:sdl-undo (Undoing a free expansion)
\qty{0.10}{mol} of an ideal gas at \qty{300}{K} expands freely from \qty{1.0}{L} to \qty{2.0}{L}. Bring it back to its first state with a piston, at a fixed \qty{300}{K}. Find the work that you do and the heat that goes to the room.

*Solve.* An isothermal squeeze from \qty{2.0}{L} to \qty{1.0}{L} needs the work of @eq:hwk-isothermal-work,
$$ W = nRT\ln\frac{V_2}{V_1} = 0.10 \times 8.314 \times 300 \times \ln 2 = \qty{173}{J} . $$
The internal energy of the gas does not change, so the gas gives the same \qty{173}{J} as heat to the room.

*Check.* The gas is back where it started, but the world is not. Your arm has lost \qty{173}{J} of work, and the room has gained \qty{173}{J} of heat. To undo that too, some machine would have to take the heat from the room and turn it all into work, with nothing else changed. @sec:sdl-statements shows that no machine can.
:::

## Reversible and irreversible

Each of the four processes leaves a mark on the world that cannot be wiped out. We can bring the system back, as in @ex:sdl-undo, but only at the price of a change somewhere else. That is the line between two kinds of process.

::: definition def:sdl-reversible (Reversible and irreversible processes)
A **reversible process** is one that can be run backward so that the system and its surroundings both return to their first states, with no change left anywhere. A process that cannot be undone in this way is an **irreversible process**.
:::

Every real process is irreversible. What makes it so? The first source is friction and its kin, such as a current through a resistor or a plastic bend of a wire. Then heat flows across a finite difference of temperature, different substances mix, and a gas expands freely or leaks through a valve. Chemical reactions, burning above all, run one way too. A process is reversible only if it has none of these.

## The reversible process as a limit

A reversible process is a limit, like a frictionless slope in mechanics. Take a gas in a cylinder with a piston that slides with no friction. Push the piston so slowly that the gas stays uniform, as in the quasi-static processes of Chapter 3. Let heat flow into the gas only from a body whose temperature is a tiny $\delta T$ above that of the gas. Each step can then be run backward by a tiny change, a little less force or a body a tiny $\delta T$ below the gas. In the limit $\delta T \to 0$, the process is reversible.

What does the limit cost? Heat flows at a rate in proportion to $\delta T$, so as $\delta T \to 0$ the flow takes forever. The isotherms of the Carnot cycle of @sec:eng-carnot are reversible for this reason, and so a Carnot engine gives no power.

Slow is needed, but slow is not enough. Heat that leaks from a warm house through a thick wall flows slowly, and it is still irreversible, since the difference across the wall is large. A gas that leaks through a pinhole into an empty box expands slowly, and that too is a free expansion. A process is reversible when it passes through states that are each in equilibrium, with no friction and with no heat across a finite difference.

::: check chk:sdl-irreversible
1. A car brakes to a stop. Name the irreversible process, and say where the kinetic energy goes.
2. \qty{0.30}{kg} of water at \qty{60}{°C} is mixed with \qty{0.10}{kg} at \qty{20}{°C}. Find the final temperature. Could the mixture part again by itself?
3. Find the work needed to undo the free expansion of \qty{0.20}{mol} of an ideal gas at \qty{300}{K} from \qty{1.0}{L} to \qty{3.0}{L}.
4. A gas is squeezed slowly in a cylinder whose piston rubs on the wall. Is the process reversible?
:::
