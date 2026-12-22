---
title: Walking, swimming and rockets
---

A walker, a swimmer and a rocket all start from rest and speed up. Each needs a forward force from another body, because no body can push on itself. This section finds that body each time. The answer is always the same. The walker, the swimmer or the rocket pushes something backward, and by the third law that thing pushes it forward (@law:trd-third-law).

## The push of the ground on a foot

When you walk, your back foot pushes on the ground, down and backward. By the third law, the ground pushes on your foot up and forward, with a force of the same size. @fig:trd-opening shows the two forces of this pair. Only the push of the ground acts on you. The push of your foot acts on the ground, and the ground is part of the Earth.

The push of the ground on the foot has two parts. The part at right angles to the ground is the up push of the surface; Chapter 9 names it the normal force. The part along the ground is friction (Chapter 10). Friction acts where two surfaces touch, and it opposes their sliding over each other. Your foot tries to slide backward over the ground. So the friction of the ground on your foot points forward, in the direction in which you walk, @fig:trd-walk-foot.

::: figure fig:trd-walk-foot {fig=s14-08-walk-foot width=1}
The push of the ground on a bare foot, in its two parts: the up push of the surface and the friction of the ground. Not to scale. (a) At the push-off, the foot would slide backward, so the friction points forward. (b) Soon after the landing, the foot would slide forward, so the friction points backward. Look at each dashed arrow: it shows the slide on smooth ice, and the friction points the other way.
:::

The partner of the forward friction is the friction of your foot on the ground, backward. It acts on the Earth. The Earth gets the same push as you, but its mass is about $10^{23}$ times larger, so its acceleration is too small to notice (@sec:trd-third-law).

On smooth ice the friction is small. The foot slides backward, as the dashed arrow in @fig:trd-walk-foot (a) shows, and you cannot get a large forward push. So it is hard to start walking on ice, and hard to stop.

## A force plate

How can you measure the push of the ground on a foot? You use a force plate: a flat plate in the floor with force sensors under it. When a foot stands on the plate, the sensors measure the push of the foot on the plate, in three directions. The third law then gives the push of the plate on the foot: the same size, the other direction. So a force plate measures the forces of the ground on a walker.

@fig:trd-walk-grf shows real data from a laboratory of walking [@fukuchi2018]. A man of mass \qty{74.3}{kg} walked barefoot along a walkway at \qty{1.21}{m/s}, his own comfortable speed. His left foot landed on a force plate. The foot stayed on the plate for \qty{0.673}{s}. The graphs show the up part and the forward part of the push of the plate on his foot, against the time from the landing. His weight is $m\const{g} = \qty{74.3}{kg} \times \const{g} = \qty{728.9}{N}$ (Chapter 9).

::: figure fig:trd-walk-grf {fig=s14-08-walk-grf width=1}
The push of the ground on the left foot of a walker of \qty{74.3}{kg}, measured with a force plate during one step [@fukuchi2018]. Top: the up part, with the weight of the walker as a dashed line. Bottom: the forward part. Look at the two shaded areas. The backward push comes first, when the foot lands, and the forward push comes last, when the foot pushes off. The dashed vertical line marks the landing of the right foot. The dot marks the instant of @ex:trd-walker.
:::

Read the up part first. It has two humps, of \qty{833.2}{N} at \qty{0.143}{s} and \qty{754.3}{N} at \qty{0.497}{s}, with a dip to \qty{562.1}{N} between them. For most of the step this is the only foot on the ground. Then, while the up push is larger than the weight, the net force on the walker points up, and his velocity changes upward. In the dip the net force points down. The body of a walker rises and falls a little at each step.

Now read the forward part. Soon after the landing it is negative, so the ground pushes the foot backward. Why? The foot lands in front of the body and tries to slide forward. The friction opposes this sliding, as always. At \qty{0.380}{s} the force turns forward, and the foot pushes off.

A force graph tells how the velocity changes. In @sec:snd-changing-force the area under the acceleration-time graph gave the change of velocity. The acceleration graph of a force has the same shape as the force graph, divided by the mass. The net force along the walkway is the sum of the pushes of the ground on both feet (the push of the air is small). So the push of each foot adds its own area. The areas in @fig:trd-walk-grf are \qty{-22.12}{N s} for the backward part and \qty{22.01}{N s} for the forward part. Divided by the mass, they give
$$ \Delta v_\text{back} = \frac{\qty{-22.12}{N s}}{\qty{74.3}{kg}} = \qty{-0.298}{m/s}, \qquad \Delta v_\text{forward} = \frac{\qty{22.01}{N s}}{\qty{74.3}{kg}} = \qty{0.296}{m/s}. $$
The foot first slows the walker down and then speeds him up again by almost the same amount. In steady walking each step does this, and the speed stays nearly the same.

