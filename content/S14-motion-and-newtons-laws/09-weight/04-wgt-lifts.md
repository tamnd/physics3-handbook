---
title: "Lifts, free fall and orbit"
---

Step into a lift on the ground floor and press the button for the top floor. As the lift starts, your legs feel a squeeze and you feel heavier for a moment. Near the top you feel lighter, and then normal again. Your mass does not change on the ride, and the pull of the Earth on you does not change. So what changes? A bathroom scale on the floor of the lift shows it, and the second law tells us what the scale reads.

## The lift in three stages

A person of mass $m$ stands on a bathroom scale on the floor of a lift, @fig:wgt-lift-stages. The lift starts at the ground floor and goes up in three stages. First it speeds up: the velocity points up and grows, so the acceleration points up. Then it moves at a steady speed, and the acceleration is zero. Last it slows to a stop: the velocity still points up but shrinks, so the acceleration points down (@sec:acc-changing-velocity).

Follow the five steps of @sec:snd-method, and take the person as the body. Two forces act on the person. The weight $F_g = mg$, the pull of the Earth, points down, and the normal force of the scale $F_N$ points up. The person moves with the lift, so the person has the acceleration $a$ of the lift. With the axis up, the net force is $F_N - mg$, and the second law, @eq:snd-second-law, gives $F_N - mg = ma$, so

