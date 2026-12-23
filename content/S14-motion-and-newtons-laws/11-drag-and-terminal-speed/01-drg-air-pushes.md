---
title: Air pushes back
---

If you have held your hand out of the window of a moving car, you felt the air push it back. Turn the palm to face forward and the push grows; speed up and it grows much more. This section measures that push and builds a model of it, as Chapter 10 did for friction.

## The push of the air

Air is made of molecules that fill the space around a body. A moving body must push the air in front of it out of its way, and the air pushes back on the body (@sec:ffa-air). This force of the air on a body that moves through it is the **drag force**, $F_D$, or the drag for short. It points against the velocity of the body relative to the air.

The words "relative to the air" matter: on a still day, the drag on a car points backward along the road. A cyclist who rides into a head wind feels more drag than on a still day at the same speed. A feather in a gust can even feel a drag that pushes it forward. In this chapter the air is still, so the drag points against the velocity of the body.

The drag depends on the shape of the body and on the way it faces the air. @fig:drg-hand-window shows the hand in the window at one speed. Held flat, it slices through the air, and the drag is small. With the palm forward, it must push a large area of air aside, and the drag is much larger.

::: figure fig:drg-hand-window {fig=s14-11-hand-window width=0.9}
A hand held out of the window of a car that moves to the right, seen from the side, with the air streaming past it. (a) The hand flat. (b) The palm forward. Look at the length of the arrow of the drag of the air in each panel.
:::

## Drag grows with speed

How does the drag change when a car goes faster? Measurements in wind tunnels on cars, balls and cyclists give the answer. At twice the speed, the drag is about four times as large, and at three times the speed it is about nine times as large. So the drag grows with the square of the speed, and a rough picture shows why. At twice the speed, the body meets twice as much air in each second. It must also give each bit of air twice the push to get it out of the way.

For a body of everyday size that moves through air at more than about a metre per second, the drag follows the model

$$ F_D = b v^2 , $$ {#eq:drg-quadratic}

where $v$ is the speed of the body relative to the air. The number $b$ is the **drag factor** of the body. It depends on the size and the shape of the body, and on the air. Its unit is the kilogram per metre, because $\mathrm{kg/m} \times \mathrm{m^2/s^2} = \mathrm{kg\,m/s^2}$, the newton. The drag points against the velocity of the body relative to the air.

Like the rules of friction in @sec:frc-friction, @eq:drg-quadratic is a model with conditions, not an exact law [@ling2016, Section 6.4]. It holds well for a car, a ball, a cyclist, a skydiver and a raindrop of a millimetre or more. It fails for small and slow bodies, such as dust and the tiny drops of fog, and @sec:drg-raindrops shows how. @fig:drg-drag-speed draws the model for a car as a graph: a curve that starts flat and grows steeper and steeper.

::: figure fig:drg-drag-speed {fig=s14-11-drag-speed width=0.9}
The drag of the air on the car of @ex:drg-car against its speed, from $F_D = b v^2$. The two dots mark the speeds of the example. Look at how doubling the speed takes the drag four times higher.
:::

::: example ex:drg-car (The drag on a car)
A family car has the drag factor $b = \qty{0.40}{kg/m}$. It drives at $v = \qty{30}{m/s}$ (about \qty{110}{km/h}) on a still day. (a) Find the drag of the air on it. (b) Find the drag when the car drives twice as fast.

Inputs: $b = \qty{0.40}{kg/m}$, $v = \qty{30}{m/s}$. The air is still.

Estimate: the square of 30 is 900, and 0.4 times 900 is close to 400. So the drag is a few hundred newtons, about the weight of a child.

(a) By @eq:drg-quadratic,
$$ F_D = b v^2 = \qty{360}{N} . $$

(b) At $v = \qty{60}{m/s}$ the drag is
$$ F_D = b v^2 = \qty{1440}{N} , $$
four times as large, because $2^2 = 4$.

Units: $\mathrm{kg/m} \times \mathrm{m^2/s^2} = \mathrm{kg\,m/s^2}$, which is the newton.

Check: the result in (a) lies close to the estimate. At \qty{100}{km/h} the same model gives about \qty{310}{N}, close to the \qty{320}{N} of @ex:inr-car.
:::

The example explains a fact of the road. At a steady speed the engine must push the car forward as hard as the drag and the rolling resistance push it back (@ex:inr-car). At high speed the drag is most of this, so a car that drives fast uses much more fuel for each kilometre.

## Size and shape

Two bodies at the same speed can feel drags of different sizes. The drag factor grows with the area that the body shows to the air: a large lorry has a larger $b$ than a small car. It also depends on the shape. A smooth, rounded front and a long, tapered back let the air flow past with little push, and such a shape is called streamlined. A flat plate that faces the air has a much larger $b$ than a streamlined body of the same front area.

Why do racing cyclists crouch so low? A cyclist changes $b$ with her body, as @fig:drg-cyclist shows. Sitting upright, she shows a large area to the air, and her drag factor is about \qty{0.3}{kg/m}. Crouched low over the handlebars, she shows less area, and her drag factor falls to about \qty{0.2}{kg/m}. At \qty{10}{m/s} the drag then falls from about \qty{30}{N} to \qty{20}{N}. On a level road at this speed the drag is most of what holds her back, so a lower drag lets her ride faster.

::: figure fig:drg-cyclist {fig=s14-11-cyclist width=1}
A cyclist at the same speed in still air, with the drag of the air on her, to one scale. (a) Sitting upright. (b) Crouched low over the handlebars. Look at the area that she shows to the air, and at the length of the drag arrow.
:::

The drag factor also depends on the air. Thin air at the top of a mountain gives a smaller $b$ than the air at sea level, and water gives a much larger one. Volume M1 builds $b$ in its Chapter 4 from the area, the shape and the density of the air. In this volume you find $b$ from a measurement, as in the lab of @sec:drg-cases-lab.

::: check chk:drg-air-pushes
1. A ball flies to the left through still air. Which way does the drag on it point?
2. The speed of a car rises from \qty{20}{m/s} to \qty{60}{m/s}. By what factor does the drag on it grow?
3. A ball has $b = \qty{0.0020}{kg/m}$. Find the drag on it at \qty{20}{m/s}.
4. Name two ways in which a cyclist can make her drag factor smaller.
5. A cyclist rides at \qty{8}{m/s} into a head wind of \qty{2}{m/s}. At what speed relative to the air does she move?
:::
