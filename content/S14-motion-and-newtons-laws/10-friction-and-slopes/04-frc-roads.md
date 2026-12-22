---
title: Friction on the road
---

Press the brake pedal of a car, and pads squeeze a disc on each wheel to slow the wheels. But the pads and the discs are parts of the car. The forces between them are internal, so they drop out of the sum of the forces on the car (@sec:trd-systems). Only a force from outside can slow the car. The air pushes on it a little, and the main force comes from the road, through four small patches of rubber. This section shows what this force is, how large it can be, and what the Highway Code takes it to be.

## A wheel that rolls

In a photograph of a moving bicycle, the spokes at the top of each wheel are blurred, and the spokes near the ground are sharp. Why would the same wheel be blurred at the top and sharp at the bottom? The top of the wheel moves fast, and the bottom hardly moves.

A point on the tyre has two motions at once, @fig:frc-rolling-wheel. The bicycle carries the whole wheel forward with its speed $v$. The wheel also turns about its axle, and the turning carries each point of the rim around a circle. When the wheel rolls without slipping, the bicycle moves forward by the distance around the rim in each turn. So the rim goes around the axle with the same speed $v$. At the top of the wheel the turning points forward, and the two motions add to $2v$. At the axle only the forward motion is left, $v$. At the bottom the turning points backward, and the two motions cancel.

::: figure fig:frc-rolling-wheel {fig=s14-10-rolling-wheel width=1}
A wheel that rolls to the right without slipping, and the velocities of three of its points. (a) The axle carries each point forward. (b) The turning carries each point of the rim around the axle with the same speed. (c) The two motions added: look at the point that touches the road.
:::

So the point of the tyre that touches the road is at rest at that moment. A moment later it lifts off, and the next point of the tyre rests on the road, so the tyre never slides over the road. The friction between a rolling tyre and the road is therefore static friction (@sec:frc-friction). It can take any size up to the limit $\mu_s F_N$ of @eq:frc-static, with no sliding at all.

A wheel that rolls freely on a level road still slows down a little. The tyre and the road bend where they touch, and they do not spring back fully. So the road pushes back a little on a rolling wheel. This rolling resistance is much smaller than the friction on a sliding tyre. With the friction in the axles, it slowed the coasting cart of @lab:inr-coasting-cart. On a soft carpet the wheels sink in and bend the carpet more, so the cart slowed faster there.

## Driving and braking

Which way does the road push on a tyre? That depends on what turns the wheel, the engine or the brakes.

On a driven wheel the engine turns the wheel, @fig:frc-wheel-friction (a). The bottom of the tyre pushes back on the road, as the foot of a walker does (@sec:trd-walking). With no friction, the tyre would spin and slide backward over the road. The road pushes the tyre forward instead, by the third law, and this forward friction speeds the car up. It is static friction, because the tyre does not slide.

On a braking wheel the brakes slow the turning, @fig:frc-wheel-friction (b). Now the bottom of the tyre would slide forward over the road. The static friction of the road on the tyre points backward, and this force slows the car. So friction points forward on one wheel and backward on the other, while the car moves forward in both cases. In each case friction points against the sliding that would happen without it, not against the motion of the car.

::: figure fig:frc-wheel-friction {fig=s14-10-wheel-friction width=1}
The friction of the road on a tyre while the car moves to the right. (a) The engine turns the wheel. (b) The brakes slow the wheel. Compare the direction of the friction with the direction of the motion.
:::

## Locked wheels and ABS

The friction on a braking tyre grows as the driver presses the pedal harder, but only up to the static limit. If the driver presses harder still, the brakes stop the turning of the wheels while the car still moves. The wheels are then locked, and the tyres slide over the road. The friction becomes kinetic friction, $\mu_k F_N$ by @eq:frc-kinetic. For rubber on dry concrete, $\mu_s$ is about 1.0 and $\mu_k$ about 0.7 [@ling2016, Table 6.1]. So a car with locked wheels slows less than a car whose wheels roll at the static limit.

Locked wheels bring a second danger, because the friction on a sliding tyre points against its sliding, whatever the direction of the front wheels. So the driver cannot steer, and the car slides on in a straight line. How can a car brake hard and still steer? An anti-lock braking system (ABS) senses a wheel that starts to lock. It eases the brake on that wheel for a moment and then brakes again, many times each second. The wheels keep rolling near the static limit, and the driver can still steer.

## The best braking on a level road

