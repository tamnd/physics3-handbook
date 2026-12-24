---
title: The roller coaster
---

Go back to the roller coaster of @fig:cen-opening. The chain does work on the cart up the first hill and then lets go. From the top on, only gravity does work on the cart, as long as friction and drag stay small. The normal force of the track does no work, as @sec:cen-mechanical-energy showed. So the mechanical energy of the cart and the Earth keeps the same value over the whole ride.

## Energy along the track

Put the level of zero at the ground, where the lowest points of the track are. Let the cart start from rest at A, the top of the first hill, \qty{40}{m} up. There all of its energy is gravitational potential energy. @fig:cen-coaster follows the bars over the ride.

::: figure fig:cen-coaster {fig=s15-04-coaster width=1 interactive=cen-coaster}
The roller coaster of @fig:cen-opening with four marked points, and the bars of the cart at each point, with no friction. A is the top of the first hill and B the bottom of the first drop. C is the top of the second hill, and D the top of the third. The dashed line is the mechanical energy $E$. Compare the total of the bars at each point with the line.
:::

At B, on the ground, the potential energy is zero, and all of the energy is kinetic. At C the cart is \qty{25}{m} up, so $U_g$ is $25/40$ of the total, and $K$ holds the other $15/40$. At D, \qty{18}{m} up, the cart moves faster than at C, since it is lower. The bar of $E_\text{th}$ stays empty at every point, because nothing rubs in this model. The total of the bars never changes.

In the moving version of @fig:cen-coaster, sliders set the heights of hills C and D and move the cart, and the bars and the speed follow it.

## The speed on the second hill

The bars give fractions of the energy. To get the speed on a hill, put the two heights into @eq:cen-conservation.

::: example ex:cen-coaster (The speed on the second hill)
A cart starts from rest at the top of the first hill, \qty{40}{m} above the ground, @fig:cen-ex-coaster. It runs free to the top of the second hill, \qty{25}{m} high. The cart and its riders have a mass of \qty{500}{kg}. Find the speed of the cart on the top of the second hill.

Inputs: $m = \qty{500}{kg}$; $h_1 = \qty{40}{m}$ and $h_2 = \qty{25}{m}$, the heights of the two tops; $v_1 = 0$; $g = \const{g}$.

The model leaves out friction in the wheels and drag. It also treats the cart as a point, and leaves out the energy of the turning wheels, which Chapter 11 adds.

Estimate: the cart drops \qty{15}{m} net. With $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 15 = 300$ in SI units, so $v$ is a little over \qty{17}{m/s}.

*The system and the moments.* The system is the cart and the Earth, with the level of zero at the ground. Moment 1 is on the top of the first hill, and moment 2 is on the top of the second.

*The energies.* At moment 1, $K_1 = 0$ and
$$ U_1 = m g h_1 = \qty{500}{kg} \times \const{g} \times \qty{40}{m} = \qty{196.2}{kJ} . $$
At moment 2,
$$ U_2 = m g h_2 = \qty{500}{kg} \times \const{g} \times \qty{25}{m} = \qty{122.625}{kJ} . $$
By @eq:cen-conservation, $K_2 = U_1 - U_2 = \qty{73.575}{kJ}$.

*The speed.* From $K_2 = \frac{1}{2} m v_2^2$,
$$ v_2 = \sqrt{\frac{2 K_2}{m}} = \sqrt{\frac{2 \times \qty{73575}{J}}{\qty{500}{kg}}} = \qty{17.155}{m/s} \approx \qty{17.2}{m/s} . $$

Units: a joule per kilogram is $\mathrm{m^2/s^2}$, and its square root is a speed in m/s.

Check: the mass cancels, so $v_2 = \sqrt{2 g (h_1 - h_2)}$. Two hills of the same height give $v_2 = 0$: the cart reaches the second top with no speed left. A cart that crosses the first top at \qty{2.0}{m/s} reaches the second at $\sqrt{(\qty{2.0}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m}} = \qty{17.27}{m/s}$. A slow start changes the result little.
:::

::: figure fig:cen-ex-coaster {fig=s15-04-ex-coaster width=1}
The cart of @ex:cen-coaster on the top of the first hill and on the top of the second. The level of zero is at the ground. The bars show its energies at the two tops, in kilojoules. The bar of $E_\text{th}$ stays empty in this model.
:::

A real cart loses a little energy to friction and drag on the way, so it reaches the second top a little slower. In a real ride the wheels warm up, and so does the air around the cart.

## No hill higher than the first

Can a later hill be higher than the first, as the Predict of the chapter asks? The cart starts from rest at A, so its energy is $m g h_1$, all of it potential. On a later hill of height $h$, the energy rule gives $K = m g (h_1 - h)$. A kinetic energy can never be negative, so the cart can reach a hill only if $h$ is not more than $h_1$. On a hill as high as the first, the cart arrives with zero speed.

A cart that meets a higher hill stops on the way up, at the height of its start. Then it rolls back. So with no friction, no later hill may be higher than the first, @fig:cen-later-hills. With friction, part of the energy becomes thermal energy, and the cart cannot even rise to its start height. So every later hill of a real coaster must be lower than the first, with a margin. That is why the hills of a ride get lower toward the end.

::: figure fig:cen-later-hills {fig=s15-04-later-hills width=1}
How high a cart can rise after it starts from rest on the first hill. (a) On a smooth track, the cart can rise to the dashed line at its start height, and no higher. It stops on the slope of a higher hill and rolls back. (b) On a real track, friction lowers the line from hill to hill, so each later hill must be lower.
:::

The rule is for a cart that starts at rest. Some coasters launch the cart at speed with a motor at the start. Then $K_1$ is not zero, and a later hill may be higher than the starting point.

This also answers the question of the chapter. The chain gives the cart all of its energy for the ride on the first hill. After that, gravity only moves the energy between $U_g$ and $K$, and friction slowly turns part of it into thermal energy. Nothing more needs to come in until the brakes take the rest.

## The loop

Many coasters have a loop. The cart moves fastest at the bottom of the loop, and slowest at the top. The energy rule needs only the height to give its speed at each point of the loop. Does any speed keep the cart on the track? No: at the top it must still move fast enough to follow the curve. So the start must be higher than the top of the loop, not level with it. S17 finds how much higher, from the forces on a body that moves in a circle.

::: check chk:cen-roller-coaster
1. A cart starts from rest on the top of a hill \qty{30}{m} high and runs down to the ground with no friction. Find its speed on the ground.
2. The same cart then climbs a hill \qty{20}{m} high. Find its speed on the top.
3. Can the cart of question 1 get over a hill \qty{32}{m} high? Give the reason with energy.
4. Why are the later hills of a real coaster lower than the first?
5. A cart twice as heavy runs on the same smooth track from rest at the same place. Compare its speed on the second hill with the speed of the first cart.
:::
