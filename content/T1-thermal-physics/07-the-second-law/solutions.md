---
title: Solutions
---

## Check yourself

::: answer chk:sdl-ready
1. $Q_\mathrm{c} = 500 - 150 = \qty{350}{J}$, and $\eta = 150/500 = 0.30$.
2. $\eta_\mathrm{C} = 1 - 300/450 = 0.333$.
3. By @eq:eng-carnot-ratio, $Q_\mathrm{c} = 900 \times 300/450 = \qty{600}{J}$.
4. By @eq:hwk-isothermal-work, the work done on the gas is $0.10 \times 8.314 \times 300 \times \ln 2 = \qty{173}{J}$. Its internal energy does not change, so it gives out \qty{173}{J} of heat.
5. The kinetic energy is $\tfrac12 \times 2.0 \times 3.0^2 = \qty{9.0}{J}$. Friction turns it into heat in the block and the floor.
:::

::: answer chk:sdl-irreversible
1. Friction in the brakes. The kinetic energy ends as heat in the discs, the pads and the air.
2. $(0.30 \times 60 + 0.10 \times 20)/0.40 = \qty{50}{°C}$. No: the mixture never parts again by itself into warm and cool water.
3. $0.20 \times 8.314 \times 300 \times \ln 3 = \qty{548}{J}$.
4. No. The friction turns part of the work into heat, and no squeeze in the other direction gives it back. Slow is not enough.
:::

::: answer chk:sdl-statements
1. It breaks the second law, in the form of Kelvin, and it obeys the first law, since \qty{1000}{J} in gives \qty{1000}{J} out.
2. The gas is not back in its first state: it ends at a larger volume. Turning heat into work is not the only result, so the process is not a cycle that the Kelvin statement forbids.
3. A fridge needs work from outside, so moving the heat is not its only result.
4. C takes in \qty{10}{J} of work and gives $75 + 10 = \qty{85}{J}$ to the hot reservoir. The hot reservoir loses $100 - 85 = \qty{15}{J}$, the cold one does not change, and the pair gives out $25 - 10 = \qty{15}{J}$ of work. Heat has still become work with no other result, against Kelvin.
:::

::: answer chk:sdl-carnot-theorem
1. $\eta_\mathrm{C} = 1 - 300/500 = 0.40$. The claim of 0.45 is above it, so it is impossible.
2. They are the same, $1 - T_\mathrm{c}/T_\mathrm{h}$, by part (b) of Carnot's theorem.
3. By @eq:sdl-fridge-limit, $270/(300 - 270) = 9.0$, so at most \qty{9.0}{J}.
4. X takes \qty{100}{J}, gives \qty{20}{J} of work and \qty{80}{J} to the cold reservoir. Run backward with \qty{20}{J}, R gives $20/0.25 = \qty{80}{J}$ to the hot reservoir and takes \qty{60}{J} from the cold one. The hot reservoir loses \qty{20}{J} and the cold one gains \qty{20}{J}: heat flows from hot to cold, which is allowed.
:::

::: answer chk:sdl-thermodynamic-temperature
1. $T = 273.16 \times 500/300 = \qty{455.3}{K}$.
2. For a reversible engine the ratio of the heats depends only on the reservoirs, by Carnot's theorem. A real engine has losses, and its ratio depends on the engine as well, so it would give a different reading for each engine.
3. The step is $400 \times 25/100 = \qty{100}{K}$, so the reservoirs are at 300, 200 and \qty{100}{K}. The chain holds three engines, and a fourth would need a cold reservoir at \qty{0}{K}.
4. They agree only in the limit of low filling. The readings must be taken at several fillings and followed down to zero filling, as in @sec:tem-gas-thermometer.
:::

