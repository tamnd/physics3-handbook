---
title: Hot, cold and thermal equilibrium
---

The words "hot" and "cold" are older than physics, and each of us has a sense for them in the skin. This section shows why that sense is a poor guide, and what physics puts in its place: a state that two bodies reach together when they touch.

## What the hand feels

In 1690 John Locke described a test that anyone can do [@locke1690, Book 2, Chapter 8]. Fill three bowls with water: hot water on the left, cold water on the right and water at room temperature in the middle. Put the left hand in the hot bowl and the right hand in the cold one for a minute. Then put both hands in the middle bowl. The water feels cold to the left hand and warm to the right hand at the same moment (@fig:tem-three-bowls). One bowl of water cannot be warm and cold at once, so the hands are not reporting a property of the water. Each hand reports how its own skin is changing.

::: figure fig:tem-three-bowls {fig=t1-01-three-bowls width=1}
Locke's test with three bowls. (a) The left hand rests in hot water, the right hand in cold water. (b) Both hands go into the middle bowl at room temperature. The middle water feels cold to the left hand, which loses energy to it, and warm to the right hand, which gains energy from it.
:::

A second test needs no bowls. Leave a steel spoon and a wooden spoon on a table overnight, and touch each one in the morning. The steel feels colder. Both have been in the same room for hours, and any thermometer that you hold against them gives the same reading. Steel carries energy away from the skin faster than wood does, and the nerves of the skin respond to the rate at which the skin loses energy. The hand measures a flow, not a state.

A physical quantity needs a test that does not depend on the person who makes it. The way to such a test starts from what happens when two bodies touch.

## Walls that pass energy and walls that do not

Take two bodies, each in a state that does not change while nothing touches it. A body of gas in a closed bottle has a fixed volume and a pressure that stays the same. A block of copper has a fixed length and an electrical resistance that stays the same. Now bring the two bodies into contact, through a thin sheet of metal, with no work done on either. In general their properties start to change. The pressure of the gas rises or falls, and the resistance of the copper falls or rises. After a while the changes stop, and the two bodies stay in their new states for as long as you leave them.

The changes depend on the wall between the bodies. A thin sheet of copper lets them happen fast. A thick sheet of foam plastic slows them down a great deal, and the double wall of a vacuum flask, with a vacuum between two silvered glass walls, slows them down so much that a hot drink stays hot for a day. Physics gives a name to the two ideal limits. A *diathermal* wall lets the states of the bodies on its two sides change in this way, with no work and no matter crossing it. An *adiabatic* wall does not: two bodies on its two sides keep their states, whatever they are, as long as nothing does work on them. @fig:tem-walls compares the two.

::: figure fig:tem-walls {fig=t1-01-walls width=1}
Two bodies in contact through two kinds of wall, drawn with the reading of a gauge on each body against time. (a) Through a diathermal wall the readings of the two bodies change until they stop together. (b) Through an adiabatic wall each reading stays where it started. Simulated readings, in arbitrary units.
:::

What crosses a diathermal wall is energy. M1 met energy that moves when a force does work. Here energy moves with no force moving anything that you can see, and Chapter 3 gives that energy its name, heat. This chapter needs only the result: the changes stop.

## Thermal equilibrium

::: definition def:tem-equilibrium (Thermal equilibrium)
Two bodies are in **thermal equilibrium** with each other when, after they are brought into contact through a diathermal wall, neither of their states changes. A body is in thermal equilibrium with itself when its state does not change while an adiabatic wall surrounds it.
:::

The definition is a test that anyone can make with any two bodies, and it needs no idea of hot or cold. It asks one question: do the states change when the wall between the bodies passes energy? If they do not, the bodies are in equilibrium. If they do, the bodies were not in equilibrium, and they reach it after a time.

The state of a body here means the few quantities that describe it as a whole: the pressure and the volume of a gas, the length and the force of a stretched wire, the resistance of a coil. These are large-scale quantities that a gauge can read. The molecules inside go on moving at all times, but the gauge readings settle. @sec:tem-molecules looks at the molecules.

## How long equilibrium takes

A thermometer reads the temperature of a body only once it has come to equilibrium with the body. A thermometer that has been on a cold table needs time to warm up in a cup of hot water, and the reading in the first seconds is too low. For a small probe in well-stirred water the difference $\Delta T$ between the reading and its final value falls by the same fraction in each second. So it falls as an exponential,
$$ \Delta T = \Delta T_0\, \mathrm{e}^{-t/\tau} , $$ {#eq:tem-lag}
where $\Delta T_0$ is the difference at the start and $\tau$ is the time constant of the probe. In a time $\tau$ the difference falls to $1/\mathrm{e} = 0.37$ of its value, in $3\tau$ to $0.05$ and in $5\tau$ to $0.007$. @fig:tem-probe-lag shows readings of this kind. The time constant depends on the probe and on the water around it. A thin wire in stirred water may have $\tau$ of a fraction of a second, and a thick glass thermometer in still air a minute or more.

::: figure fig:tem-probe-lag {fig=t1-01-probe-lag width=0.8 interactive=tem-probe-lag}
The reading of a probe with a time constant of \qty{4}{s}, moved from air at \qty{20}{°C} into stirred water at \qty{80}{°C} at the time zero. The reading reaches \qty{79.9}{°C} after \qty{26}{s}. The dashed line marks the time constant, when the reading has gone 63 % of the way. Simulated readings.
:::

::: example ex:tem-probe-lag (When to read a probe)
A probe with the time constant $\tau = \qty{4}{s}$ sits in air at room temperature and goes into stirred water that is warmer by $\Delta T_0 = \qty{60}{K}$. How long must you wait until the reading is within $\Delta T_1 = \qty{0.1}{K}$ of the temperature of the water?

*Set up.* By the law of @eq:tem-lag the difference reaches $\Delta T_1$ at the time $t$ where $\Delta T_1 = \Delta T_0\, \mathrm{e}^{-t/\tau}$. Take the logarithm of both sides and solve for $t$.

*Solve.*
$$ t = \tau \ln \frac{\Delta T_0}{\Delta T_1} = \qty{26}{s} . $$
*Check.* The ratio of the differences is 600, and $\ln 600 = 6.4$, so the wait is about six and a half time constants. A rule of thumb follows: to read a probe to one part in a thousand of the change, wait seven time constants.
:::

The exponential is a model, not a law of nature. It holds when the probe is small, so that its inside has one temperature, and when the water around it does not change. A large thermometer, a still liquid or a probe in air can follow a slower curve. The air in the jar of @lab:tem-jar-zero comes to its bath in the same way, in minutes. Chapter 5 derives the exponential from the flow of energy through the surface of the probe.

::: check chk:tem-equilibrium
1. Why does a tiled floor feel colder to a bare foot than a carpet in the same room?
2. Is a closed vacuum flask an adiabatic wall, a diathermal wall or neither? Give a reason from what it does to a hot drink over a day.
3. A gas in a bottle and a block of copper touch through a thin copper sheet for an hour. Neither changes in that hour. What can you say about the two bodies?
4. A probe has the time constant \qty{2}{s}. After how many seconds has it gone 95 % of the way to the temperature of the water?
:::
