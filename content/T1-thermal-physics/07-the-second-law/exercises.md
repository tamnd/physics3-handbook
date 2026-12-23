---
title: Exercises
---

## Processes that go one way

::: exercise exr:sdl-sort {level=1 kind=context}
Say whether each process is reversible or irreversible, and name the source of each irreversibility. (a) A book slides across a table and stops. (b) An ideal gas in a cylinder with a piston that does not rub is squeezed slowly, in contact with a bath at its own temperature. (c) A spoon of sugar dissolves in tea. (d) A pendulum swings in a vacuum, on a pivot with no friction.
:::

::: exercise exr:sdl-tea-work {level=1 kind=estimation}
A mug holds \qty{0.30}{kg} of tea at \qty{80}{°C} in a room at \qty{20}{°C}. Take the tea as water. (a) Use @eq:sdl-max-work to find the most work that any engine could get from the tea as it cools. (b) The mug and the tea have a mass of \qty{0.60}{kg}. How high could that work lift them? (c) Why does a cooling mug of tea never jump off the table?
:::

::: exercise exr:sdl-undo-more {level=1 kind=computation}
\qty{0.50}{mol} of an ideal gas at \qty{290}{K} expands freely into a vacuum, from \qty{4.0}{L} to \qty{12.0}{L}. (a) Find the change of its internal energy and its temperature. (b) Find the least work that a piston must do to bring it back to \qty{4.0}{L} at \qty{290}{K}. (c) Where does that work end up?
:::

## Kelvin and Clausius

::: exercise exr:sdl-lamp {level=1 kind=context}
A gadget claims to light a lamp of \qty{5}{W} from the warmth of the air in a room, with no battery and no other source. (a) Does it break the first law? (b) Which statement of the second law does it break, and why? (c) The gadget could run if it had one more thing. What is it?
:::

::: exercise exr:sdl-kelvin-to-clausius {level=2 kind=derivation}
A machine K breaks the Kelvin statement. In each cycle it takes \qty{40}{J} from a hot reservoir and gives out \qty{40}{J} of work. That work drives a fridge F, which takes \qty{60}{J} from a cold reservoir and gives \qty{100}{J} to the hot one. (a) Check the first law for F. (b) Find the net heat that each reservoir gains or loses in a cycle of the pair, and the net work. (c) Which statement does the pair break? Compare with @der:sdl-equivalence.
:::

::: exercise exr:sdl-claims {level=1 kind=context}
@fig:sdl-claims shows three engines that inventors claim to have built. Each works between \qty{500}{K} and \qty{300}{K}. (a) Find the efficiency that each claims. (b) Which engine breaks the first law? (c) Which passes the first law but breaks Carnot's theorem? (d) Which could be built?
:::

::: figure fig:sdl-claims {fig=t1-07-claims width=1}
Three claimed engines between \qty{500}{K} and \qty{300}{K}, with the energies of one cycle. (a) \qty{1000}{J} in, \qty{300}{J} of work and \qty{700}{J} out. (b) \qty{1000}{J} in, \qty{450}{J} of work and \qty{550}{J} out. (c) \qty{1000}{J} in, \qty{400}{J} of work and \qty{700}{J} out.
:::

## Carnot's theorem

::: exercise exr:sdl-theorem-numbers {level=1 kind=computation}
Two reservoirs are at \qty{600}{K} and \qty{300}{K}. An engine X claims $\eta_\mathrm{X} = 0.60$. In each cycle it takes \qty{100}{J}, and its work runs a reversible engine R backward. (a) Find $\eta_\mathrm{R}$. (b) Find the heats that R takes in and gives out. (c) Find the net heat between the reservoirs in a cycle of the pair, and say which statement it breaks.
:::

::: exercise exr:sdl-two-stage {level=2 kind=derivation}
A reversible engine A works between \qty{600}{K} and \qty{400}{K}. All the heat that it gives out at \qty{400}{K} goes into a second reversible engine B, which gives its heat to \qty{300}{K}. (a) Find the efficiency of each. (b) Find the efficiency of the pair. (c) Show that for any three temperatures, two reversible engines in series have the efficiency of one reversible engine between the outer two.
:::

::: exercise exr:sdl-fridge-limits {level=1 kind=computation}
A kitchen is at \qty{295}{K}. (a) Use @eq:sdl-fridge-limit to find the most heat that a fridge can move for each joule of work, from \qty{277}{K} and from a freezer at \qty{255}{K}. (b) A freezer must take \qty{50}{W} of heat from its inside. Find the least electric power that it needs. (c) Why does a freezer cost more to run than a fridge of the same size?
:::

