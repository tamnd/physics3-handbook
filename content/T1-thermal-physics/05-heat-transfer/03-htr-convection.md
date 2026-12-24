---
title: Convection
---

Hold a hand a few centimetres beside a candle flame, and it feels pleasantly warm. Hold it at the same distance above the flame, and you must pull it back at once. The flame is equally hot in both directions, and still air conducts so badly that it cannot explain the difference. Above the flame the air itself is on the move. It rises, and takes its heat along.

## A fluid that carries heat

Air near the flame warms, expands and becomes less dense than the air around it. The colder, denser air sinks in from the sides and pushes the warm air up. Nothing in this says that heat rises: heat goes from hot to cold in every direction. It is the warm fluid that rises, because it is lighter for its volume.

::: definition def:htr-convection (Convection)
**Convection** is the transport of heat by the flow of a fluid, a liquid or a gas, that carries its internal energy with it. In *natural convection* the differences of temperature themselves drive the flow. In *forced convection* a pump, a fan or the wind drives it.
:::

A pan of water on a hot plate shows natural convection as a pattern (@fig:htr-cells). The water at the bottom warms and rises, cools at the surface and sinks again beside the next rising stream. In a room with a radiator the air goes round in the same way. The land and the sea do it on the scale of a coast, and the sea breeze is the lower half of the circle.

::: figure fig:htr-cells {fig=t1-05-cells width=1}
Two kinds of natural convection. (a) Cells in a pan of water above a hot plate. The warm water rises, spreads at the top and sinks as it cools. (b) The air beside a warm wall. The wall heats a thin layer, which rises along it, and at the wall itself the air is at rest.
:::

## The heat transfer coefficient

How much heat does a flow carry away from a warm surface? To compute it from the motion of the fluid is hard, even for a computer. An experiment is easier, and its result can be put into one number. Newton already found in 1701 that hot iron in a steady draught loses heat in proportion to its excess of temperature over the air [@newton1701].