Take a car of mass $m$ that brakes on a level road, @fig:frc-braking-fbd. The car does not accelerate up or down, so the normal forces of the road on the four tyres add up to the weight: $F_N = mg$ in all. While a car brakes, the front tyres press harder and the rear tyres less, but the sum stays $mg$. Along the road, let $a$ be the size of the deceleration. In the best braking each tyre gives its static limit, so the friction of the road adds up to $\mu_s F_N = \mu_s m g$. The second law (@law:snd-second-law) gives $\mu_s m g = m a$. The mass cancels:
$$ a = \mu_s g. $$ {#eq:frc-braking}
With locked wheels, $\mu_k$ takes the place of $\mu_s$. The rule holds on a level road when each tyre has the same coefficient and the drag of the air is small beside the friction. The coefficient must also stay the same at each speed, as the model of @sec:frc-friction says. Then the deceleration stays the same all the way to rest, and the braking distance is $v^2/(2a)$ (@sec:acc-stopping). A heavy car and a light car with the same tyres on the same road stop in the same distance.

::: figure fig:frc-braking-fbd {fig=s14-10-braking-fbd width=1}
A car brakes on a level road at the best rate that the road allows. (a) The car moves to the right, and its acceleration points to the left. (b) The free-body diagram of the car, to scale for $a/g = 0.67$. Compare the friction of the road with the weight.
:::

## The coefficient behind the Highway Code

The Highway Code gives a braking distance for each speed (@sec:acc-stopping). With @eq:frc-braking, each distance turns into a coefficient of friction.

::: example ex:frc-highway-code (The coefficient of friction behind the Highway Code)
At 70 mph, \qty{31.29}{m/s}, the Highway Code gives a braking distance of $\Delta x = \qty{75}{m}$ [@dft-highway-code]. Take a level road and a deceleration that stays the same all the way to rest. Find the deceleration and the coefficient of friction that this distance needs.

*Estimate.* The speed is about \qty{30}{m/s}, so $v^2$ is about \qty{900}{m^2/s^2}. Then $a \approx \qty{900}{m^2/s^2} / \qty{150}{m} = \qty{6}{m/s^2}$, and the coefficient is about $6/10 = 0.6$.

*Result.* The braking distance is $\Delta x = v^2/(2a)$, so
$$ a = \frac{v^2}{2\,\Delta x} = \frac{(\qty{31.29}{m/s})^2}{2 \times \qty{75}{m}} = \qty{6.527}{m/s^2}. $$
By @eq:frc-braking, the coefficient is
$$ \frac{a}{g} = \frac{\qty{6.527}{m/s^2}}{\qty{9.81}{m/s^2}} = 0.6653. $$

To two figures, as the distance of \qty{75}{m}, the deceleration is \qty{6.5}{m/s^2} and the coefficient is 0.67, near the estimate.

Check: the unit of $v^2/\Delta x$ is $\mathrm{m^2/s^2}$ divided by $\mathrm{m}$, which is $\mathrm{m/s^2}$. The ratio $a/g$ has no unit, like every coefficient of friction.
:::

The fit of all six rows in @sec:acc-stopping gave one deceleration, \qty{6.52}{m/s^2}, for every speed. This gives $6.52/9.81 = 0.665$, the same coefficient. So the table of the code agrees with @eq:frc-braking and one coefficient at all speeds.

The coefficient of 0.67 is less than $\mu_s = 1.0$ for rubber on dry concrete, and a little less than $\mu_k = 0.7$. A modern car with ABS on a dry road can stop in less than \qty{75}{m} from 70 mph. The code calls its distances a general guide, and since tyres, roads and drivers differ, a guide for all of them takes the cautious side.

## Wet roads and ice

Water on the road lowers the friction between a tyre and the road. For rubber on wet concrete, Table 6.1 of @ling2016 gives 0.5 to 0.7 for $\mu_s$ and 0.3 to 0.5 for $\mu_k$. The braking distance $v^2/(2a)$ with $a = \mu_s g$ grows as the coefficient falls: half the coefficient gives twice the distance. @fig:frc-braking compares four cases at 70 mph. Each case starts with the thinking distance of the code, \qty{21}{m}, because the driver reacts in the same time on any road. With the middle of each wet range, the braking distances are:

| road and wheels | dry, rolling | dry, locked | wet, rolling | wet, locked |
| --- | --- | --- | --- | --- |
| coefficient | $\mu_s = 1.0$ | $\mu_k = 0.7$ | $\mu_s = 0.6$ | $\mu_k = 0.4$ |
| braking distance (m) | 49.9 | 71.3 | 83.2 | 124.8 |
| stopping distance (m) | 70.9 | 92.3 | 104.2 | 145.8 |

::: figure fig:frc-braking {fig=s14-10-braking width=1 interactive=frc-braking}
The stopping distance of a car at 70 mph in four cases, from @eq:frc-braking with the coefficients of rubber on concrete. Each bar is the thinking distance (grey) and the braking distance (shaded). The top bar is the stopping distance of the Highway Code. Compare the locked wheels with the rolling ones, and the wet road with the dry one.
:::

Locked wheels add more than \qty{20}{m} on the dry road and more than \qty{40}{m} on the wet road. Rule 227 of the Highway Code says that in wet weather, stopping distances will be at least double those on dry roads [@dft-highway-code-weather]. With the middle values of the table, the braking distance grows by a factor of about 1.7. With the low ends of the wet ranges, 0.5 and 0.3, it grows by 2.0 for rolling wheels and by 2.3 for locked wheels. The thinking distance stays the same, so the stopping distance grows by less, and here too the code takes the cautious side.

Ice is much worse: Rule 230 says that on icy roads, stopping distances can be ten times greater than on dry roads [@dft-highway-code-weather]. By @eq:frc-braking, a coefficient ten times smaller gives a braking distance ten times longer. Table 6.1 gives a hint of this size: 0.1 for shoes on ice, against 0.9 for shoes on wood.

::: check chk:frc-roads
1. A bicycle rolls at \qty{5.0}{m/s} without slipping. Find the speed of the top of its tyre, of its axle and of the point of the tyre that touches the road.
2. A cyclist pedals hard to speed up. Which way does the friction of the road on the rear tyre point? Which way does it point when she brakes with the rear brake?
3. Why does a car with locked wheels need a longer distance to stop than a car with ABS on the same road?
4. A car brakes on a level road with a deceleration of \qty{5.0}{m/s^2}. Find $a/g$. Does a car of twice the mass with the same tyres stop at the same rate?
5. Rain lowers the coefficient of a road from 0.8 to 0.4. What happens to the braking distance from the same speed? What happens to the thinking distance?
:::