::: answer chk:sdl-peltier-lab
1. $1.206^2/3.3 = \qty{0.441}{W}$ at minute 0, and $0.707^2/3.3 = \qty{0.151}{W}$ at minute 10.
2. Part of the heat that the cup loses goes to the air, not into the module. Without the correction $\Phi_\mathrm{h}$ is too large, and the efficiency comes out too small.
3. Heat flows by conduction through the blocks from the hot face to the cold one, across a finite difference. The current heats the resistance of the blocks. The contacts with the cup and the heat sink add more heat across a difference.
4. The module then moves heat from the bowl into the cup, so the cup warms and the bowl cools. No law is broken: the supply does the work, and the module is a heat pump.
:::

## Exercises

::: answer exr:sdl-sort
(a) Irreversible, by friction. (b) Reversible, in the limit. (c) Irreversible, by mixing. (d) Reversible.
:::

::: solution exr:sdl-sort
(a) Friction turns the kinetic energy of the book into heat, and the heat never gathers to push the book back. (b) The piston does not rub, and the heat crosses a difference that tends to zero, so this is the reversible limit of @sec:sdl-irreversible. (c) The sugar spreads through the tea and never gathers again into a lump. (d) With no friction and no air, the swing runs the same forward and backward.
:::

::: answer exr:sdl-tea-work
(a) \qty{6.80}{kJ}. (b) About \qty{1.15}{km}. (c) The energy is spread among the molecules, and no process gathers it into work by itself.
:::

::: solution exr:sdl-tea-work
(a) Here $T_1 = \qty{353.15}{K}$ and $T_0 = \qty{293.15}{K}$, with $\ln(353.15/293.15) = 0.18621$. The bracket of @eq:sdl-max-work is $60 - 293.15 \times 0.18621 = \qty{5.413}{K}$, so $W_\mathrm{max} = 0.30 \times 4186 \times 5.413 = \qty{6.80}{kJ}$. The tea gives out $0.30 \times 4186 \times 60 = \qty{75.3}{kJ}$ of heat. (b) $h = 6800/(0.60 \times 9.81) = \qty{1155}{m}$. (c) To get that work you need an engine between the tea and the room. A mug by itself only gives its heat to the air, an irreversible flow across a finite difference. The energy of the tea goes into the random motion of the molecules of the air. The Kelvin statement forbids gathering it back into the work of a jump.
:::

::: answer exr:sdl-undo-more
(a) No change: $\Delta U = 0$ and the gas stays at \qty{290}{K}. (b) \qty{1.32}{kJ}. (c) It leaves as heat to the surroundings.
:::

::: solution exr:sdl-undo-more
(a) The gas does no work, since it pushes on nothing, and no heat flows in the short time of the expansion. So $\Delta U = 0$, and for an ideal gas the temperature stays at \qty{290}{K}. (b) The least work is that of a slow isothermal squeeze, by @eq:hwk-isothermal-work: $0.50 \times 8.314 \times 290 \times \ln 3 = \qty{1324}{J}$. (c) The internal energy of the gas does not change, so all \qty{1.32}{kJ} leaves as heat to the bath or the room.
:::

::: answer exr:sdl-lamp
(a) No. (b) The Kelvin statement. (c) A colder body to give heat to.
:::

::: solution exr:sdl-lamp
(a) If it takes \qty{5}{W} of heat from the air and gives out \qty{5}{W} of light, the energy balances. (b) It would turn heat from one reservoir, the room, into work with no other result. Kelvin forbids that. (c) With a cold reservoir, such as the ground on a winter day or a bowl of ice, it could run as a heat engine. It would then give some heat to the cold body and turn only part of the heat into work.
:::

::: answer exr:sdl-kelvin-to-clausius
(a) $40 + 60 = 100$, so F obeys the first law. (b) The hot reservoir gains \qty{60}{J}, the cold one loses \qty{60}{J}, and the net work is zero. (c) The Clausius statement.
:::

::: solution exr:sdl-kelvin-to-clausius
(a) F takes in \qty{40}{J} of work and \qty{60}{J} of heat, and gives out \qty{100}{J}. (b) The hot reservoir loses \qty{40}{J} to K and gains \qty{100}{J} from F, a gain of \qty{60}{J}. The cold reservoir loses \qty{60}{J} to F. All the work of K goes into F. (c) The pair moves \qty{60}{J} from cold to hot with no other result, against Clausius. This is the second half of @der:sdl-equivalence: a machine against Kelvin, joined to a fridge, makes a machine against Clausius.
:::

