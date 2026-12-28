---
title: Falls
---

A fall is a crash in which gravity is the engine. The body gains speed on the way down, and the ground must take that speed away. As with a car and a head, the height sets the speed, and the distance of the stop sets the force. This section finds the force on the legs in a jump down from a wall, and on a phone that slips from a hand.

## The speed at the ground

A body that falls a height $h$ from rest reaches the ground at $v = \sqrt{2gh}$, as in @ex:fall-speed of M1. @tbl:saf-fall-speeds gives the speed for a few falls of everyday life. A fall from a first-floor window, $\qty{3}{m}$ up, ends at the speed of a car at $\qty{28}{km/h}$. A fall from standing onto the head is the drop of the helmet test of @sec:saf-helmets.

| Fall | Height (m) | Speed at the ground (m/s) | The same speed (km/h) |
| --- | --- | --- | --- |
| From a chair | 0.5 | 3.13 | 11.3 |
| From a table | 1.0 | 4.43 | 15.9 |
| From standing, onto the head | 1.5 | 5.42 | 19.5 |
| From a first-floor window | 3.0 | 7.67 | 27.6 |
| From a second-floor window | 6.0 | 10.85 | 39.1 |
: The speed at the ground after a fall from rest, from $v = \sqrt{2gh}$ with $g = \const{g_n}$ and no air. {#tbl:saf-fall-speeds}

The air hardly matters at these heights. A person who falls spread out has a terminal speed of about $\qty{50}{m/s}$. For a fall of $\qty{6}{m}$, quadratic drag lowers the speed at the ground by about $1\,\%$. The speed grows only as the square root of the height. Four times the height gives twice the speed and four times the energy.

## Landing on your feet

Jump down from a wall, and the feet touch the ground while the body still moves. The knees and the ankles bend, and the centre of mass drops a further distance $s$ before it stops. The floor pushes up on the feet all through this stop.

::: derivation der:saf-landing (The mean force of a landing)
Let the centre of mass fall a height $h$ before the feet touch, and then a distance $s$ while the legs bend, to rest. The floor does no work on the feet, since the feet do not move. But, as in @der:jmp-push-work, the integral of the external forces along the path of the centre of mass is the change of its kinetic energy. The body starts at rest and ends at rest, so that change is zero. Gravity acts over $h + s$, and the floor force acts over $s$. Let $\bar F$ be the mean of the floor force over $s$. Then
$$ mg\,(h + s) - \bar F s = 0 , \qquad \bar F = mg\left(1 + \frac{h}{s}\right) . $$ {#eq:saf-landing}
:::

This is @eq:jmp-push-height of @sec:jmp-standing-jump solved for the force. A landing is a jump run backwards. The push of a jump gives the body its speed over the push distance, and the landing takes it away over the stop. The force depends on the ratio $h/s$, not on $h$ and $s$ one at a time. A fall twice as high needs a stop twice as long for the same force.

::: example ex:saf-jump (Stiff legs and bent knees)
A person of $\qty{70}{kg}$ jumps down from a wall, and the centre of mass falls $\qty{1.0}{m}$ before the feet touch. With stiff legs the centre of mass stops in about $\qty{0.10}{m}$. With bent knees it stops in about $\qty{0.40}{m}$. Find the mean force on the legs and the time of the stop, for a constant force.

*Estimate.* @eq:saf-landing gives $1 + 1/0.1 = 11$ times the weight for stiff legs, and $1 + 1/0.4 = 3.5$ times for bent knees. The weight is about $\qty{700}{N}$, so the forces are near $\qty{7.7}{kN}$ and $\qty{2.5}{kN}$.

*Solution.* The weight is $mg = \qty{70}{kg} \times \const{g_n} = \qty{686}{N}$. With stiff legs, $\bar F = 11 \times \qty{686}{N} = \qty{7.55}{kN}$. With bent knees, $\bar F = 3.5 \times \qty{686}{N} = \qty{2.40}{kN}$. The feet touch at $v = \sqrt{2 \times \const{g_n} \times \qty{1.0}{m}} = \qty{4.43}{m/s}$. A constant force stops the body at a steady rate, so the mean speed in the stop is $v/2$ and the stop lasts $T = 2s/v$. That is $0.20/4.43 = \qty{45}{ms}$ for stiff legs and $0.80/4.43 = \qty{181}{ms}$ for bent knees.

*Check.* The impulse of the floor, less the weight, is $(\bar F - mg)\,T = mg\,(h/s)(2s/v) = 2mgh/v = mv$. That is the momentum at the touch, $\qty{70}{kg} \times \qty{4.43}{m/s} = \qty{310}{N s}$, for both stops, as it must be.
:::

@fig:saf-landing shows the two stops of @ex:saf-jump against time. The bent knees make the stop four times as long and cut the force three times. The force does not fall by four times, because the weight is still there during the stop. The floor must hold the body up as well as slow it down.

::: figure fig:saf-landing {fig=b1-12-landing width=0.87}
The force of the floor on the feet, in units of the weight, against the time from the touch, for the jump of @ex:saf-jump. The force is taken as constant in each stop, a model and not a measurement. With stiff legs the body stops in $\qty{0.10}{m}$, at 11 times its weight for $\qty{45}{ms}$. With bent knees it stops in $\qty{0.40}{m}$, at 3.5 times its weight for $\qty{181}{ms}$. The dashed line is the weight. The shaded areas above it are equal: each is the momentum at the touch divided by the weight.
:::

A real force is not constant, and the mean over the distance hides the peak. If the legs pushed back as a spring, as in @sec:jmp-legs-as-springs, the force would grow from zero at the touch. Its mean over the distance would be half its peak, so the peak would be twice the mean, 22 times the weight for stiff legs. Muscles that bend the knees under control can hold the force nearly steady, as the foam of a liner does. They take the energy as work. A body that lands well gives back little of it. Parachutists learn to land with the feet together, bend the knees and roll onto the side. The roll spreads the stop over a longer path and over more of the body.

## The safe height

Turn @eq:saf-landing round. Let $n = \bar F/(mg)$ be the largest mean force, in units of the weight, that the legs can take. Then the highest safe fall is
$$ h = s\,(n - 1) . $$
The number $n$ is not a constant of the body. It depends on the bones, the training and the way the body meets the ground. But the rule shows what can be changed. For any $n$, a stop four times as long allows a fall four times as high. Suppose, as an assumption for this example, that $n = 5$. Then a landing with stiff legs, $s = \qty{0.10}{m}$, is safe up to $\qty{0.4}{m}$. With bent knees, $s = \qty{0.40}{m}$, it is safe up to $\qty{1.6}{m}$. Soft ground adds its own give to $s$, which is why gymnasts land on mats and long jumpers in sand.

A fall onto the head has no knees to help. For the ground under swings and climbing frames, the European standard EN 1177 drops a headform onto the surface from rising heights [@en1177]. The critical fall height of a surface is the highest drop with the HIC of @def:saf-hic below 1000 and the peak below 200 $g$. A thick layer of bark or sand gives the head the centimetres that a helmet would give.

## A phone on the floor

::: estimate est:saf-phone (A phone on concrete and on a carpet)
A phone of $\qty{0.20}{kg}$ slips from a hand $\qty{1.2}{m}$ above the floor and lands flat. It reaches the floor at $\sqrt{2 \times \const{g_n} \times \qty{1.2}{m}} = \qty{4.85}{m/s}$, with a momentum of $\qty{0.97}{N s}$. On concrete the case and the floor give about $\qty{1}{mm}$ in all. On a thick carpet the stop is about $\qty{10}{mm}$.

- On concrete, @eq:saf-landing gives $\bar F = mg(1 + 1200) = \qty{1.96}{N} \times 1201 = \qty{2.4}{kN}$, about 1200 times the weight of the phone. The stop lasts $2s/v = \qty{0.41}{ms}$.
- On the carpet, $\bar F = \qty{1.96}{N} \times 121 = \qty{237}{N}$, about 120 times the weight. The stop lasts $\qty{4.1}{ms}$.

The carpet hardly changes the impulse, which is close to the momentum of the phone in both cases. It spreads the impulse over ten times the time, and the force falls about ten times.
:::

@fig:saf-phone shows the two stops. If the phone lands on a corner, a force of this size acts on a small patch. That is what cracks the glass of a screen. A case with raised corners adds a millimetre or two of crush, so it can halve the force. That is the crumple zone of @sec:saf-crumple-zones at the size of a phone.

::: figure fig:saf-phone {fig=b1-12-phone width=0.8}
The force on a phone of $\qty{0.20}{kg}$ that falls $\qty{1.2}{m}$, against the time from the touch, for a constant force in each stop. On concrete it stops in $\qty{1}{mm}$, at $\qty{2.4}{kN}$ for $\qty{0.41}{ms}$. On a carpet it stops in $\qty{10}{mm}$, at $\qty{237}{N}$ for $\qty{4.1}{ms}$. The two shaded areas are almost the same impulse, about $\qty{0.97}{N s}$.
:::

::: check chk:saf-falls
1. Find the speed at the ground after a fall of $\qty{2.0}{m}$ from rest, in m/s and in km/h.
2. A cat falls $\qty{1.5}{m}$ and its centre of mass stops in $\qty{15}{cm}$ after its paws touch. Find the mean force on its legs in units of its weight.
3. A person who lands with stiff legs from $\qty{0.5}{m}$ feels the same mean force as one who lands from a higher wall with bent knees. With stops of $\qty{0.10}{m}$ and $\qty{0.40}{m}$, how high is the higher wall?
:::