::: definition def:htr-coefficient (Heat transfer coefficient)
A surface of area $A$ at the temperature $T_\mathrm{s}$ gives heat to a fluid that is at $T_\mathrm{f}$ away from the surface. The **heat transfer coefficient** $h$ is defined by
$$ \Phi = hA\,(T_\mathrm{s} - T_\mathrm{f}) , $$ {#eq:htr-convection}
and its unit is \unit{W/(m^2 K)}.
:::

The coefficient is not a constant of the material, as $k$ is. It depends on the fluid, on its speed, and on the size and the shape of the surface. In natural convection it also grows a little with the difference of temperature, because a hotter surface drives a faster flow. @fig:htr-h gives the usual ranges. A moving fluid carries more than a still one, a liquid more than a gas, and boiling water most of all.

::: figure fig:htr-h {fig=t1-05-h width=0.85}
Typical ranges of the heat transfer coefficient, on a logarithmic axis [@bergman2011, Chapter 1].
:::

The number has a simple picture. At the surface itself the fluid sticks and does not move, so heat must cross a thin layer by conduction. A layer of thickness $\delta$ would pass the flux density $k(T_\mathrm{s} - T_\mathrm{f})/\delta$. Compare that with @eq:htr-convection, and $h = k/\delta$. Indoors, the air beside a wall has $h$ of about \qty{2.5}{W/(m^2 K)} by convection. With $k = \qty{0.026}{W/(m.K)}$ for air, that is as if \qty{10}{mm} of still air covered the wall. A wind makes this layer thinner.

By @eq:htr-resistance a surface has the resistance $R = 1/(hA)$. So the values that the builders gave us in @sec:htr-conduction are coefficients in another form. Outdoors \qty{0.04}{m^2 K/W} means $h = 1/0.04 = \qty{25}{W/(m^2 K)}$, a windy place. Indoors \qty{0.13}{m^2 K/W} means \qty{7.7}{W/(m^2 K)}. Only about \qty{2.5}{W/(m^2 K)} of it is convection. The rest is radiation between the wall and the room, which acts like a coefficient of its own. @sec:htr-radiation computes it.

## Wind and clothes

A thin layer of warm air clings to your skin as well. In still air a standing person has $h = \qty{3.4}{W/(m^2 K)}$ by convection, and in a wind of \qty{5}{m/s} about \qty{27}{W/(m^2 K)}, eight times as much [@dedear1997]. That is the reason why a windy day feels so much colder than a calm one. Weather services turn it into a *wind chill* temperature, for which B1 gives the formula (@sec:bdy-keeping-warm). The wind speeds up the loss, but it cannot cool a dry body below the temperature of the air. A thermometer reads the same in the wind and out of it.

A blanket fights both kinds of loss. Its pockets of still air conduct badly, and its cloth keeps the wind away from the layer at the skin. The blanket gives out no heat of its own. The warmth comes from your body, which turns about \qty{100}{J} of food energy into heat every second. Wrap the same blanket round a block of ice, and it will slow the melting.

## How fast a cup cools

Leave a mug of tea on the table, and it cools fast at first and then more and more slowly. F3 met this as a rule taken from experience, *Newton's law of cooling*. Now we can derive it, and find what sets its pace.

::: derivation der:htr-newton (Newton's law of cooling)
A body with the heat capacity $C$ has the same temperature $T$ all through. It stands in a fluid at $T_\mathrm{a}$, with the heat transfer coefficient $h$ over its surface $A$. By @eq:htr-convection it loses heat at the rate $hA(T - T_\mathrm{a})$. No work is done on it, so by the first law its internal energy falls at this rate. A body that cools by $\mathrm{d}T$ loses $C\,\mathrm{d}T$, so
$$ C\,\frac{\mathrm{d}T}{\mathrm{d}t} = -hA\,(T - T_\mathrm{a}) . $$
Divide by $C$, and this is the equation of F3, @eq:fod-cooling, with the time constant
$$ \tau = \frac{C}{hA} . $$ {#eq:htr-tau}
If $h$ stays the same, the excess over the air falls exponentially,
$$ T - T_\mathrm{a} = (T_0 - T_\mathrm{a})\,e^{-t/\tau} , $$ {#eq:htr-cooling}
where $T_0$ is the temperature at the start.
:::

::: lean der:htr-newton
Lean checks this derivation for $C$, $h$ and $A$ greater than zero. It takes any function $T(t)$ that obeys $C\,\mathrm{d}T/\mathrm{d}t = -hA(T - T_\mathrm{a})$ at each time, and shows that it is @eq:htr-cooling with $\tau = C/(hA)$. So no other curve obeys this law. The law of convection is an assumption here.
:::

So a body cools slowly if it stores much heat and has little surface to lose it through. That is why a full pot stays warm longer than a cup. The time constant is also $\tau = RC$ with $R = 1/(hA)$, the same form as for a capacitor that empties through a resistor. Two conditions stand behind the law. The body must have one temperature inside, so the heat must cross the body more easily than it leaves the surface. And $h$ must not change, which is true for a fan or a wind, and nearly true for natural convection over a small range of temperature.

::: example ex:htr-tea (The time constant of a mug of tea)
A mug holds \qty{0.25}{kg} of tea under a lid. The mug is made of glass, with a mass of \qty{0.30}{kg} and a specific heat capacity of \qty{750}{J/(kg.K)}. Tea has the \qty{4186}{J/(kg.K)} of water. The lid and the wall together have an area of \qty{0.028}{m^2}. Take $h = \qty{10}{W/(m^2 K)}$ for convection and radiation together, a model value. Find the time constant, and the time in which the tea cools from \qty{80}{°C} to \qty{50}{°C} in a room at \qty{20}{°C}.

*Solve.* The heat capacity is
$$ C = \qty{0.25}{kg} \times \qty{4186}{J/(kg.K)} + \qty{0.30}{kg} \times \qty{750}{J/(kg.K)} = \qty{1270}{J/K} . $$
By @eq:htr-tau,
$$ \tau = \frac{\qty{1270}{J/K}}{\qty{10}{W/(m^2 K)} \times \qty{0.028}{m^2}} = \qty{4540}{s} , $$
which is 76 minutes. The excess falls from \qty{60}{K} to \qty{30}{K}, to one half, so by @eq:htr-cooling
$$ t = \tau \ln 2 = \qty{4540}{s} \times 0.693 = \qty{3150}{s} , $$
or 52 minutes.

*Check.* At the start the mug loses $10 \times 0.028 \times 60 = \qty{17}{W}$, as much as a small lamp gives. A mug without a lid cools far sooner than this. Its open surface also loses water vapour, and each gram that evaporates takes over \qty{2}{kJ} with it. In @lab:htr-cup-cooling you measure that share.
:::

::: check chk:htr-convection
1. Why does a radiator stand under the window, and an air conditioner hang high on the wall?
2. A plate of \qty{0.50}{m^2} at \qty{60}{°C} stands in air at \qty{20}{°C}, with $h = \qty{8.0}{W/(m^2 K)}$. Find the heat flow rate.
3. A fan raises $h$ in question 2 to \qty{40}{W/(m^2 K)}. How thick is the layer of still air that passes as much heat, before and after? Take $k = \qty{0.026}{W/(m.K)}$.
4. An aluminium can holds \qty{0.33}{kg} of water, with a surface of \qty{0.030}{m^2} and $h = \qty{10}{W/(m^2 K)}$. Leave out the metal, and find its time constant.
5. A dry motorcycle and the air around it are both at \qty{10}{°C}. A strong wind of the same temperature blows on it all night. How cold does the motorcycle get?
:::