::: answer exr:sdl-claims
(a) 0.30, 0.45 and 0.40. (b) Engine c. (c) Engine b. (d) Engine a.
:::

::: solution exr:sdl-claims
(a) $\eta = W/Q_\mathrm{h}$ gives $300/1000 = 0.30$, $450/1000 = 0.45$ and $400/1000 = 0.40$. (b) Engine c gives out $400 + 700 = \qty{1100}{J}$ for \qty{1000}{J} in, so it makes energy. (c) The Carnot efficiency is $1 - 300/500 = 0.40$. Engine b balances its energy, but $0.45 > 0.40$. (d) Engine a passes both tests, with $0.30 < 0.40$.
:::

::: answer exr:sdl-theorem-numbers
(a) 0.50. (b) R takes \qty{60}{J} of work and \qty{60}{J} of heat from the cold reservoir, and gives \qty{120}{J} to the hot one. (c) \qty{20}{J} from cold to hot, against Clausius.
:::

::: solution exr:sdl-theorem-numbers
(a) $\eta_\mathrm{R} = 1 - 300/600 = 0.50$. (b) X gives \qty{60}{J} of work and \qty{40}{J} to the cold reservoir. Run backward with \qty{60}{J} of work, R gives $60/0.50 = \qty{120}{J}$ to the hot reservoir and takes $120 - 60 = \qty{60}{J}$ from the cold one. (c) The hot reservoir loses \qty{100}{J} and gains \qty{120}{J}. The cold one gains \qty{40}{J} and loses \qty{60}{J}. So \qty{20}{J} moves from cold to hot with no net work, against Clausius. This is the gain $Q_\mathrm{h}(\eta_\mathrm{X}/\eta_\mathrm{R} - 1) = 100 \times (0.60/0.50 - 1)$ of @thm:sdl-carnot.
:::

::: answer exr:sdl-two-stage
(a) 0.333 and 0.25. (b) 0.50. (c) The product of the two ratios $Q_\mathrm{c}/Q_\mathrm{h}$ is $T_3/T_1$.
:::

::: solution exr:sdl-two-stage
(a) $\eta_\mathrm{A} = 1 - 400/600 = 0.333$ and $\eta_\mathrm{B} = 1 - 300/400 = 0.25$. (b) For each joule that A takes in, it gives $400/600$ of a joule to B. B gives $300/400$ of that to the cold reservoir. That is $0.667 \times 0.75 = 0.50$ of a joule, so $\eta = 0.50$, the same as $1 - 300/600$. (c) For temperatures $T_1 > T_2 > T_3$, the pair gives out $(T_2/T_1)(T_3/T_2) = T_3/T_1$ of each joule. Its efficiency is $1 - T_3/T_1$, the Carnot efficiency between the outer two. The step of @der:sdl-ratio uses the same fact.
:::

::: answer exr:sdl-fridge-limits
(a) 15.4 and 6.4. (b) \qty{7.8}{W}. (c) The larger difference of temperature lowers the limit.
:::

::: solution exr:sdl-fridge-limits
(a) For the fridge, $277/(295 - 277) = 277/18 = 15.4$. For the freezer, $255/(295 - 255) = 255/40 = 6.4$. (b) It needs at least $50/6.375 = \qty{7.8}{W}$. (c) The limit of @eq:sdl-fridge-limit falls as the difference grows. Each joule of heat out of a freezer needs more work than out of a fridge, and real machines follow the same trend.
:::

::: answer exr:sdl-bath-work
(a) \qty{418.6}{kJ}. (b) \qty{61.9}{kJ}. (c) 0.148, a little more than half of the starting Carnot efficiency 0.268.
:::

