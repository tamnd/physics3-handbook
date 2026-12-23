---
title: Why metal feels cold
---

Take the two spoons out of the drawer again. A thermometer pressed against each reads \qty{20}{°C}, and Chapter 1 explains why: they have lain side by side all day, so they are in thermal equilibrium. Yet the metal spoon feels cold and the wooden one does not. The nerves in your skin report the temperature of the skin itself, at the place where they sit. So the two spoons must bring your skin to different temperatures, although they have the same one. We now find the temperature at which skin and spoon meet.

## Skin meets spoon

Your fingertip is at about \qty{33}{°C} when it touches a body at \qty{20}{°C}. At the surface of contact the two sides at once share one temperature, the *contact temperature* $T_\mathrm{c}$. It lies between the two. Heat leaves the finger and enters the spoon, and at first only a thin layer on each side takes part. In the finger a layer below $T_1$ grows inward, and in the spoon a layer above $T_2$ grows outward (@fig:htr-contact).

::: figure fig:htr-contact {fig=t1-05-contact width=1 interactive=htr-contact}
The temperature across the surface of contact, a tenth of a second, one second and three seconds after a finger at \qty{33}{°C} touches a thick body at \qty{20}{°C}. (a) Stainless steel. (b) Oak. The skin lies to the left of the surface, and the contact temperature is marked. In the moving figure you choose the two materials and their temperatures.
:::

Two properties of a material decide how eagerly it takes up heat. One is its conductivity $k$, which carries the heat away from the surface. The other is the heat needed to warm a cubic metre by one kelvin, $\rho c$, with the density $\rho$ and the specific heat capacity $c$. A body that stores much heat in little space warms slowly, so its surface stays near its old temperature.

We find how the two work together by an estimate with the law of conduction. Say that the surface of a thick body is suddenly held at a temperature $\Delta T$ above the rest. After the time $t$ the warmth has reached a depth $\delta$. Two statements hold, each up to a number near one.

- The heat that has crossed one square metre is stored in the warm layer. The layer has the volume $\delta$ per square metre and has warmed by about $\Delta T$, so the heat is about $\rho c\,\delta\,\Delta T$.
- That heat flowed in by conduction through about the same layer. By @eq:htr-fourier the flux density is about $k\,\Delta T/\delta$, so in the time $t$ the heat is about $k\,\Delta T\,t/\delta$.