::: example ex:trd-walker (The forward push of the ground on a walker)
At $t = \qty{0.500}{s}$ in @fig:trd-walk-grf, the right foot is still in the air, so the left foot is the only foot on the ground. The force plate gives the push of the ground on the left foot: \qty{84.6}{N} forward and \qty{749.3}{N} up. Find the acceleration of the walker at this instant.

*One body:* the walker, all of him, as one system (@sec:trd-systems). The forces of his parts on each other are internal, so they do not count. *His forces:* the weight, \qty{728.9}{N} down, and the push of the ground on his foot, with its two parts, @fig:trd-walk-fbd. Leave out the push of the air; at \qty{1.21}{m/s} it is small. The plate also measures a small sideways part, \qty{30.1}{N}; leave it out too, and look only along the walkway and up. *Axes:* forward is positive along the walkway, and up is positive.

Forward, the only force is the friction of the ground on the foot, so it is the net force:
$$ a_\text{forward} = \frac{F_\text{net}}{m} = \frac{\qty{84.6}{N}}{\qty{74.3}{kg}} = \qty{1.14}{m/s^2}. $$
Up, the net force is $\qty{749.3}{N} - \qty{728.9}{N} = \qty{20.4}{N}$, so $a_\text{up} = \qty{20.4}{N} / \qty{74.3}{kg} = \qty{0.27}{m/s^2}$.

At this instant the walker speeds up forward at \qty{1.14}{m/s^2}, and his velocity also changes upward a little. His arms and legs swing, so this is the acceleration of his body as a whole. The partners of the two forces of the ground are the pushes of his foot on the ground: \qty{84.6}{N} backward and \qty{749.3}{N} down. They act on the Earth, so they are not on his free-body diagram.

Check: the forward push is $\qty{84.6}{N} / \qty{728.9}{N} = 0.116$ times the weight, and the forward acceleration is $\qty{1.14}{m/s^2} / \const{g} = 0.116$ times $g$. The two ratios must be equal, because the weight is $m g$ and the forward force is $m a$.
:::

::: figure fig:trd-walk-fbd {fig=s14-08-walk-fbd width=1}
The walker of @ex:trd-walker at \qty{0.500}{s}, with the left foot on the force plate. (a) The walker. (b) His free-body diagram to scale, with the walker as a dot. It shows the weight, the up push of the ground and the friction of the ground, forward. Look at the up push and the weight: they have nearly the same length, so the net force points mostly forward.
:::

## Swimming

A swimmer pulls each hand backward through the water. The hand pushes the water backward, and by the third law the water pushes the hand forward, @fig:trd-swim-rocket. This push of the water moves the swimmer forward. The kick of the feet works in the same way. The push of the hand on the water acts on the water: you can see the water flow backward behind a swimmer.

The water also pushes back on the whole body of the swimmer as it moves: this is drag (Chapter 11). At a steady speed, the forward push of the water on the hands and the feet is, on average, as large as the drag. Then the net force on the swimmer is zero on average, and the speed stays the same (@law:inr-first-law).

## Rockets

A rocket burns its fuel and pushes the hot gas out of its nozzle, backward, at high speed. The gas pushes the rocket forward with a force of the same size, @fig:trd-swim-rocket. Engineers call this forward push of the gas on the rocket the thrust.

A rocket does not push on the air or on the ground. It pushes on its own gas. So a rocket works in empty space, where there is no air, and it works best there, because no drag acts on it. A jet engine of an aeroplane works in the same way: it pushes air and gas backward, and they push the engine forward.

::: figure fig:trd-swim-rocket {fig=s14-08-swim-rocket width=1}
Two more pairs of the third law. (a) The hand of a swimmer pushes the water backward, and the water pushes the hand forward. (b) A rocket pushes its gas backward, and the gas pushes the rocket forward. Look at each pair: the two arrows have the same length and act on two different bodies.
:::

::: check chk:trd-walking
1. When you start to walk, which force moves you forward? Name the body that exerts it, and its partner of the third law.
2. Why is it hard to start walking on smooth ice?
3. In @fig:trd-walk-grf, at which times is the up push of the ground larger than the weight of the walker? Take the left foot as the only foot on the ground. Which way does the net force on him point at these times?
4. A swimmer swims at a steady speed. Name the partner of the push of her hand on the water. Which two forces are equal on average?
5. A rocket fires its engine far from any planet, where there is no air. Explain why it speeds up.
:::
