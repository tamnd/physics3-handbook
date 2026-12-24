---
title: Kinetic energy
---

A moving body can do work on what it meets. A hammer drives a nail into wood, and a fast car crumples a barrier that a slow car only dents. So motion itself is a kind of store, and the work of a force fills it or empties it. This section gives that store a number, the kinetic energy. The formula comes from Newton's second law and an equation of motion from S14.

## Energy and kinetic energy

**Energy** is a store that the work of a force fills or empties. It is measured in joules, the unit of work, and it always belongs to a named body or system. Chapter 2 showed that the net work on a body can be positive, zero or negative. Positive net work speeds the body up, and negative net work slows it down. The store that changes is the energy of its motion.

The **kinetic energy** of a body of mass $m$ that moves at the speed $v$ is
$$ K = \frac{1}{2} m v^2 . $$ {#eq:kpe-kinetic}

The rule holds for a body that moves as a whole, without turning. A spinning wheel has energy in its turning as well, and Chapter 11 adds it. The speed is measured relative to the ground, as in S14. Kinetic energy depends on the speed only, not on the direction of motion, so it is a scalar. It is never negative, and it is zero for a body at rest. The unit checks: a kilogram times a speed squared is $\mathrm{kg\,m^2/s^2}$, which is a newton times a metre, a joule.

The speed enters squared, so the graph of $K$ against $v$ is a parabola, the curve $y = a x^2$ (math3:S15, Chapter 9). @fig:kpe-k-against-v draws it for a body of \qty{2.0}{kg}. At \qty{1}{m/s} its kinetic energy is \qty{1}{J}, at \qty{2}{m/s} it is \qty{4}{J}, and at \qty{3}{m/s} it is \qty{9}{J}. Twice the speed gives four times the kinetic energy, and three times the speed gives nine times.

::: figure fig:kpe-k-against-v {fig=s15-03-k-against-v width=0.9}
The kinetic energy of a body of \qty{2.0}{kg} against its speed. The dashed lines mark the speeds of \qty{1}{m/s}, \qty{2}{m/s} and \qty{3}{m/s}. Look at how much the energy grows from each mark to the next.
:::

## The work-energy theorem

Push a box along a smooth level floor with a steady force, @fig:kpe-work-energy. The weight and the normal force cancel, so the push is the net force, $F_\text{net}$. The box starts at the speed $v_0$, and after a distance $d$ it moves at the speed $v$. Newton's second law and an equation of motion from S14 link these four numbers.

::: figure fig:kpe-work-energy {fig=s15-03-work-energy width=1}
A box pushed along a smooth level floor by a steady net force. It moves at the speed $v_0$ at its first place, drawn dashed, and at $v$ after the distance $d$. Compare the two open arrows of the velocity.
:::

::: derivation der:kpe-work-energy (The net work changes the kinetic energy)
Take a body of mass $m > 0$ that moves along a straight line. The net force on it is constant and acts along the line. Let $F_\text{net}$ be its component along the motion, positive when it speeds the body up. Over the distance $d$ the speed changes from $v_0$ to $v$.

By Newton's second law (@sec:snd-law), the acceleration along the motion is constant:
$$ a = \frac{F_\text{net}}{m} . $$

For a constant acceleration on a straight line, @eq:acc-v2 gives, with the displacement $\Delta x = d$,
$$ v^2 = v_0^2 + 2 a d . $$

Put in the acceleration, and multiply both sides by $m/2$:
$$ \frac{1}{2} m v^2 = \frac{1}{2} m v_0^2 + F_\text{net}\, d . $$

The product $F_\text{net}\, d$ is the work of the net force, and by @eq:wrk-net it equals the net work $W_\text{net}$. So
$$ W_\text{net} = \frac{1}{2} m v^2 - \frac{1}{2} m v_0^2 = \Delta K . $$ {#eq:kpe-work-energy}
:::

@eq:kpe-work-energy is the **work-energy theorem**: the net work of all the forces on a body equals the change of its kinetic energy. Here $\Delta K$ is the final kinetic energy minus the first one. Positive net work raises the kinetic energy, and negative net work lowers it. A body with zero net work keeps its speed. Here the forces are constant and the motion is a straight line. The theorem holds for forces that change and for curved paths too, and M1 Chapter 6 shows why.

## Using the theorem

The first example finds the kinetic energy of a car. The second goes the other way and finds a speed from the work of gravity.

::: example ex:kpe-car (The kinetic energy of a car)
A car of \qty{1200}{kg} drives at \qty{50}{km/h} along a level road, @fig:kpe-ex-car. Find its kinetic energy.

Inputs: $m = \qty{1200}{kg}$; $v = \qty{50}{km/h}$.

Estimate: \qty{50}{km/h} is about \qty{14}{m/s}, so $K \approx \frac{1}{2} \times \qty{1000}{kg} \times (\qty{14}{m/s})^2 \approx \qty{100}{kJ}$.

*The speed in metres per second.* One kilometre per hour is \qty{1000}{m} in \qty{3600}{s}, so
$$ v = \frac{\qty{50000}{m}}{\qty{3600}{s}} = \qty{13.889}{m/s} . $$

*The energy.* By @eq:kpe-kinetic,
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.889}{m/s})^2 = \qty{115.74}{kJ} \approx \qty{116}{kJ} . $$

Units: a kilogram times $\mathrm{m^2/s^2}$ is a joule.

