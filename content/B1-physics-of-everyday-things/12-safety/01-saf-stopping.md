---
title: Stopping distance
---

The safest crash is the one that never happens. A driver who sees danger ahead has two things to do: notice it, and brake. M1 worked out the distance that both take, for a car at $\qty{50}{km/h}$ (@ex:braking). This section puts in the numbers of real drivers and real roads. Then it asks a question that the stopping distance by itself hides: when a car does not stop in time, how fast does it hit?

## Two parts of a stop

A driver sees a child step into the road. For a time $t_\mathrm{r}$, the [reaction time]{.idx}, the car goes on at its speed $v$. In that time it covers the reaction distance $v t_\mathrm{r}$. Then the brakes work, and the car slows down at a deceleration $a$ until it stops. By @eq:const-a-speed of M1, it covers the braking distance $v^2/(2a)$.

How large can $a$ be? On a level road the friction of the road on the tyres is what slows the car. At best it is $\mu m g$, where $\mu$ is the coefficient of friction between tyre and road and $m$ is the mass of the car. So $a = \mu g$, and the mass cancels, as in @eq:braking-distance of M1. The stopping distance is
$$ d = v t_\mathrm{r} + \frac{v^2}{2\mu g} . $$ {#eq:saf-stopping}
The model takes a level road, one reaction time, and a deceleration that stays the same until the car stops. It also takes the best braking, when the wheels still roll. A wheel that locks slides, and a sliding tyre grips less and cannot steer. An anti-lock braking system (ABS) eases each brake when its wheel starts to lock, so the tyres stay near their best grip.

The two parts grow in different ways. The reaction distance grows in step with the speed. The braking distance grows as the square of the speed. At twice the speed the car brakes for twice as long, at twice the mean speed, so it needs four times the distance. At low speed the reaction distance is the larger part. At high speed the braking part takes over.

## The reaction time

A friend drops a ruler between your fingers without warning, and you catch it after it has fallen $\qty{20}{cm}$. A fall from rest through $h$ takes $\sqrt{2h/g}$, so your reaction time was $\qty{0.20}{s}$ (M1, @exr:ruler-drop). Can we put $t_\mathrm{r} = \qty{0.2}{s}$ into @eq:saf-stopping? No. In the ruler test you know what will happen and what to do, and your fingers are already in place. On the road you must first notice that something is wrong and see what it is. Then you must decide to brake and move your foot from one pedal to the other.

Studies of drivers measure the time from the moment a danger appears to the moment the foot touches the brake. Marc Green reviewed them in 2000 [@green2000]. A driver who fully expects the signal, as in a test on a track, brakes in 0.70 to $\qty{0.75}{s}$. A signal that is not expected but common, such as the brake lights of the car ahead, gives about $\qty{1.25}{s}$. A true surprise, such as a child who runs out from behind a parked van, gives about $\qty{1.5}{s}$. Expectation changes the time by a factor of about two. @fig:saf-reaction compares these times with the ruler, and gives the distance that a car at $\qty{50}{km/h}$ covers before its brakes start to work.

::: figure fig:saf-reaction {fig=b1-12-reaction width=0.9}
Reaction times, and the distance that a car at $\qty{50}{km/h}$ ($\qty{13.9}{m/s}$) covers in each before the brakes work. The ruler test is a time for the hand with the signal expected. The three road times are the times to brake from the review of @green2000. They are for a driver who expects the signal, for brake lights ahead and for a surprise.
:::

A ruler that took $\qty{1.5}{s}$ to fall would be $\tfrac12 g t^2 = \qty{11}{m}$ long. The road adds more than a second, and the muscles are not the reason. The extra time goes to noticing and deciding. In this chapter we take $t_\mathrm{r} = \qty{1.5}{s}$, the time for a surprise, because the danger that ends in a crash is the one that nobody expected.

## Dry and wet roads

The coefficient $\mu$ depends on the tyre, the road and the water on it. A standard text on vehicles gives average values from many tests [@wong2008]. On dry asphalt or concrete the best braking has $\mu$ from 0.8 to 0.9, and a locked wheel slides at 0.75. On wet asphalt the best braking has $\mu$ from 0.5 to 0.7, and a locked wheel 0.45 to 0.6. We take $\mu = 0.8$ for a dry road and $\mu = 0.5$ for a wet one, near the low ends of these ranges. Worn tyres and old asphalt grip less than the mean.

::: example ex:saf-fifty (A child in the road)
A car drives at $\qty{50}{km/h}$ down a street on a dry day. A child runs out from behind a parked van. Take $t_\mathrm{r} = \qty{1.5}{s}$ and $\mu = 0.8$. Find how far the car travels before it stops, and how far on a wet road, with $\mu = 0.5$.

*Estimate.* The speed is about $\qty{14}{m/s}$, so the car covers about $\qty{21}{m}$ before the brakes work. The deceleration is about $\qty{8}{m/s^2}$, so braking takes $14^2/16 \approx \qty{12}{m}$. The stop takes about $\qty{33}{m}$.

*Solution.* The speed is $\qty{50}{km/h} = \qty{13.89}{m/s}$. The reaction distance is $\qty{13.89}{m/s} \times \qty{1.5}{s} = \qty{20.8}{m}$. On the dry road the deceleration is $0.8 \times \const{g_n} = \qty{7.85}{m/s^2}$, so
$$ \frac{v^2}{2\mu g} = \frac{(\qty{13.89}{m/s})^2}{2 \times \qty{7.85}{m/s^2}} = \qty{12.3}{m} , $$
and @eq:saf-stopping gives $d = \qty{20.8}{m} + \qty{12.3}{m} = \qty{33.1}{m}$. On the wet road the deceleration is $\qty{4.90}{m/s^2}$, the braking distance is $\qty{19.7}{m}$, and $d = \qty{40.5}{m}$.

*Check.* The braking distance grows by $0.8/0.5 = 1.6$ on the wet road, as it should, and $12.3 \times 1.6 = 19.7$. The reaction distance does not change: water on the road does not slow the driver. More than half of the stop on the dry road happens before the brakes do anything.
:::

@fig:saf-road draws the two parts of the stop on one road, at three speeds, dry and wet. @fig:saf-stop-speed draws the stopping distance against the speed. At $\qty{30}{km/h}$ on a dry road the car stops in $\qty{16.9}{m}$, at $\qty{70}{km/h}$ in $\qty{53.3}{m}$. The speed grows 2.3 times, and the stop 3.2 times. On a wet road at $\qty{70}{km/h}$ the stop is $\qty{67.7}{m}$.

::: figure fig:saf-road {fig=b1-12-road width=1}
The stopping distance on one road, to scale, for a car at $\qty{30}{km/h}$, $\qty{50}{km/h}$ and $\qty{70}{km/h}$, from @eq:saf-stopping with $t_\mathrm{r} = \qty{1.5}{s}$. Each bar is the reaction distance (grey) and then the braking distance (shaded), for a dry road with $\mu = 0.8$ and a wet road with $\mu = 0.5$ [@wong2008].
:::

::: figure fig:saf-stop-speed {fig=b1-12-stop-speed width=0.9 interactive=saf-stopping}
The stopping distance against the speed, from @eq:saf-stopping with $t_\mathrm{r} = \qty{1.5}{s}$, on a dry road ($\mu = 0.8$) and a wet road ($\mu = 0.5$). The straight dashed line is the reaction distance by itself. The gap between it and each curve is the braking distance, which grows as the square of the speed.
:::

The Highway Code of Great Britain asks drivers to allow at least twice the dry stopping distance on wet roads [@dft-highway-code-weather]. Our model gives only 1.2 to 1.3 times, because the reaction part does not change. The code covers worse cases than ours: worn tyres, standing water, and drivers who brake late. A model gives the least distance that physics allows, not the distance to plan for.

## The speed that is left

Now go back to the guess of the opening. Two cars drive side by side, one at $v_1 = \qty{50}{km/h}$ and one at $v_2 = \qty{60}{km/h}$. A child steps out where the first car can stop a step short of the child, a distance $D$ ahead. Both drivers react in the same time and brake equally hard. How fast is the second car going when it reaches the child?

::: derivation der:saf-impact (The speed at the obstacle)
The obstacle stands at the stopping distance of the first car, $D = v_1 t_\mathrm{r} + v_1^2/(2a)$. While its driver reacts, the second car covers $v_2 t_\mathrm{r}$. It then brakes over the rest of the distance, $D - v_2 t_\mathrm{r}$, if this is positive. While it brakes, $v^2$ falls by $2a$ for each metre, by @eq:const-a-speed. So it reaches the obstacle with the speed $v_\mathrm{i}$, where
$$ v_\mathrm{i}^2 = v_2^2 - 2a\,(D - v_2 t_\mathrm{r}) . $$ {#eq:saf-impact}
If $v_\mathrm{i}^2$ comes out negative, the second car stops in time too.
:::

::: example ex:saf-sixty (Ten kilometres per hour more)
Take the dry road of @ex:saf-fifty, with $D = \qty{33.1}{m}$. Find the speed at which a car at $\qty{60}{km/h}$ hits the child.

*Estimate.* The faster car covers about $\qty{25}{m}$ before its driver brakes, so it has only about $\qty{8}{m}$ left to brake in. At $\qty{8}{m/s^2}$ that takes away about $2 \times 8 \times 8 = \qty{128}{m^2/s^2}$ from $v^2 \approx \qty{280}{m^2/s^2}$. About half of $v^2$ is left, so the speed is about $0.7 \times \qty{60}{km/h} \approx \qty{42}{km/h}$.

*Solution.* The speed is $v_2 = \qty{16.67}{m/s}$. While the driver reacts, the car covers $\qty{16.67}{m/s} \times \qty{1.5}{s} = \qty{25.0}{m}$, and $D - v_2 t_\mathrm{r} = \qty{8.1}{m}$ is left. @eq:saf-impact gives
$$ v_\mathrm{i}^2 = (\qty{16.67}{m/s})^2 - 2 \times \qty{7.85}{m/s^2} \times \qty{8.1}{m} = \qty{150}{m^2/s^2} , $$
so $v_\mathrm{i} = \qty{12.3}{m/s} = \qty{44}{km/h}$.

*Check.* A body that falls from rest reaches $\qty{12.3}{m/s}$ after $v^2/(2g) = \qty{7.7}{m}$, the height of two or three storeys. A speed $\qty{10}{km/h}$ higher at the start turns a stop in time into that blow. On the wet road, with $D = \qty{40.5}{m}$, the same car hits at $\qty{40}{km/h}$.
:::

@fig:saf-impact shows why so much of the speed is left. A braking car loses $v^2$ at a steady rate for each metre, not $v$. So the speed falls slowly at first and fast at the end. In the first $\qty{8}{m}$ of its braking the car at $\qty{60}{km/h}$ loses only $\qty{16}{km/h}$. The car at $\qty{50}{km/h}$ uses its last $\qty{8}{m}$ to lose its last $\qty{40}{km/h}$ or so. Where the slower car has stopped, the faster car still has almost three quarters of its speed. This is why towns set limits of $\qty{30}{km/h}$ or $\qty{50}{km/h}$ near schools, and why a few kilometres per hour over the limit matter.

::: figure fig:saf-impact {fig=b1-12-impact width=0.9}
The speed of two cars against the distance from the point where the drivers see the child, on a dry road with $t_\mathrm{r} = \qty{1.5}{s}$ and $\mu = 0.8$. The car at $\qty{50}{km/h}$ stops at $\qty{33.1}{m}$. The car at $\qty{60}{km/h}$ is still braking there, and hits at $\qty{44}{km/h}$.
:::

Nothing in @eq:saf-stopping depends on the mass. A motorbike at $\qty{50}{km/h}$ in the rain needs the same $\qty{40.5}{m}$ as the car, if its rider brakes as hard. Many riders brake less hard on a wet road, for fear that the wheels slide out. And a rider who hits has no crumple zone and no belt. @sec:saf-crumple-zones shows what they do for the people in a car, and @sec:saf-helmets what a helmet does for a rider.

::: check chk:saf-stopping
1. Find the stopping distance of a car at $\qty{30}{km/h}$ on a wet road, with $t_\mathrm{r} = \qty{1.5}{s}$ and $\mu = 0.5$.
2. A driver who expects a light to change brakes after $\qty{0.7}{s}$. By how much does this shorten the stop of @ex:saf-fifty on the dry road?
3. Use @eq:saf-impact to show that a car at $\qty{55}{km/h}$ hits the child of @ex:saf-sixty at about $\qty{31}{km/h}$.
:::