::: exercise exr:sdl-bath-work {level=2 kind=computation}
A kettle holds \qty{1.0}{kg} of water at \qty{100}{°C}. A large bath of ice and water at \qty{0}{°C} stands near it. (a) Find the heat that the water gives out as it cools to \qty{0}{°C}. (b) Find the most work that any engine could get from it. (c) What share of the heat is that? Compare it with the Carnot efficiency at the start.
:::

::: exercise exr:sdl-two-cups {level=3 kind=derivation}
Two cups each hold \qty{0.20}{kg} of water, one at \qty{80}{°C} and one at \qty{20}{°C}. A reversible engine works between them, with nothing else, until they reach one temperature $T_\mathrm{f}$. (a) In each small cycle the engine takes $\delta Q_1$ from the hot cup and gives $\delta Q_2$ to the cold one. Use @eq:sdl-thermodynamic-temperature to show that $T_1 T_2$ stays the same, so that $T_\mathrm{f} = \sqrt{T_1 T_2}$. (b) Find $T_\mathrm{f}$ and the work. (c) Mixed with no engine, the cups reach \qty{50}{°C}. Why is $T_\mathrm{f}$ lower?
:::

::: exercise exr:sdl-chain-program {level=2 kind=computation}
Write a short program, in Go or in another language, that cools the cup of @ex:sdl-max-work through a chain of $n$ reversible engines. Split the fall of \qty{70}{K} into $n$ equal steps. Let each engine take the heat of one step at the bottom temperature of its step, since heat flows into it only from warmer water. (a) Find the total work for $n = 10$, 100 and 1000. (b) Compare it with @eq:sdl-max-work. Why does the chain never beat it? (c) By what factor does the shortfall fall when $n$ grows tenfold?
:::

## The thermodynamic temperature

::: exercise exr:sdl-nitrogen {level=1 kind=computation}
A reversible engine works between a cell at the triple point of water and a flask of boiling liquid nitrogen. In each cycle it takes \qty{1000}{J} from the cell and gives \qty{283.2}{J} to the nitrogen. (a) Find the temperature of the nitrogen. (b) Find the efficiency of the engine. (c) Could a gas thermometer of nitrogen measure this temperature?
:::

::: exercise exr:sdl-chain-steps {level=1 kind=computation}
A chain of reversible engines, as in @fig:sdl-chain, starts with \qty{300}{J} taken at \qty{600}{K}. Each engine gives out \qty{50}{J} of work. (a) Find the step of temperature. (b) Find the temperatures of the reservoirs and the heat that reaches each. (c) How many engines can the chain hold?
:::

::: exercise exr:sdl-thomson-1848 {level=3 kind=derivation}
Thomson's first scale of 1848 asked that a unit of heat falling through one degree give the same work at every height of the scale. (a) A reversible engine takes the heat $Q$ at $T$ and gives heat out at $T - \mathrm{d}T$. Show that its work is $Q\,\mathrm{d}T/T$. (b) Let $\theta$ be a scale on which equal steps of $\theta$ give equal work for each unit of heat taken in. Show that $\theta = a\ln T + b$. (c) Choose $a$ and $b$ so that $\theta$ is 0 at \qty{273.15}{K} and 100 at \qty{373.15}{K}. Find $\theta$ at \qty{1000}{K}, and say where absolute zero lies on this scale.
:::

## Lab: a Peltier module

::: exercise exr:sdl-lab-minute7 {level=2 kind=data}
Use @tbl:sdl-lab-engine. (a) From the fall of the cup between minute 6 and minute 8, find the heat that the cup lost each second. Take the loss to the air as $0.12 \times (60.75 - 21) = \qty{4.77}{W}$, and find $\Phi_\mathrm{h}$. (b) Find the electric power and the efficiency at minute 7. (c) Find the Carnot efficiency between the cup and the bowl at minute 7. Is the module closer to it than at minute 3?
:::

::: exercise exr:sdl-lab-early {level=2 kind=data}
Use @tbl:sdl-lab-fridge for the first two minutes of part 2. (a) The air gave the cup about \qty{19}{J} in that time. Find $Q_\mathrm{c}$. (b) Take the current as the mean of the two readings. Find the work and the ratio $Q_\mathrm{c}/W_\mathrm{in}$. (c) Find the reversible limit at minute 2, and the share of it that the module reaches. Why is the share so much smaller than at the end of the run?
:::