$$ F_N = m(g + a). $$ {#eq:wgt-lift}

This rule holds while the person stands still on the scale and moves with the lift, and the scale is level. The axis points up, so $a$ is positive when the acceleration points up and negative when it points down. By the third law (@law:trd-third-law), the person pushes down on the scale with a force of the same size $F_N$. The scale reads this push, so the reading is the normal force, the apparent weight of @sec:wgt-scales.

::: figure fig:wgt-lift-stages {fig=s14-09-lift-stages width=1 interactive=wgt-lift}
A person on a bathroom scale in a lift that goes up, in three stages. Top: the lift with its velocity (open arrow) and its acceleration (thin arrow). Bottom: the forces on the person, to one scale. The lift (a) speeds up, (b) moves at a steady speed and (c) slows to a stop. Compare the arrow of the normal force with the arrow of the weight in each stage.
:::

Now read @eq:wgt-lift for each stage. While the lift speeds up, $a > 0$, and the scale reads more than $mg$. The net force must point up, so the scale pushes up harder than the Earth pulls down. At a steady speed, $a = 0$, and the scale reads $mg$, as on the floor at home (@law:inr-first-law). While the lift slows, $a < 0$, and the scale reads less than $mg$. The reading depends on the acceleration, not on the velocity. A lift that goes down has the same two kinds of stage in the other order. It starts with an acceleration down, so you feel lighter, and it stops with an acceleration up, so you feel heavier.

::: example ex:wgt-lift-60 (A scale in a lift)
A person of mass $m = \qty{60}{kg}$ stands on a bathroom scale in a lift that goes up. The lift speeds up at \qty{1.2}{m/s^2}, then moves at a steady speed, then slows at \qty{1.2}{m/s^2}. Take $g = \const{g}$. Find the reading of the scale in each stage, in newtons, and the reading of a scale marked in kilograms.

*Estimate.* With $g \approx \qty{10}{m/s^2}$, the weight is about \qty{600}{N}. The acceleration is about 12 percent of $g$, so the reading changes by about $\qty{60}{kg} \times \qty{1.2}{m/s^2} = \qty{72}{N}$ up or down.

*Speeding up*, $a = \qty{+1.2}{m/s^2}$. By @eq:wgt-lift,
$$ F_N = m(g + a) = \qty{60}{kg} \times (\qty{9.81}{m/s^2} + \qty{1.2}{m/s^2}) = \qty{660.6}{N}. $$

*Steady speed*, $a = 0$: $F_N = mg = \qty{588.6}{N}$.

*Slowing*, $a = \qty{-1.2}{m/s^2}$: $F_N = \qty{60}{kg} \times (\qty{9.81}{m/s^2} - \qty{1.2}{m/s^2}) = \qty{516.6}{N}$.

To two figures, the readings are \qty{660}{N}, \qty{590}{N} and \qty{520}{N}, and they differ from the weight by \qty{72}{N}, as the estimate said. A scale marked in kilograms shows $F_N / g$ (@sec:wgt-scales): \qty{67.3}{kg}, \qty{60.0}{kg} and \qty{52.7}{kg}.

Check: the unit of $m(g + a)$ is $\mathrm{kg\,m/s^2} = \mathrm{N}$. The reading is larger than the weight when the acceleration points up, as the net force must point up.
:::

## A whole ride

@fig:wgt-lift-ride follows the lift of @ex:wgt-lift-60 for a whole ride. The lift goes up, waits with its doors open, and comes down again. Each stage of speeding up or slowing lasts \qty{1.5}{s}, so the steady speed is $\qty{1.2}{m/s^2} \times \qty{1.5}{s} = \qty{1.8}{m/s}$. The graph of the reading is a set of flat steps, one for each stage. It shows the weight, \qty{588.6}{N}, whenever the velocity graph is flat, whether the lift rests or moves. It is above the weight wherever the velocity graph slopes up, and below it wherever the graph slopes down. On the way down, the step below the weight comes first and the step above it comes last. A real lift changes its acceleration smoothly, so the steps of a real record have rounded edges, as the lab of @sec:wgt-lift-lab shows.

::: figure fig:wgt-lift-ride {fig=s14-09-lift-ride width=1}
A ride up and down in the lift of @ex:wgt-lift-60 (made-up values). (a) The velocity of the lift, positive up, against the time. (b) The reading of the scale under a person of \qty{60}{kg}, with the weight as a dashed line. Compare the slope of graph (a) with the step of graph (b) at each time.
:::

## When the reading is zero

The faster a lift speeds up downward, the less the scale reads. Is there an acceleration at which the scale reads nothing at all?

::: example ex:wgt-zero (The acceleration that makes the reading zero)
For which acceleration of the lift does the scale under the person of @ex:wgt-lift-60 read zero? Does the answer depend on the mass?

*Estimate.* The reading fell by \qty{72}{N} for each \qty{1.2}{m/s^2} downward. The weight is about \qty{600}{N}, about eight times \qty{72}{N}, so the acceleration is about $8 \times \qty{1.2}{m/s^2} \approx \qty{10}{m/s^2}$ downward.

*Result.* Set $F_N = 0$ in @eq:wgt-lift: $m(g + a) = 0$. The mass is not zero, so $g + a = 0$, and
$$ a = -g = \qty{-9.81}{m/s^2}. $$
The minus sign says that the acceleration points down. The mass cancels, so the answer is the same for every person, and for a bag of shopping on the scale too.

Check: $a$ has the unit of $g$, $\mathrm{m/s^2}$, and an acceleration of $g$ downward is the acceleration of free fall (@sec:ffa-g).
:::

## A cable that breaks

The acceleration of @ex:wgt-zero is the acceleration of free fall. Suppose the cable of the lift breaks, and the air and the rails do not slow the lift. Then the lift, the scale and the person all fall with the acceleration $g$, downward, because all bodies fall alike (@sec:ffa-galileo). The scale falls as fast as the feet above it, so it does not press on them, and it reads zero, @fig:wgt-free-fall. The only force on the person is the weight, which is still $mg$ and gives the person the acceleration $g$.

::: figure fig:wgt-free-fall {fig=s14-09-free-fall width=1}
The lift of @ex:wgt-lift-60 (a) at rest and (b) after its cable breaks (a thought experiment). Left in each panel: the lift and its acceleration; right: the forces on the person, to one scale. Compare the weight in the two panels, and look for the normal force in (b).
:::

The person floats above the floor and feels no weight. A body is in a state of **weightlessness** when its apparent weight is zero. Then no surface or support pushes on it, and gravity is the only force on it. So a body is weightless when it is in free fall. Weightlessness does not mean that the weight is zero, since the weight is the cause of the fall.

A real lift does not fall freely: it hangs from steel ropes, and a safety brake grips its rails if it goes down too fast. You meet short moments of weightlessness at the top of a jump, on a trampoline, or on the drop of a fair ride.

## Astronauts in orbit

Astronauts in the International Space Station float in the cabin, and a scale under their feet reads zero. Many people think that there is no gravity up there. But the station is close to the Earth: it flies about \qty{420}{km} above the ground, while the Earth has a radius of more than \qty{6000}{km}.

::: example ex:wgt-iss (Gravity at the height of the space station)
The space station flies at the height $h = \qty{420}{km}$, and gravity gets weaker with the distance $r$ from the centre of the Earth. The field strength $g$ falls as $1/r^2$: at twice the distance it is four times smaller (M1, Chapter 11). Take the radius of the Earth $R = \const{R_E_mean}$ and $g = \const{g}$ at the ground. Find $g$ at the station and the weight there of an astronaut of \qty{60}{kg}.

*Estimate.* The distance from the centre grows by $420/6400$, about 7 percent. Its square grows by about 14 percent, and $1/1.14 \approx 0.88$, so $g$ is near $0.88 \times \qty{10}{m/s^2} \approx \qty{9}{m/s^2}$.

*Result.* The station is at the distance $R + h = \qty{6791}{km}$ from the centre. So
$$ g_\text{ISS} = g \left(\frac{R}{R + h}\right)^2 = \qty{9.81}{m/s^2} \times \left(\frac{\qty{6371}{km}}{\qty{6791}{km}}\right)^2 = \qty{9.81}{m/s^2} \times 0.880 = \qty{8.63}{m/s^2}. $$
The weight of the astronaut is $\qty{60}{kg} \times \qty{8.63}{m/s^2} = \qty{518}{N}$, against \qty{588.6}{N} on the ground.

Gravity at the station is 88 percent of its value on the ground, as the estimate said.

Check: the ratio $R/(R + h)$ has no unit, so $g_\text{ISS}$ has the unit of $g$. It is a little less than $g$, as a height small beside $R$ must give.
:::

So the weight of an astronaut is far from zero. Why does she float? The station, the astronauts and everything in the cabin fall toward the Earth together, with the same acceleration $g_\text{ISS}$. They also move sideways at about \qty{7.7}{km/s}. They go once around the Earth in about 93 minutes (M1, Chapter 12, from the orbit data of [@celestrak2026]). While they fall, the round Earth curves away beneath them, so they fall around the Earth and never come closer to the ground, @fig:wgt-orbit. The scale falls with the astronaut, so it reads zero, as in the falling lift. The astronaut is weightless because she is in free fall, not because gravity is missing.

::: figure fig:wgt-orbit {fig=s14-09-orbit width=1}
Falling around the Earth. (a) A ball thrown sideways from the top of a tall tower, faster and faster (not to scale). Each path curves down, but at one speed the ground curves away as fast as the ball falls. (b) The space station in orbit (not to scale): the station and the astronaut fall toward the centre of the Earth together. Compare the path of the fastest ball in (a) with the orbit in (b).
:::

Since a scale reads zero in orbit, astronauts cannot weigh themselves. They measure their mass with the second law instead, by a known pull and the acceleration that it gives, @sec:snd-mass. Why is the path of the station a circle, and how fast must a body move to stay on it? These are questions of circular motion and gravitation. Volume S17, Oscillations, Circular Motion and Gravitation, answers them, and so do Chapters 11 and 12 of M1.

::: check chk:wgt-lifts
1. A lift goes down and slows to a stop at the ground floor. Does the scale under a passenger read more or less than the weight? Give the direction of the acceleration.
2. Find the reading of the scale under the person of @ex:wgt-lift-60 when the lift goes down and speeds up at \qty{1.2}{m/s^2}.
3. A lift moves up at a steady \qty{3}{m/s}. A classmate says the scale must read more than the weight, because the lift moves up. What does @eq:wgt-lift say?
4. In a falling lift, is the weight of the person zero? What is the normal force of the scale?
5. Gravity at the space station is 88 percent of its value on the ground. Why does a scale on the station read zero?
:::
