---
title: Braking distances
---

In S14 the Highway Code showed that a car at twice the speed needs about four times the braking distance (@sec:acc-stopping). The equations of motion gave the reason, the braking distance $v^2/(2a)$. Energy gives the same rule in one line. It also says what the brakes have to do: take away all the kinetic energy of the car.

## The work that stops a car

A driver brakes hard on a level road. The road pushes back on the tyres, and this braking force slows the car. Air drag is small at town speeds, so take the braking force as the net force on the car. Its size $F$ stays the same. The force points against the motion, so over the braking distance $d$ its work is $-F d$. The car starts at the speed $v$ and ends at rest, so its kinetic energy falls from $\frac{1}{2} m v^2$ to zero. The work-energy theorem, @eq:kpe-work-energy, gives
$$ -F d = 0 - \frac{1}{2} m v^2 , \qquad \text{so} \qquad d = \frac{m v^2}{2 F} . $$ {#eq:kpe-braking}

With $a = F/m$ this is the braking distance $v^2/(2a)$ of S14. Here the car moves as a whole, and the energy of its turning wheels is left out. The new form shows what the distance depends on. For the same braking force, the braking distance grows as the square of the speed. The same force needs the same road, the same tyres and the same brakes, with the wheels skidding in both cases or in neither. A heavier car with the same braking force needs a longer distance too, in step with its mass.

## Twice the speed, four times the distance

@eq:kpe-braking predicts each braking distance of the Highway Code from one row of the table.

::: example ex:kpe-hc-double (From 30 mph to 60 mph)
The Highway Code gives a braking distance of \qty{14}{m} at 30 mph (\qty{48}{km/h}) [@dft-highway-code]. Use @eq:kpe-braking to predict the braking distance at 60 mph (\qty{96}{km/h}). Compare the prediction with the \qty{55}{m} of the code.

Inputs: the braking distance at \qty{48}{km/h} is \qty{14}{m}; the second speed is \qty{96}{km/h}; the same car on the same road.

Estimate: S14 read about four times the distance from the table.

*The ratio.* For the same car and the same braking force, @eq:kpe-braking makes $d$ grow as $v^2$. The speed grows by $96/48 = 2$, so the braking distance grows by $2^2 = 4$.

*The distance.* At \qty{96}{km/h} the braking distance is
$$ d = 4 \times \qty{14}{m} = \qty{56}{m} . $$

Units: a ratio of two speeds has no unit, so the result is in metres.

Check: the code gives \qty{55}{m}, \qty{1}{m} less. The table rounds to whole metres, so \qty{14}{m} could stand for anything from \qty{13.5}{m} to \qty{14.5}{m}, and four times that runs from \qty{54}{m} to \qty{58}{m}.
:::

@fig:kpe-braking draws all six braking distances of the code with the curve that grows as $v^2$ through the point at \qty{48}{km/h}. Every point lies within \qty{1.3}{m} of the curve, a little below it. In the moving version a slider sets the speed of the car, and its braking distance and kinetic energy follow.

::: figure fig:kpe-braking {fig=s15-03-braking width=1 interactive=kpe-braking}
The braking distances of the Highway Code at six speeds (dots) [@dft-highway-code]. The curve grows as the square of the speed and passes through the point at \qty{48}{km/h}. Look at how the gap between two points grows from one speed to the next.
:::

## The braking force

The kinetic energy and the braking distance together give the braking force, which no table lists.

::: example ex:kpe-brake-force (The braking force on a car)
The car of @ex:kpe-car, \qty{1200}{kg}, brakes from \qty{48}{km/h} and stops in the \qty{14}{m} of the code, @fig:kpe-ex-brake. Find the braking force on it. Take a level road, a constant braking force and no air drag, and leave out the turning of the wheels.

Inputs: $m = \qty{1200}{kg}$; $v = \qty{48}{km/h}$; $d = \qty{14}{m}$.

Estimate: $v \approx \qty{13}{m/s}$, so $K \approx \frac{1}{2} \times \qty{1200}{kg} \times \qty{170}{m^2/s^2} \approx \qty{100}{kJ}$, and $F \approx \qty{100}{kJ} / \qty{14}{m} \approx \qty{7}{kN}$.

*The kinetic energy.* The speed is $v = \qty{48000}{m} / \qty{3600}{s} = \qty{13.333}{m/s}$, so
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.333}{m/s})^2 = \qty{106.7}{kJ} . $$

*The force.* The braking force takes all of this away over \qty{14}{m}, so by @eq:kpe-braking
$$ F = \frac{\frac{1}{2} m v^2}{d} = \frac{\qty{106.7}{kJ}}{\qty{14}{m}} = \qty{7.62}{kN} \approx \qty{7.6}{kN} . $$

Units: a joule per metre is a newton, so a kilojoule per metre is a kilonewton.

Check: the deceleration is $F/m = \qty{7.62}{kN} / \qty{1200}{kg} = \qty{6.35}{m/s^2}$, close to the \qty{6.52}{m/s^2} that S14 fitted to the whole table. The force is about two thirds of the weight of the car, \qty{11.8}{kN}.
:::

::: figure fig:kpe-ex-brake {fig=s15-03-ex-brake width=1}
The car of @ex:kpe-brake-force. (a) It brakes from \qty{48}{km/h} to rest over \qty{14}{m}: the solid arrow is the braking force of the road on the car. (b) The energy bar chart: the kinetic energy before, the negative net work, and no kinetic energy after.
:::

Where has the kinetic energy gone? The brake discs and the tyres grow hot. Chapter 4 follows the energy into them and gives that store its name.

::: check chk:kpe-braking
1. A car speeds up from \qty{40}{km/h} to \qty{60}{km/h}. On the same road, by what factor does its braking distance grow?
2. A car of \qty{1000}{kg} at \qty{20}{m/s} stops in \qty{40}{m}. Find its kinetic energy and the braking force on it.
3. Two cars at the same speed feel the same braking force. One has twice the mass of the other. Compare their braking distances.
4. The code gives \qty{24}{m} at 40 mph. Predict the braking distance at 20 mph, and compare it with the \qty{6}{m} of the table.
5. A cyclist and her bike, \qty{80}{kg} in all, brake from \qty{8.0}{m/s} with a braking force of \qty{400}{N}. Find the braking distance.
:::
