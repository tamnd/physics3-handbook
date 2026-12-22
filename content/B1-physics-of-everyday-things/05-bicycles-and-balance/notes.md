---
title: Notes
---

## History

::: note {for=history}
**Rankine and the balance by steering.** In 1869, when bicycles were new, the engineer Rankine wrote that a moving bicycle that leans is brought upright mainly by the sideways acceleration of the contact line, which the steering gives. A rider who falls to the left steers to the left, as a broom upright on the hand is balanced by moving the hand under it. Rankine also described the first move of a turn: to turn right, the rider first steers left [@kooijman2011]. This is the model of @sec:bik-balance-by-steering and the countersteering of @sec:bik-turning.

**The equations of the bicycle.** In 1899 Whipple and Carvallo each wrote the equations of a bicycle made of four rigid bodies: the back wheel, the frame with the rider, the fork with the handlebars, and the front wheel. Over the next century many authors wrote such equations, and many of the versions have errors. In 2007 Meijaard, Papadopoulos, Ruina and Schwab checked the equations by independent methods and gave a benchmark bicycle with all its numbers, so that others can test their own equations against it [@meijaard2007].

**Jones and his bicycles.** In 1970 the chemist David Jones built bicycles to find what keeps them up. One had a second front wheel that turned the other way, to cancel the spin of the first; he could still ride it. Others had different trails. He found that a rider can balance nearly any bicycle with the hands, but he could not ride one with negative trail with no hands [@jones1970; @meijaard2007].
:::

## Sources and further reading

- **Steering and countersteering.** Fajans explains countersteering, the self-steer of a leaning bicycle and the riding with no hands, with simple tests that a reader can do on a bicycle [@fajans2000]. The paper is short and needs only the mechanics of M1.
- **The equations of the bicycle.** Meijaard and his colleagues give the linear equations of the bicycle, the benchmark bicycle and a review of the history [@meijaard2007]. The paper is long and uses the mechanics of rigid bodies at the level of a course after M1.
- **What keeps a bicycle up.** Kooijman and his colleagues describe the bicycle with no gyroscope and no trail that still rides on its own [@kooijman2011]. Its supplement explains the balance by steering in words, and it is a good place to start. Jones's article is the classic first test of the ideas [@jones1970].
- **A book.** Wilson and Schmidt treat the physics of the bicycle and its rider, from the power to the steering [@wilson2020].

## Model limits

- **The fall.** @eq:bik-fall and @eq:bik-fall-time need a small lean, the mass at one point, a still bicycle with the handlebars held straight and tyres that do not slide. Up to a lean of $30°$ the small angle costs less than one percent in the time to fall. A spread mass makes the fall a few percent slower.
- **Balance by steering.** @eq:bik-turn-radius and @eq:bik-steer-lean take the steering axis as vertical, the angles as small and the steer as slow. They leave out the trail, the spin of the wheels and the mass of the fork, which @sec:bik-steering-geometry and the second part of the chapter bring in. The rule of the two tracks holds to a small part of $w$ for small steer angles.
- **The steady turn.** @eq:bik-lean needs a steady turn on flat ground, thin tyres and $R$ much larger than $h$, and it gives the lean of the line to the combined centre of mass, not of the frame. It leaves out the torques from the spin of the wheels. A wide tyre needs a little more lean.
- **Friction.** @eq:bik-lean-limit and @eq:bik-min-radius take one coefficient of static friction at both wheels, with no braking and no hard pedalling. The value $0.8$ is a model value for dry asphalt; wet, dirty or worn surfaces give less. A pedal or the frame may touch the road first.
- **The trail.** @eq:bik-trail and @eq:bik-normal-trail hold for a thin tyre with the bicycle upright and the wheel straight ahead. @eq:bik-steer-torque also needs the wheel straight ahead, and it leaves out the torque of the weight of the fork and the handlebars. The cancelling of the torques in a steady turn needs the friction shared between the wheels in proportion to their loads.

## Uses today

- **Frame design.** Makers of bicycles choose the head angle, the offset of the fork and the size of the wheel together, to set the trail. Road bicycles have a trail of some centimetres; bicycles for rough ground have a smaller head angle and a longer trail.
- **Training of riders.** Courses for riders of motorcycles teach countersteering on purpose, because at high speed a push on the bar is the fastest way to start a turn or to steer around an obstacle.
- **Cycle paths and tracks.** The smallest radius of a bend follows from the design speed and the friction of a wet surface, as in @eq:bik-min-radius. Cycling tracks bank their bends so that riders at racing speed stand at right angles to the surface.
- **Testing the equations.** Engineers who write programs for the motion of bicycles and motorcycles test them against the benchmark bicycle of Meijaard and his colleagues [@meijaard2007].

## Talk about it

1. A friend says that a bicycle stays up because its wheels are gyroscopes. What does the time to fall of @ex:bik-fall say about the speed of a correction, and what does the model of @sec:bik-balance-by-steering use instead of the gyroscope?
2. Why is a bicycle hard to balance at a walking speed and easy at $\qty{20}{km/h}$? Use the steer that holds a lean, $\const{g}w\phi/v^2$.
3. Many riders say that they turn by leaning, not by steering. What do they do without knowing it, by @sec:bik-turning?
4. Look at the front fork of a bicycle near you. Is the axle ahead of the steering axis? Estimate the head angle and the offset, and the trail.

Show a friend: walk beside a bicycle and hold it only by the saddle. Lean it a little to one side while you walk, and ask your friend to watch the front wheel before you explain with @eq:bik-steer-torque. The wheel turns into the lean and the bicycle turns to that side.

## Where it goes

The second part of this chapter finds when a bicycle with no rider stays up on its own, what the spin of the front wheel and the trail add to this, and the bicycle that has neither. It also finds the power to ride at a speed and the hardest stop before the bicycle tips over the front wheel, and a lab pushes a bicycle with no rider at five speeds. The spin of the wheels uses the angular momentum and the precession of M1 chapter 9 (@eq:precession-rate). The friction of @sec:bik-turning comes back in chapter 12, in the stopping distance of a car or a motorbike on a dry and a wet road.
