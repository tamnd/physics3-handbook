---
title: Friction and thermal energy
---

Rub your palms together hard for ten seconds, and they grow warm. In @ex:wrk-slide a box of \qty{5.0}{kg} slid \qty{2.4}{m} along a level floor and stopped. Friction did \qty{-35.3}{J} of work on it, so the box lost \qty{35.3}{J} of kinetic energy, and no store of mechanical energy gained it. Where did the energy go? This section follows it into the warmth of the box and the floor. It then states one of the widest laws of physics, the conservation of energy.

## A new store: thermal energy

Hot brakes, a warm saw blade and a rope that burns the hands as it slides all tell the same story. Where two surfaces slide over each other, both of them warm up. Matter is made of atoms and molecules that move all the time, each in its own random way. In a warmer body they move faster on average. The energy of this random motion of the particles in a body is its **thermal energy**, $E_\text{th}$. A body at rest can hold thermal energy, and the same body holds more of it when it is warmer. T1 measures this store in detail, but here we need only its changes.

Sliding friction turns kinetic energy into thermal energy. The rough spots of the two surfaces catch on each other, bend and break off, and they set their atoms shaking. So the ordered motion of the whole box becomes the random motion of the particles in the box and in the floor.

## Choosing the system

The slide of the box can be told in two ways, as @fig:cen-two-systems shows. The two accounts differ only in what the system holds.

*Only the box.* The floor is outside the system, so its friction is a force from outside. Its work on the box is $W_f = -F_{f,k}\,d$ (@eq:wrk-friction), here \qty{-35.316}{J}. By the work-energy theorem (@eq:kpe-work-energy), the kinetic energy of the box falls by \qty{35.316}{J} to zero. This account treats the box as one body, as Chapter 3 did. It is right, but it does not say where the energy went.

