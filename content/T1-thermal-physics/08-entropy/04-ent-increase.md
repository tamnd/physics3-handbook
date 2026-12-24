---
title: The growth of entropy
---

A friend shows you two short films on a phone and says that either may be running backward. In the first a lamp swings gently on a long cord. In the second a cube of ice grows in a glass of water. You cannot judge the first, since the lamp swings alike in both directions. The second you judge at a glance. This section puts a number on what you saw (@fig:ent-film).

::: figure fig:ent-film {fig=t1-08-film width=1}
Four frames of the glass of @fig:ent-opening, stirred all the time. The number in the water is its temperature. Under each frame stands the entropy that the ice and the water have gained together since the start. It grows from left to right. A film in which it falls is running backward.
:::

## A rule for real changes

So far we have computed the change of entropy for a pan, for ice and for mixing, and each time the total grew. Clausius's inequality shows that this was no accident.

::: derivation der:ent-increase (Entropy in a real change)
Let a system go from A to B in a real process, as violent as you like. On the way it takes each small heat $\delta Q$ from a body at the temperature $T$. Now bring it back from B to A along a reversible path. The two together are a cycle, so @eq:ent-clausius holds:
$$ \int_\mathrm{A}^\mathrm{B} \frac{\delta Q}{T} + \int_\mathrm{B}^\mathrm{A} \frac{\delta Q_\mathrm{rev}}{T} \le 0 . $$
By @eq:ent-change the second integral is $S_\mathrm{A} - S_\mathrm{B}$. So
$$ S_\mathrm{B} - S_\mathrm{A} \ge \int_\mathrm{A}^\mathrm{B} \frac{\delta Q}{T} , $$ {#eq:ent-real}
with the equals sign for a reversible change.
:::

The heat over temperature that a body takes in is thus the least that its entropy can grow. In a real change there is always something on top. The gas that rushes into an empty vessel shows the extreme case. It takes in no heat, so the right side is zero, and all of its \qty{5.76}{J/K} is on top.

Close off the heat altogether, and the right side of @eq:ent-real is zero for every process.

::: law law:ent-increase (The principle of entropy increase) {evidence=lab:ent-ice-fusion}
The entropy of a system that trades no heat with its surroundings never falls. It stays the same in a reversible change, and it grows in every other:
$$ \Delta S \ge 0 . $$ {#eq:ent-increase}
The system may do work or have work done on it. This is the **principle of entropy increase**.
:::

Most systems do trade heat with others. Then draw the line further out, until it holds every body that takes part. No heat crosses this wider line, and the law holds for the whole. For a system in its surroundings we write
$$ S_\mathrm{made} = \Delta S_\text{system} + \Delta S_\text{surroundings} \ge 0 , $$ {#eq:ent-made}
and call $S_\mathrm{made}$ the entropy made. Energy only moves from one body to another. Entropy moves too, but some of it is new, and what has been made can never be removed from the world. @fig:ent-free-expansion makes this count for the two ways to double the volume of a gas.

::: figure fig:ent-free-expansion {fig=t1-08-free-expansion width=1 interactive=ent-free-expansion}
The count for one mole of gas that doubles its volume at \qty{300}{K}, in the two ways of @fig:ent-predict. (a) Slowly, against a piston: the bath loses what the gas gains, and no entropy is made. (b) Through a valve: nothing outside changes, and the whole \qty{5.76}{J/K} is made.
:::

The law does not say that each body gains entropy. A cup of coffee loses entropy as it cools, and so does water that freezes. It says that somebody else must gain at least as much, and this can cost work.

::: example ex:ent-ice-tray (What a tray of ice cubes costs)
A freezer turns \qty{0.50}{kg} of water at \qty{0}{°C} into ice at \qty{0}{°C}, in a kitchen at \qty{20}{°C}. How much does the entropy of the water fall? What is the least heat that the kitchen must take, and the least work that the freezer needs?

*Solve.* The water gives out $mL = 0.50 \times 334 = \qty{167}{kJ}$ at \qty{273.15}{K}, so
$$ \Delta S_\text{water} = -\frac{\qty{167}{kJ}}{\qty{273.15}{K}} = \qty{-611}{J/K} . $$
The freezer works in a cycle and ends as it began. So the kitchen must gain at least \qty{611}{J/K}, at \qty{293.15}{K}. That takes a heat of at least $611.4 \times 293.15 = \qty{179.2}{kJ}$. The first law gives the work, the difference of the two heats: at least \qty{12.2}{kJ}.

*Check.* A Carnot fridge between \qty{273.15}{K} and \qty{293.15}{K} moves $273.15/20 = 13.7$ joules for each joule of work, and $167/13.7 = \qty{12.2}{kJ}$. A real freezer needs several times as much. It keeps its shelves far colder than \qty{0}{°C}, and it makes entropy at every step.
:::

## Work that is lost

The entropy made is more than a count. It tells how much work we could have had and did not get.

::: derivation der:ent-lost-work (Entropy made and work lost)
A system goes from A to B and trades heat only with surroundings at the fixed temperature $T_0$. It takes in the heat $Q$ and gives out the work $W_\mathrm{out}$. All of its work counts here, also what it spends on pushing the air away.

1. By the first law $W_\mathrm{out} = Q - \Delta U$.
2. The surroundings lose the heat $Q$ at $T_0$, so $S_\mathrm{made} = \Delta S - Q/T_0$. This gives $Q = T_0\,\Delta S - T_0\,S_\mathrm{made}$.
3. Put $Q$ into the first law:
$$ W_\mathrm{out} = \left(T_0\,\Delta S - \Delta U\right) - T_0\,S_\mathrm{made} . $$ {#eq:ent-work-out}

The bracket depends only on the states A and B. So the work is largest when no entropy is made, and any other way from A to B gives less by
$$ W_\mathrm{lost} = T_0\,S_\mathrm{made} . $$ {#eq:ent-lost-work}
:::

::: lean der:ent-lost-work
Lean checks this derivation for surroundings at a fixed $T_0 > 0$. It shows that the work out is $T_0\,\Delta S - \Delta U$ less $T_0 S_\mathrm{made}$. With $S_\mathrm{made} \ge 0$ the work is the largest exactly when no entropy is made. The first law and $S_\mathrm{made} \ge 0$ are assumptions here. Lean also checks @der:ent-increase, with @eq:ent-clausius as an assumption.
:::

::: example ex:ent-lost-work (The price of an open valve)
One mole of an ideal gas at \qty{300}{K} doubles its volume through a valve, in a room at \qty{300}{K}. How much work is lost? Do the same for \qty{1000}{J} of heat that leaks from a body at \qty{400}{K} into that room.

*Solve.* The free expansion makes \qty{5.76}{J/K}, so $W_\mathrm{lost} = 300 \times 5.763 = \qty{1729}{J}$. The leak makes $1000/300 - 1000/400 = \qty{0.833}{J/K}$, so there $W_\mathrm{lost} = 300 \times 0.8333 = \qty{250}{J}$.

*Check.* The same gas behind a piston could have done the work $nRT\ln 2 = \qty{1729}{J}$. It is also the least work that it costs to push the gas back, as in @ex:sdl-undo. For the leak, a Carnot engine between \qty{400}{K} and \qty{300}{K} has an efficiency of 0.25, and it would have made \qty{250}{J} out of the \qty{1000}{J}. In both cases @eq:ent-lost-work gives the work of the best machine that could have stood in that place.
:::

@fig:ent-lost puts the leak and the engine side by side.

::: figure fig:ent-lost {fig=t1-08-lost width=0.95}
Two uses of \qty{1000}{J} of heat from a body at \qty{400}{K}, in a room at \qty{300}{K}. (a) It leaks through a bar. Entropy is made, and no work is done. (b) It drives a Carnot engine. No entropy is made, and \qty{250}{J} of work comes out.
:::

The rule also gives an old result by a new road. The cup of hot water of @ex:sdl-max-work cools in the room and loses \qty{224.1}{J/K}. The room takes its heat of \qty{73.3}{kJ} at \qty{293.15}{K} and gains \qty{249.9}{J/K}. So \qty{25.8}{J/K} is made, and $293.15 \times 25.8 = \qty{7.56}{kJ}$ of work is lost. That is exactly the work that the best engine could have drawn from the cup, and we found it with no engine and no integral over its efficiency.

No energy was lost in any of these cases. The \qty{1000}{J} of the leak are all in the room. But at the temperature of the room no engine can turn them into work any more. When people say that they save energy, they mean this: they keep energy where it can still do something.

An engineer uses @eq:ent-lost-work as a detective uses a map. She walks through a power station, finds where entropy is made, and multiplies by $T_0$. The burner, where a flame at \qty{2000}{K} heats steam at \qty{820}{K}, comes out as one of the worst places, although hardly any heat escapes there.

## Which way time runs

The laws of motion do not know past from future. Turn every velocity of the swinging lamp around, and the film that runs backward obeys Newton's laws as well as the first. The same holds for each molecule of the water and the ice. Yet the two films differ, and the principle of entropy increase says how. Of two moments in the life of an isolated system, the one with more entropy is the later. Arthur Eddington called this the **arrow of time** in 1928 [@eddington1928].

This leaves a riddle. The law says that entropy grows from now on. It would be of no use if the glass had started as cold water, with nothing left to happen. The film has a direction because there was an ice cube in the glass to begin with. Something put the glass in a state of low entropy.

Follow it back. The cube came from a freezer, and the freezer paid with work and warmed the kitchen. The work came from a power station that burned coal, or from water that the Sun had lifted into the mountains. The coal grew in the light of the Sun as well. The Sun shines because it is far hotter than the space around it, and it formed from a cloud of gas in a young universe. At each step back the total entropy was lower. So the arrow needs two things: the law, and a beginning with little entropy. Physics knows the first well. Why the universe began like that is an open question.

What about living things? A seed takes in air and water, two plain fluids, and builds a tree. Its order grows, and its entropy may well be less than that of the parts it was made from. But the tree is not shut off. It stands in a stream of energy that runs through the whole Earth.

Follow the stream with @fig:ent-earth. Averaged over the globe, day and night, each square metre of the Earth absorbs about \qty{238}{W} of sunlight. The Earth neither warms nor cools much, so it sends \qty{238}{W} back into space as infrared light. The same energy comes and goes. But the sunlight was given out by a surface at \qty{5772}{K}, and the infrared leaves a planet that looks from space like a body at \qty{255}{K}. Divide by the temperatures, as Clausius taught us. About \qty{0.04}{W/K} comes in, and \qty{0.94}{W/K} goes out, over twenty times as much. The difference is made here, by winds, rivers, trees and people. You add your own share when you sit and read, and warm the room by \qty{100}{W}. Life does not break the law. It lives on this stream, and it speeds up the making of entropy a little.

::: figure fig:ent-earth {fig=t1-08-earth width=0.95}
The stream of energy and of entropy through one square metre of the Earth, averaged over the globe. (a) As much energy goes out as comes in. (b) The heat over temperature that goes out is over twenty times what comes in.
:::

::: check chk:ent-increase
1. A body of \qty{500}{K} gives \qty{2000}{J} to one of \qty{250}{K}. Both are large. Find the entropy made.
2. The surroundings are at \qty{300}{K}. How much work is lost in question 1?
3. The entropy of a gas in a cylinder falls by \qty{3.0}{J/K}. Name one way in which this can happen, and say what must happen outside.
4. A gas with insulation all round goes slowly from A to B, and makes no entropy. Can it go back from B to A with the insulation still on? What if entropy was made on the way to B?
5. A film shows two billiard balls that meet and part on a smooth table. A second film shows the opening shot, when one ball breaks up the triangle of fifteen. Of which can you tell the direction, and why?
:::