::: solution exr:sdl-bath-work
(a) $Q = 1.0 \times 4186 \times 100 = \qty{418.6}{kJ}$. (b) With $T_1 = \qty{373.15}{K}$ and $T_0 = \qty{273.15}{K}$, $\ln(373.15/273.15) = 0.31196$. The bracket of @eq:sdl-max-work is $100 - 273.15 \times 0.31196 = 100 - 85.21 = \qty{14.79}{K}$, so $W_\mathrm{max} = 4186 \times 14.79 = \qty{61.9}{kJ}$. (c) $61.9/418.6 = 0.148$. The Carnot efficiency starts at $1 - 273.15/373.15 = 0.268$ and falls to zero, so the share is a little more than half of it.
:::

::: hint exr:sdl-two-cups
For a reversible engine, $\delta Q_1/T_1 = \delta Q_2/T_2$. The hot cup gives $\delta Q_1 = -mc\,\mathrm{d}T_1$ and the cold cup takes $\delta Q_2 = mc\,\mathrm{d}T_2$. So $\mathrm{d}T_1/T_1 + \mathrm{d}T_2/T_2 = 0$. The work is the heat that the hot cup gives out less the heat that the cold one takes in.
:::

::: answer exr:sdl-two-cups
(b) $T_\mathrm{f} = \sqrt{353.15 \times 293.15} = \qty{321.75}{K}$, or \qty{48.6}{°C}. The work is $mc\,(T_1 + T_2 - 2T_\mathrm{f}) = 0.20 \times 4186 \times 2.79 = \qty{2.34}{kJ}$. (c) That work has left the water, so less energy stays in it.
:::

::: answer exr:sdl-chain-program
(a) \qty{6852}{J}, \qty{7493}{J} and \qty{7556}{J}. (b) The limit is \qty{7563}{J}. (c) By about 10.
:::

::: solution exr:sdl-chain-program
(a) The package `examples/T1/cycle` does (a), and its tests check the numbers below. `Chain` takes the heat of each step at the bottom of the step, and `MaxWork` is @eq:sdl-max-work.

```go file=examples/T1/cycle/maxwork.go region=maxwork
// Chain cools the cup to the room through n reversible engines. Each takes
// the heat of one equal step of temperature, at the bottom of its step, since
// heat flows into it only from warmer water. Each gives the rest to the room.
// It returns the total work, in J.
func Chain(n int) float64 {
    h := (CupT - RoomT) / float64(n)
    w := 0.0
    for i := 0; i < n; i++ {
        t := RoomT + float64(i)*h
        q := CupMass * CupC * h
        w += q * (1 - RoomT/t)
    }
    return w
}

// MaxWork is the integral of eq:sdl-max-work, the limit of Chain for large n.
func MaxWork() float64 {
    return CupMass * CupC * ((CupT - RoomT) - RoomT*math.Log(CupT/RoomT))
}
```

With $n = 10$, 100 and 1000 the chain gives \qty{6852}{J}, \qty{7493}{J} and \qty{7556}{J}. (b) The limit is \qty{7563}{J}. Each engine takes its heat at the bottom of its step, a little below the water that gives it. Each engine therefore falls a little short of the best. That is heat across a finite difference, and the chain loses work by it. (c) The shortfall is \qty{711}{J}, \qty{70.7}{J} and \qty{7.06}{J}, so it falls by 10 each time $n$ grows tenfold. A finer chain loses less, and only an endless chain of reversible steps reaches the limit.
:::

::: answer exr:sdl-nitrogen
(a) \qty{77.36}{K}. (b) 0.717. (c) Not with nitrogen, which condenses there, but a thermometer of helium could.
:::

::: solution exr:sdl-nitrogen
(a) By @eq:sdl-thermodynamic-temperature, $T = 273.16 \times 283.2/1000 = \qty{77.36}{K}$. (b) $\eta = 1 - 283.2/1000 = 0.717$. (c) Nitrogen boils at this temperature, so its gas is far from ideal, and a bulb of it holds liquid. Helium stays a gas down to about \qty{4}{K}, so a gas thermometer of helium can measure \qty{77}{K}, and it agrees with the engine.
:::