*The box and the floor.* Now friction acts between two parts of the system. The forces from outside are the pull of the Earth and the support under the floor. Neither does work, since nothing moves up or down, so the energy stays in the system. The kinetic energy of the box falls, and the thermal energy of the box and the floor grows by the same amount:
$$ \Delta E_\text{th} = F_{f,k}\,d , $$ {#eq:cen-thermal}
where $d$ is the distance that the two surfaces slide over each other. For the box, $\Delta E_\text{th} = \qty{14.715}{N} \times \qty{2.4}{m} = \qty{35.316}{J}$.

The thermal energy goes into both surfaces, not only into the box. @eq:cen-thermal gives the total, but not how the two surfaces share it. The product $F_{f,k}\,d$ has the same size as the work of friction on the box, yet it means something different. $W_f$ is the work on one body, while $F_{f,k}\,d$ is the energy that appears in two.

::: figure fig:cen-two-systems {fig=s15-04-two-systems width=1}
The box of @ex:wrk-slide slides \qty{2.4}{m} to rest, told with two choices of system (dashed outline). (a) Only the box, as one body: friction is a force from outside, and its negative work takes away the kinetic energy. (b) The box and the floor: friction acts inside the system, and the kinetic energy becomes thermal energy. Compare the bar of the work in (a) with the bar of $E_\text{th}$ in (b).
:::

## Mechanical energy and thermal energy

Now let a body slide down a slope, or squash a spring as it slides. Take the system to hold the body, the Earth, any spring and the surface. Suppose that no force from outside does work on this system. Its energy is then shared between mechanical energy and thermal energy. Between a moment 1 and a later moment 2,
$$ K_1 + U_1 = K_2 + U_2 + \Delta E_\text{th} , $$ {#eq:cen-friction-energy}
where $U$ stands for $U_g + U_s$, and $\Delta E_\text{th} = F_{f,k}\,d$ for the distance slid between the two moments. The mechanical energy falls by exactly the thermal energy gained. With no sliding friction, $\Delta E_\text{th} = 0$, and @eq:cen-friction-energy becomes @eq:cen-conservation, the conservation of mechanical energy (@law:cen-mechanical).

Sliding friction never makes $\Delta E_\text{th}$ negative. A sliding body warms the surfaces, and warm surfaces never cool down by themselves to push the body along. So friction can take mechanical energy away, but it never gives any back.

::: example ex:cen-sledge (A sledge on level snow)
The sledge and the child of @ex:wrk-sledge, \qty{25}{kg} in all, reach the level snow at the foot of a hill at \qty{6.0}{m/s}, @fig:cen-ex-sledge. Nobody pulls the rope now, and the coefficient of kinetic friction is $\mu_k = 0.10$. Find how far the sledge slides before it stops, and leave out the drag of the air.

Inputs: $m = \qty{25}{kg}$; $v_1 = \qty{6.0}{m/s}$; $\mu_k = 0.10$; $g = \const{g}$.

Estimate: the weight is about \qty{250}{N}, so friction is about \qty{25}{N}. The kinetic energy is about $\frac{1}{2} \times 25 \times 36 \approx \qty{450}{J}$, so the slide is about $450/25 = \qty{18}{m}$.

*The system.* The sledge, the child and the snow. On level snow $U_g$ stays the same, and there is no spring. So @eq:cen-friction-energy reads $K_1 = K_2 + \Delta E_\text{th}$, with $K_2 = 0$ at the stop.

*The energy.* At the foot of the hill the kinetic energy is
$$ K_1 = \frac{1}{2} m v_1^2 = \frac{1}{2} \times \qty{25}{kg} \times (\qty{6.0}{m/s})^2 = \qty{450}{J} . $$

*The friction.* On level snow $F_N = m g = \qty{245.25}{N}$, so by @eq:frc-kinetic
$$ F_{f,k} = \mu_k F_N = 0.10 \times \qty{245.25}{N} = \qty{24.525}{N} . $$

*The distance.* All of $K_1$ becomes thermal energy, so $F_{f,k}\,d = K_1$ and
$$ d = \frac{K_1}{F_{f,k}} = \frac{\qty{450}{J}}{\qty{24.525}{N}} = \qty{18.349}{m} \approx \qty{18}{m} . $$

Units: a joule is a newton metre, so joules divided by newtons give metres.

Check: in symbols, $d = \frac{1}{2} m v_1^2 / (\mu_k m g) = v_1^2 / (2 \mu_k g)$, so the mass cancels, and a light sledge and a heavy one slide equally far. With less friction the slide grows longer, and with none at all the sledge would never stop on level snow. At twice the speed it slides four times as far, \qty{73}{m}.
:::

::: figure fig:cen-ex-sledge {fig=s15-04-ex-sledge width=1}
The sledge of @ex:cen-sledge. (a) It reaches the level snow at \qty{6.0}{m/s} and slides \qty{18.3}{m} to rest. The solid arrow is the kinetic friction of the snow on the sledge. (b) The energy bars at the foot of the hill, halfway and at the stop. As the bar of $K$ shrinks, the bar of $E_\text{th}$ grows, and their total stays \qty{450}{J}.
:::

## Brakes and skids

A braking car loses all its kinetic energy, so where does the thermal energy appear? The answer depends on what slides. With rolling wheels, the tyres do not slide on the road, and the road gives static friction (@sec:frc-roads). Static friction acts where nothing slides, so it warms nothing. The sliding happens inside the brakes, where pads press on discs that turn with the wheels, so the discs and the pads grow hot. On a racing car they can even glow red. With locked wheels the tyres skid over the road instead. The thermal energy then goes into the tyres and the road, and the hot rubber leaves black marks.

In both cases, the system of the car and the road loses all of its kinetic energy and gains the same amount of thermal energy. This is true if the drag of the air is left out.

::: example ex:cen-car (The thermal energy of a braking car)
The car of @ex:kpe-car, \qty{1200}{kg}, brakes to rest from \qty{50}{km/h} on a level road. Find the thermal energy that braking gives. In a second stop from the same speed, the driver brakes so hard that the wheels lock on dry concrete. Find the length of the skid, with $\mu_k = 0.70$ for rubber on dry concrete [@ling2016, Table 6.1]. Leave out the drag of the air in both stops, @fig:cen-ex-car.

Inputs: $m = \qty{1200}{kg}$; $v_1 = \qty{50}{km/h}$; $\mu_k = 0.70$; $g = \const{g}$.

Estimate: as in @ex:kpe-car, $K \approx \frac{1}{2} \times \qty{1000}{kg} \times (\qty{14}{m/s})^2 \approx \qty{100}{kJ}$. Friction on the locked tyres is about $0.7 \times \qty{12}{kN} \approx \qty{8}{kN}$, so the skid is about $\qty{100}{kJ} / \qty{8}{kN} \approx \qty{12}{m}$.

*The thermal energy.* The speed is $v_1 = \qty{50000}{m} / \qty{3600}{s} = \qty{13.889}{m/s}$, so
$$ K_1 = \frac{1}{2} m v_1^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.889}{m/s})^2 = \qty{115.74}{kJ} . $$
The car ends at rest on the same level, so by @eq:cen-friction-energy all of this becomes thermal energy: $\Delta E_\text{th} = \qty{115.74}{kJ} \approx \qty{116}{kJ}$.