Check: the result is close to the estimate. A car at rest gives zero, and a car of twice the mass at the same speed gives twice the energy.
:::

::: figure fig:kpe-ex-car {fig=s15-03-ex-car width=0.6}
The car of @ex:kpe-car on a level road. The open arrow is its velocity.
:::

::: example ex:kpe-ball (The speed after a fall)
A ball of \qty{0.50}{kg} is let go from rest and falls \qty{2.0}{m}, @fig:kpe-ex-ball. Drag is too small to count. Find its speed at the bottom from the work of gravity.

Inputs: $m = \qty{0.50}{kg}$; $h = \qty{2.0}{m}$, the height of the fall; $v_0 = 0$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, gravity does about \qty{10}{J}, so $v^2 \approx 2 \times \qty{10}{J} / \qty{0.5}{kg} = \qty{40}{m^2/s^2}$ and $v \approx \qty{6}{m/s}$.

*The work.* The ball falls by $h$, so gravity does $+m g h$ on it (@eq:wrk-gravity). With no drag, the weight is the only force, so this is the net work:
$$ W_\text{net} = m g h = \qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J} . $$

*The speed.* The ball starts at rest, so by @eq:kpe-work-energy $\frac{1}{2} m v^2 = W_\text{net}$, and
$$ v = \sqrt{\frac{2 W_\text{net}}{m}} = \sqrt{\frac{2 \times \qty{9.81}{J}}{\qty{0.50}{kg}}} = \qty{6.2642}{m/s} \approx \qty{6.26}{m/s} . $$

Units: a joule per kilogram is $\mathrm{m^2/s^2}$, and its square root is a speed in m/s.

Check: put $W_\text{net} = m g h$ into the formula, and the mass cancels: $v = \sqrt{2 g h}$. That is the speed of a falling body from S14, @eq:ffa-fall-speed. A fall of zero height gives zero speed.
:::

::: figure fig:kpe-ex-ball {fig=s15-03-ex-ball width=0.6}
The ball of @ex:kpe-ball, let go from rest at its first place, drawn dashed, and \qty{2.0}{m} lower. The solid arrow is its weight, and the open arrow at the bottom is its velocity.
:::

This answers the question of the opening: the tennis ball reaches \qty{6.26}{m/s} after \qty{2.0}{m}, whatever its mass. It also answers the Predict. A fall of \qty{4.0}{m} doubles the work of gravity, so it doubles the kinetic energy. The speed then grows by $\sqrt{2}$, not by 2, since the speed is squared in $K$. The second ball lands at $\sqrt{2 \times \const{g} \times \qty{4.0}{m}} = \qty{8.86}{m/s}$, $\sqrt{2} \approx 1.41$ times as fast (math3:S15, Chapter 2).

## Twice the speed

The parabola of @fig:kpe-k-against-v has a cost for every driver. Each step up in speed costs more work than the step before.

::: example ex:kpe-double (From 50 to 100 km/h)
The car of @ex:kpe-car speeds up from \qty{50}{km/h} to \qty{100}{km/h} on a level road, @fig:kpe-ex-double. Find its kinetic energy at \qty{100}{km/h} and the net work on it.

Inputs: $m = \qty{1200}{kg}$; $v_0 = \qty{50}{km/h}$, with $K = \qty{115.74}{kJ}$ from @ex:kpe-car; $v = \qty{100}{km/h}$.

Estimate: the speed doubles, so the kinetic energy grows four times, to about $4 \times \qty{116}{kJ} \approx \qty{460}{kJ}$.

*The new energy.* Now $v = \qty{100000}{m} / \qty{3600}{s} = \qty{27.7778}{m/s}$, and
$$ K = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{27.7778}{m/s})^2 = \qty{462.96}{kJ} \approx \qty{463}{kJ} . $$

*The net work.* By @eq:kpe-work-energy,
$$ W_\text{net} = \Delta K = \qty{462.96}{kJ} - \qty{115.74}{kJ} = \qty{347.22}{kJ} \approx \qty{347}{kJ} . $$

Units: both energies are in kilojoules, so the work is too.

Check: $\qty{462.96}{kJ} / \qty{115.74}{kJ} = 4.000$, as the estimate says. The net work from 50 to \qty{100}{km/h} is three times the work from rest to \qty{50}{km/h}.
:::

::: figure fig:kpe-ex-double {fig=s15-03-ex-double width=0.6}
The energy bar chart of @ex:kpe-double. The bar of the kinetic energy at \qty{50}{km/h}, the bar of the net work, and the bar of the kinetic energy at \qty{100}{km/h}. Compare the first bar with the last.
:::

The same rule works in reverse when a car stops. The brakes must take away all the kinetic energy, four times as much at twice the speed, and @sec:kpe-braking follows that thought.

::: check chk:kpe-kinetic-energy
1. Find the kinetic energy of a runner of \qty{60}{kg} at \qty{5.0}{m/s}.
2. A trolley has \qty{20}{J} of kinetic energy. Its speed triples. Find its new kinetic energy.
3. Show that a kilogram times $\mathrm{m^2/s^2}$ is a joule.
4. The net work on a cart is $-\qty{15}{J}$. Does the cart speed up or slow down? By how much does its kinetic energy change?
5. A stone of \qty{0.20}{kg} falls \qty{5.0}{m} from rest with no drag. Use the work of gravity to find its speed at the bottom.
:::