Set the two equal, and $\Delta T$ cancels:
$$ \delta \approx \sqrt{\frac{k t}{\rho c}} . $$ {#eq:htr-depth}
The quotient $k/(\rho c)$ under the root is the *thermal diffusivity*, which B1 uses to time the cooking of food (@sec:cok-diffusion). The warmth goes in quickly at first and then ever more slowly: to reach twice as deep it needs four times as long. The heat that one square metre has taken up is
$$ \frac{Q}{A} \approx \rho c\,\delta\,\Delta T = \sqrt{k\rho c}\;\Delta T\,\sqrt{t} . $$ {#eq:htr-uptake}
All that the material brings to this heat is the product under the root. Write $b = \sqrt{k\rho c}$ for it. The name in books is the *thermal effusivity*. A large $b$ means a body that swallows heat at its surface, and a small $b$ a body that hardly takes any.

::: derivation der:htr-contact (The contact temperature)
A thick body 1 at $T_1$ touches a thick body 2 at the lower temperature $T_2$. From the first moment both surfaces are at $T_\mathrm{c}$, so body 1 has cooled by $T_1 - T_\mathrm{c}$ at its surface, and body 2 has warmed by $T_\mathrm{c} - T_2$. By @eq:htr-uptake the heat that has left each square metre of body 1 is about $b_1 (T_1 - T_\mathrm{c})\sqrt{t}$. The heat that has entered body 2 is about $b_2 (T_\mathrm{c} - T_2)\sqrt{t}$. The number that we dropped is the same on both sides, since both bodies obey the same law. No heat is stored in the surface between them, so the two amounts are equal, and $\sqrt{t}$ cancels:
$$ b_1 (T_1 - T_\mathrm{c}) = b_2 (T_\mathrm{c} - T_2) . $$
Solve for $T_\mathrm{c}$:
$$ T_\mathrm{c} = \frac{b_1 T_1 + b_2 T_2}{b_1 + b_2} , \qquad b = \sqrt{k \rho c} . $$ {#eq:htr-contact}
:::

The time has dropped out. So $T_\mathrm{c}$ is reached at once and then stays, which is why we could speak of one contact temperature. It is the mean of the two temperatures, weighted with $b$. The body with the larger $b$ pulls the contact towards its own temperature. If $b_1 = b_2$ the contact is halfway between them.

::: example ex:htr-spoons (A finger on steel and on oak)
A finger at \qty{33}{°C} touches stainless steel at \qty{20}{°C}, and then oak at \qty{20}{°C}. Find the contact temperature in each case. The values are in the table; those of the skin are from a study of the heating of tissue [@carluccio2013] and the others from Bergman and co-authors [@bergman2011].

| Material | $k$ in \unit{W/(m.K)} | $\rho$ in \unit{kg/m^3} | $c$ in \unit{J/(kg.K)} | $b$ in \unit{J/(m^2.K.s^{0.5})} |
| --- | --- | --- | --- | --- |
| skin | 0.37 | 1109 | 3391 | 1180 |
| stainless steel | 14.9 | 7900 | 477 | 7490 |
| oak | 0.17 | 545 | 2385 | 470 |

*Solve.* By @eq:htr-contact the contact with steel is at
$$ T_\mathrm{c} = \frac{1180 \times \qty{33}{°C} + 7490 \times \qty{20}{°C}}{1180 + 7490} = \qty{21.8}{°C} , $$
and the contact with oak at
$$ T_\mathrm{c} = \frac{1180 \times \qty{33}{°C} + 470 \times \qty{20}{°C}}{1180 + 470} = \qty{29.3}{°C} . $$

*Check.* Steel drags the skin down by \qty{11.2}{K}, almost to its own temperature. Oak cools it by less than \qty{4}{K}. The conductivity of steel is 88 times that of oak, but only its square root enters, so the two effusivities differ by a factor of 16.
:::

There is the answer to the drawer. The hand compares two temperatures of its own skin, \qty{21.8}{°C} and \qty{29.3}{°C}, and rightly calls the first one colder. What it cannot tell is the temperature of the spoon.

## From foam to copper

@fig:htr-contact-curve shows the contact temperature for a finger on any material at \qty{20}{°C}. Foam and cork leave the skin almost at its own temperature, so they feel neutral, even a little warm. Brick and glass lie in the middle. For the metals the curve flattens out near \qty{20}{°C}. Copper takes up heat five times as fast as stainless steel, but a finger can hardly tell the two apart, since both bring it within \qty{2}{K} of their own temperature.

::: figure fig:htr-contact-curve {fig=t1-05-contact-curve width=0.85}
The contact temperature of a finger at \qty{33}{°C} with a thick body at \qty{20}{°C}, against the effusivity $b$ of the body on a logarithmic axis, after @eq:htr-contact. The dots are materials [@bergman2011].
:::

The same formula works for hot bodies. On a day when everything in the garden is at \qty{33}{°C}, the metal chair and the wooden bench feel alike, because no heat flows either way. In stronger sun the metal feels hotter than the wood. In a sauna at \qty{90}{°C} you can sit on the wooden bench, but the head of a nail in it burns you. So metal is not cold by nature. It brings your skin nearer to its own temperature, whatever that is.

The formula has its limits. It holds for thick bodies, and only as long as the warmth has not reached their far side. By @eq:htr-depth heat crosses a steel spoon of \qty{1.5}{mm} in about
$$ t \approx \frac{\rho c\,\delta^2}{k} = \frac{\qty{7900}{kg/m^3} \times \qty{477}{J/(kg.K)} \times (\qty{0.0015}{m})^2}{\qty{14.9}{W/(m.K)}} = \qty{0.57}{s} . $$
After that the spoon has only its own small mass to give, and it warms in the hand. A sheet of aluminium foil is crossed in a few microseconds, so foil fresh from a hot oven does little harm, while the pan under it does a lot. In the finger the blood also brings new heat after some seconds. The first impression is the one that the formula describes.

## The ice on the pan

Now the two ice cubes of @fig:htr-predict. Many people expect the cube on the pan to last longer, because the pan feels colder. But the pan feels cold for the reason that it takes heat from the hand so fast, and it gives heat to the ice as fast. Aluminium has $b = 24000$ in the units of the table, 51 times the value of oak. The surface of the ice stays at \qty{0}{°C} while it melts, and pan and board both start at \qty{20}{°C}. So by @eq:htr-uptake the thick pan gives up to 51 times as much heat in the first seconds. The cube on the pan is soon standing in a pool, and the cube on the board has hardly changed. Later a film of water slows the pan down, but it wins by far. Frozen food thaws fastest on a metal tray for the same reason.

::: check chk:htr-contact
1. Two blocks of the same steel, at \qty{80}{°C} and \qty{20}{°C}, are pressed together. Find the contact temperature.
2. A bare foot at \qty{33}{°C} steps from a rug onto a tiled floor. Both are at \qty{20}{°C}. Why does the tile feel colder, and what would a thermometer say?
3. A material has $k = \qty{1.4}{W/(m.K)}$, $\rho = \qty{2300}{kg/m^3}$ and $c = \qty{880}{J/(kg.K)}$, as concrete does. Find its effusivity, and the contact temperature with a finger at \qty{33}{°C} if the concrete is at \qty{20}{°C}.
4. Heat has gone \qty{1}{mm} deep into a wooden handle after a time $t$. How long does it take to go \qty{3}{mm} deep?
5. At what temperature of the room would a metal spoon and a wooden spoon feel the same?
:::