::: answer exr:sdl-chain-steps
(a) \qty{100}{K}. (b) 500, 400, 300, 200 and \qty{100}{K}, with 250, 200, 150, 100 and \qty{50}{J}. (c) Five engines.
:::

::: solution exr:sdl-chain-steps
(a) Each engine lowers the temperature by $T_\mathrm{h} w/Q_\mathrm{h} = 600 \times 50/300 = \qty{100}{K}$. (b) The heat at each reservoir is $Q_\mathrm{h} T/T_\mathrm{h} = T/2$ in joules for $T$ in kelvins. So the reservoirs at 500, 400, 300, 200 and \qty{100}{K} receive 250, 200, 150, 100 and \qty{50}{J}. (c) Five engines reach \qty{100}{K}. A sixth engine would take \qty{50}{J} there and give it all out as work, with a cold reservoir at \qty{0}{K}, against Kelvin. So the chain holds five engines.
:::

::: hint exr:sdl-thomson-1848
For (b), the work for each unit of heat in a step $\mathrm{d}T$ is $\mathrm{d}T/T$. The scale asks that it be a fixed number times $\mathrm{d}\theta$. Integrate.
:::

::: answer exr:sdl-thomson-1848
(b) $\theta = a\ln T + b$. (c) $\theta = 100\ln(T/273.15)/\ln(373.15/273.15)$, so $\theta = 416$ at \qty{1000}{K}. Absolute zero lies infinitely far down, at $\theta \to -\infty$.
:::

::: answer exr:sdl-lab-minute7
(a) \qty{23.55}{W}, so $\Phi_\mathrm{h} = \qty{18.78}{W}$. (b) \qty{0.209}{W} and 0.0111. (c) 0.134. The module reaches 0.083 of it, about the same share as at minute 3.
:::

::: solution exr:sdl-lab-minute7
(a) The cup falls from 63.0625 to \qty{58.5625}{°C}, by \qty{4.5}{K}, in \qty{120}{s}. It loses $628 \times 4.5/120 = \qty{23.55}{W}$, and $\Phi_\mathrm{h} = 23.55 - 4.77 = \qty{18.78}{W}$. (b) $P = 0.830^2/3.3 = \qty{0.209}{W}$, and $\eta = 0.209/18.78 = 0.0111$. (c) The cup is at \qty{333.90}{K} and the bowl at \qty{289.275}{K}, so $\eta_\mathrm{C} = 1 - 289.275/333.90 = 0.134$. The module reaches $0.0111/0.134 = 0.083$ of it, against 0.085 at minute 3. Both efficiencies fall as the cup cools, and their ratio hardly changes.
:::

::: answer exr:sdl-lab-early
(a) \qty{1707}{J}. (b) \qty{1236}{J} and 1.38. (c) 97.2, and the module reaches 0.014 of it.
:::

::: solution exr:sdl-lab-early
(a) The cup falls by $21.0000 - 18.3125 = \qty{2.6875}{K}$, so its water loses $628 \times 2.6875 = \qty{1688}{J}$. With the \qty{19}{J} from the air, $Q_\mathrm{c} = \qty{1707}{J}$. (b) The current is $(2.080 + 2.041)/2 = \qty{2.06}{A}$, so $W_\mathrm{in} = 5.00 \times 2.06 \times 120 = \qty{1236}{J}$, and $Q_\mathrm{c}/W_\mathrm{in} = 1707/1236 = 1.38$. (c) At minute 2 the cup is at \qty{291.46}{K} and \qty{3.0}{K} below the bowl. The limit is $291.46/3.0 = 97.2$, and the module reaches $1.38/97.2 = 0.014$ of it. A small difference makes the limit huge, but the losses of the module do not shrink with it. The current heats the module and the conduction leaks heat back, so the module stays far below the limit.
:::
