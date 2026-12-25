---
title: Force times velocity
---

An advert rates a car engine by its power, but on the road the driver feels a push and sees a speed. This section joins the two. It shows why the same engine pushes harder at a low speed, and why twice the power does not give twice the top speed.

## Power from a force and a speed

::: derivation der:pwr-fv (Power from a force and a speed)
A steady force $F$ pushes an object along its motion at a steady speed $v$. In a time $\Delta t$ the object moves a distance $d = v \Delta t$, and the force does the work $W = F d$, @eq:wrk-along. By @eq:pwr-power the power of the force is $P = W / \Delta t = F d / \Delta t$, and $d / \Delta t = v$.
:::

So the power of a force along the motion is
$$ P = F v . $$ {#eq:pwr-fv}
When the speed changes, $v$ is the speed at one moment, and $P$ is the power at that moment. When the force makes an angle $\theta$ with the velocity, only the part along the motion does work, as in @eq:wrk-angle:
$$ P = F v \cos\theta . $$ {#eq:pwr-angle}
A force at right angles to the motion has no power, for example the normal force on a car on a level road.

For an engine that gives a fixed power, @eq:pwr-fv says that the forward push is $F = P / v$. At a low speed the same power gives a large push. Why does a driver change to a low gear on a steep hill? A low gear lets the engine give its full power while the wheels turn slowly. The car then gets a large push at a low speed.

::: example ex:pwr-force (The push on a car)
The drive of a car gives a power of \qty{50}{kW} to the road while the car speeds up through \qty{25}{m/s}, @fig:pwr-force. Find the forward push of the road on the car. Compare it with the drag at that speed, with $b = \qty{0.40}{kg/m}$ as in @ex:drg-car.

Inputs: $P = \qty{50}{kW}$; $v = \qty{25}{m/s}$; $b = \qty{0.40}{kg/m}$.

Estimate: \qty{50}{kW} is 50 000 joules each second. At \qty{25}{m/s} that is 2000 joules for each metre, so the push is about 2000 newtons.

*The push.* From @eq:pwr-fv,
$$ F = \frac{P}{v} = \frac{\qty{50000}{W}}{\qty{25}{m/s}} = \qty{2000}{N} = \qty{2.0}{kN} . $$

*The drag.* By @eq:drg-quadratic,
$$ F_D = b v^2 = \qty{0.40}{kg/m} \times (\qty{25}{m/s})^2 = \qty{250}{N} . $$

Units: $\mathrm{W} / (\mathrm{m/s}) = \mathrm{J/m} = \mathrm{N}$.

Check: the push is 8 times the drag, so most of it speeds the car up. At \qty{5.0}{m/s} the same power gives $\qty{50000}{W} / \qty{5.0}{m/s} = \qty{10000}{N}$: five times the push at a fifth of the speed.
:::

::: figure fig:pwr-force {fig=s15-05-force width=0.75}
The car of @ex:pwr-force with only the forces along the road, drawn to scale. The forward push is much larger than the drag, so the car speeds up.
:::

## The top speed of a car

On a level road a car speeds up until the drag grows to equal the forward push. Then it moves at its top speed. Leave out the rolling resistance, and let $P$ be the power that reaches the wheels. At the top speed $F = F_D = b v^2$, @eq:drg-quadratic, so @eq:pwr-fv gives
$$ P = b v^3 , \qquad v = \left( \frac{P}{b} \right)^{1/3} . $$ {#eq:pwr-topspeed}
How fast does the top speed grow with the power? It grows only as the cube root of the power, @fig:pwr-topspeed. In the moving version of the figure you set the power, and the top speed follows.

::: figure fig:pwr-topspeed {fig=s15-05-topspeed width=1 interactive=pwr-topspeed}
(a) A car at its top speed on a level road: the forward push and the drag balance. (b) The power needed for each top speed, for the car of @ex:pwr-topspeed. Follow the curve: twice the power moves the top speed only a little to the right.
:::

::: example ex:pwr-topspeed (Twice the power)
A car has $b = \qty{0.40}{kg/m}$, as in @ex:drg-car, and its engine gives \qty{50}{kW} at the wheels. Find its top speed on a level road. Then find the top speed of a car of the same shape with twice the power.

Inputs: $b = \qty{0.40}{kg/m}$; $P = \qty{50}{kW}$, then $2P = \qty{100}{kW}$.

Estimate: $P / b = 125\,000$ in SI units, and $50^3 = 125\,000$, so the top speed is near \qty{50}{m/s}.

*The first car.* By @eq:pwr-topspeed,
$$ v = \left( \frac{\qty{50000}{W}}{\qty{0.40}{kg/m}} \right)^{1/3} = \qty{50.0}{m/s} , $$
which is \qty{180}{km/h}.

*Twice the power.*
$$ v = \left( \frac{\qty{100000}{W}}{\qty{0.40}{kg/m}} \right)^{1/3} = \qty{63.0}{m/s} , $$
about \qty{227}{km/h}. The ratio is $63.0 / 50.0 = 1.26$, which is $2^{1/3}$.

Units: $\mathrm{W} / (\mathrm{kg/m}) = \mathrm{m^3/s^3}$, whose cube root is $\mathrm{m/s}$.

Check: zero power gives zero top speed. To double the top speed, a car needs $2^3 = 8$ times the power.
:::

So the answer to the Predict of the opening is no. Twice the power gives only 26 percent more top speed, because the drag grows as $v^2$ and the power as $v^3$. With the same $b$, the engine of \qty{110}{kW} in the advert would give $(\qty{110000}{W} / \qty{0.40}{kg/m})^{1/3} = \qty{65.0}{m/s}$, about \qty{234}{km/h}. A real car with that engine is slower, since the drive and the rolling resistance take part of the power.

## The power of a rocket

The first stage of the Saturn V that launched Apollo 11 had five F-1 engines. Their thrusts, reduced to the air at sea level, add up to \qty{33.6}{MN} [@msfc1969, Table 5-1]. At liftoff the rocket stood on the pad, and the power of the thrust was zero. At \qty{135.2}{s} the report gives a speed of \qty{1979.0}{m/s} [@msfc1969, Table 4-2]. Take the thrust along the velocity. Then @eq:pwr-fv gives
$$ P = F v = \qty{33.6}{MN} \times \qty{1979.0}{m/s} = \qty{66.5}{GW} . $$
At that moment the centre engine stopped. The four outer engines gave \qty{26.9}{MN}, so the power fell to $\qty{26.9}{MN} \times \qty{1979.0}{m/s} = \qty{53.2}{GW}$. They stopped at \qty{161.6}{s}, at a speed of \qty{2764.1}{m/s}. Before that moment the power was $\qty{26.9}{MN} \times \qty{2764.1}{m/s} = \qty{74.4}{GW}$.

::: figure fig:pwr-saturn {fig=s15-05-saturn width=0.7}
The power of the thrust of the first stage of the Saturn V at the events in the flight report. Only the dots are data; the dashed lines mark the moments when engines stopped.
:::

@fig:pwr-saturn shows these values. The report gives the speed only at these events, so the figure has dots and no curve. How close are these values to the true power? Two cautions apply. The thrust grows as the air thins, so the true power high up was a little larger. The report also measures the speed from the centre of the Earth, which turns. From the ground the speed is less, and so is the power: the power of a force depends on where you measure the speed from.

Later chapters use the same idea for a turning shaft. The volume on electric circuits uses it for an electric current. Chapter 6 of M1 treats power at university level.

::: check chk:pwr-force-times-velocity
1. A horse pulls a cart along a road with a force of \qty{500}{N} at a steady \qty{2.0}{m/s}. Find the power of the pull.
2. A rope pulls a sled with \qty{100}{N} at $30^\circ$ above the direction of motion, at \qty{1.5}{m/s}. Find the power of the pull.
3. The drive of a car gives \qty{30}{kW}. Find the forward push at \qty{10}{m/s} and at \qty{30}{m/s}.
4. A car has $b = \qty{0.40}{kg/m}$. Find the power at the wheels for a top speed of \qty{40}{m/s} on a level road.
5. How many times the power does a car need for three times the top speed?
:::