*The skid.* With the wheels locked, the tyres slide over the road. On a level road $F_N = m g$, so
$$ F_{f,k} = \mu_k m g = 0.70 \times \qty{1200}{kg} \times \const{g} = \qty{8240.4}{N} . $$
The skid ends when all of $K_1$ is thermal energy, at $F_{f,k}\,d = K_1$:
$$ d = \frac{K_1}{F_{f,k}} = \frac{\qty{115740}{J}}{\qty{8240.4}{N}} = \qty{14.05}{m} \approx \qty{14}{m} . $$

Units: a joule per newton is a metre.

Check: in symbols, $d = v_1^2 / (2 \mu_k g)$, which is the braking distance $v^2/(2a)$ of S14 with $a = \mu_k g$ (@eq:frc-braking), and the mass cancels. A heavier car with the same tyres skids as far, but it gives more thermal energy, in step with its mass.
:::

::: figure fig:cen-ex-car {fig=s15-04-ex-car width=1}
The car of @ex:cen-car. (a) With locked wheels it skids \qty{14.05}{m} to rest, and its tyres leave marks on the road. The solid arrow is the kinetic friction of the road on the tyres. (b) The energy bars: all of the kinetic energy before becomes thermal energy of the tyres and the road.
:::

## Joule's paddle wheel

In the 1840s James Prescott Joule asked whether a given amount of work always gives the same warming. He tested it with water, in the experiment below.

::: experiment xp:cen-joule (Joule's paddle wheel)
Joule put about \qty{6}{kg} of water in a copper can, with a brass paddle wheel inside it, @fig:cen-joule. Fixed vanes on the wall of the can stopped the water from turning with the wheel, so the paddles churned it. Two lead weights of about \qty{13.2}{kg} each hung from cords. Each cord ran over a pulley and wound round a drum on the axle of the wheel. As the weights fell about \qty{1.60}{m}, they turned the wheel. Joule then wound them up and let them fall again, twenty times in one trial. A sensitive thermometer read the warming of the water, about \qty{0.31}{K} in each trial. He also corrected for small losses, such as the friction of the pulleys and the heat that came in from the room [@joule1850].
:::

The work of the falling weights is easy to find. In one fall the two weights give $2 \times \qty{13.2}{kg} \times \const{g} \times \qty{1.60}{m} = \qty{414}{J}$, so twenty falls give about \qty{8.3}{kJ}. Joule found that the same work always gave the same warming. In his final result, \qty{4157}{J} of work warmed each kilogram of water by one kelvin. The modern value is \qty{4186}{J}, only \qty{0.7}{\%} more. T1 follows one of his trials in his own numbers.

Take the system to be the weights, the Earth, the wheel, the can and the water. No force from outside does work on it, and little heat comes in. The weights fall slowly, so their kinetic energy stays small. So the gravitational potential energy of the weights and the Earth becomes thermal energy of the water, the wheel and the can. The paddles stir up swirls in the water, and the swirls die away into thermal energy, much as in friction.

::: figure fig:cen-joule {fig=s15-04-joule width=1}
Joule's apparatus, simplified from the description in his paper [@joule1850]. Each falling weight pulls a cord that runs over a pulley and winds round a drum on the axle. The axle turns the paddle wheel inside the can of water, drawn cut open to show the arms and the fixed vanes. The drawing is not to scale.
:::

## Conservation of energy

Joule's work and a great many later measurements lead to one law. When energy leaves one store, the same amount always turns up in others.

::: law law:cen-energy (Conservation of energy) {evidence=xp:cen-joule lean="none: an empirical law; the evidence is Joule's paddle wheel and every energy budget that has been measured with care"}
The **conservation of energy**: the total energy of an isolated system stays the same.
:::

A system is isolated when no force from outside does work on it and nothing outside heats or cools it. Inside it, energy can move from one store to another and from one part to another. Friction moves energy from $K$ to $E_\text{th}$, and a falling weight moves it from $U_g$ to $K$. The total never changes, and no exception to this law has ever been found [@feynman1963, Chapter 4].

Compare this law with @law:cen-mechanical: mechanical energy is conserved only when gravity and springs inside the system do all the work. Energy, on the other hand, is conserved in every isolated system. So when the mechanical energy of a system falls, look for the thermal energy that has grown. @sec:cen-energy-forms names the other stores, and the two ways in which energy moves between systems.

::: check chk:cen-friction
1. A book slides \qty{0.80}{m} across a table and stops. The kinetic friction on it is \qty{3.0}{N}. How much thermal energy appears, and where does it go?
2. In @ex:cen-sledge, how far would the sledge slide on snow with $\mu_k = 0.05$?
3. Why does the thermal energy of a braking car go mainly into the brakes when the wheels roll, but into the tyres and the road when they lock?
4. With only the box as the system, friction does negative work on it. With the box and the floor, no force from outside does work. Explain why both accounts are right.
5. While the box slides, is the mechanical energy of the box and the floor conserved? Is their energy conserved?
:::
