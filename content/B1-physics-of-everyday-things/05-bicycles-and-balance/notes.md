---
title: Notes
---

## History

::: note {for=history}
**Rankine and the balance by steering.** How does a leaning bicycle come back up? In 1869, when bicycles were new, the engineer Rankine gave the answer. The steering moves the contact line to the side, and this sideways acceleration brings the bicycle upright. A rider who falls to the left steers to the left. In the same way, you balance a broom upright on the hand by moving the hand under it. Rankine also described the first move of a turn: to turn right, the rider first steers left [@kooijman2011]. This is the model of @sec:bik-balance-by-steering and the countersteering of @sec:bik-turning.

**The equations of the bicycle.** In 1899 Whipple and Carvallo each wrote the equations of a bicycle made of four rigid bodies. These are the back wheel, the frame with the rider, the fork with the handlebars, and the front wheel. Over the next century many authors wrote such equations, and many of the versions have errors. So in 2007 Meijaard, Papadopoulos, Ruina and Schwab checked the equations by independent methods. They also gave a benchmark bicycle with all its numbers, and others can test their own equations against it [@meijaard2007].

**Jones and his bicycles.** In 1970 the chemist David Jones built bicycles to find what keeps them up. One had a second front wheel that turned the other way, to cancel the spin of the first; he could still ride it. Others had different trails. He found that a rider can balance nearly any bicycle with the hands. But with negative trail, he could not ride with no hands [@jones1970; @meijaard2007].
:::

## Sources and further reading

- **Steering and countersteering.** Fajans explains countersteering, the self-steer of a leaning bicycle and riding with no hands. His tests are ones that a reader can do on a bicycle [@fajans2000]. The paper is short and needs only the mechanics of M1.
- **The equations of the bicycle.** Meijaard and his colleagues give the linear equations and the benchmark bicycle, with a review of the history [@meijaard2007]. The paper is long and uses the mechanics of rigid bodies at the level of a course after M1.
- **What keeps a bicycle up.** Kooijman and his colleagues describe a bicycle with no gyroscope and no trail. It still rides on its own [@kooijman2011]. Its supplement explains the balance by steering in words, and it is a good place to start. Jones's article is the classic first test of the ideas [@jones1970].
- **A book.** Wilson and Schmidt treat the physics of the bicycle and its rider, from the power to the steering [@wilson2020].

## Model limits

- **The fall.** @eq:bik-fall and @eq:bik-fall-time need a small lean and the mass at one point. The bicycle stands still with the handlebars held straight, and the tyres do not slide. Up to a lean of $30°$ the small angle costs less than one percent in the time to fall. A spread mass makes the fall a few percent slower.
- **Balance by steering.** @eq:bik-turn-radius and @eq:bik-steer-lean take the steering axis as vertical, the angles as small and the steer as slow. They leave out the trail, the spin of the wheels and the mass of the fork. @sec:bik-steering-geometry and @sec:bik-self-stability bring these in. The rule of the two tracks holds to a small part of $w$ for small steer angles.
- **The steady turn.** @eq:bik-lean needs a steady turn on flat ground, thin tyres and $R$ much larger than $h$. It gives the lean of the line to the combined centre of mass, not the lean of the frame. It leaves out the torques from the spin of the wheels. A wide tyre needs a little more lean.
- **Friction.** @eq:bik-lean-limit and @eq:bik-min-radius take one coefficient of static friction at both wheels, with no braking and no hard pedalling. The value $0.8$ is a model value for dry asphalt; wet, dirty or worn surfaces give less. A pedal or the frame may touch the road first.
- **The trail.** @eq:bik-trail and @eq:bik-normal-trail hold for a thin tyre with the bicycle upright and the wheel straight ahead. @eq:bik-steer-torque also needs the wheel straight ahead, and it leaves out the torque of the weight of the fork and the handlebars. The cancelling of the torques in a steady turn needs the friction shared between the wheels in proportion to their loads.
- **Self-stability.** @eq:bik-benchmark and @eq:bik-eigen hold for a small lean and steer at a constant speed. They need thin wheels that roll without slipping, rigid parts, a rigid rider and no hands on the handlebars. The weave and capsize speeds belong to the numbers of the benchmark bicycle; another bicycle has other speeds. Real tyres and a rider who moves change the range.
- **The gyroscope.** The torque $L\dot\phi$ takes the front wheel as a thin disc that spins at $v/r$. It leaves out the spin of the back wheel and the turn of the whole bicycle in a curve.
- **The power.** @eq:bik-power holds on flat ground in still air at a steady speed. It leaves out the friction in the chain and the bearings, a few percent of $P$. The values of $C_\mathrm{rr}$ and $C_\mathrm{D}A$ are model values; real ones depend on the tyres, the road, the rider and the clothes. A wind, a slope or a change of speed adds a term.
- **The brake.** @eq:bik-rear-load and @eq:bik-brake-limit need flat ground, a rigid bicycle, a rider who does not move and a steady deceleration. The front tyre must not slide, so $\mu_s$ must be larger than $b/h$. A rider who moves back on the saddle raises $b$ and lowers $h$, and can brake harder.
- **The lab.** @eq:bik-weave-rate takes one speed for the two peaks, but the bicycle slows between them. The first peak still holds a part of the other motions. The sample record is simulated with the benchmark bicycle, which carries a rigid rider, so its speeds are not those of a bicycle with no rider.

## Uses today

- **Frame design.** Makers of bicycles set the trail. They choose the head angle, the offset of the fork and the size of the wheel together. Road bicycles have a trail of some centimetres; bicycles for rough ground have a smaller head angle and a longer trail.
- **Training of riders.** Courses for riders of motorcycles teach countersteering on purpose. At high speed, a push on the bar is the fastest way to start a turn or to steer around an obstacle.
- **Cycle paths and tracks.** On a cycle path, the smallest radius of a bend comes from the design speed and a wet surface (@eq:bik-min-radius). Cycling tracks bank their bends so that riders at racing speed stand at right angles to the surface.
- **Testing the equations.** Engineers write programs for the motion of bicycles and motorcycles. They test them against the benchmark bicycle of Meijaard and his colleagues [@meijaard2007].

## Talk about it

1. A friend says that a bicycle stays up because its wheels are gyroscopes. What does the time to fall of @ex:bik-fall say about the speed of a correction? What does the model of @sec:bik-balance-by-steering use instead of the gyroscope?
2. Why is a bicycle hard to balance at a walking speed and easy at $\qty{20}{km/h}$? Use the steer that holds a lean, $\const{g}w\phi/v^2$.
3. Many riders say that they turn by leaning, not by steering. What do they do without knowing it, by @sec:bik-turning?
4. Look at the front fork of a bicycle near you. Is the axle ahead of the steering axis? Estimate the head angle and the offset, and the trail.
5. Some riders pay much more for a lighter bicycle. On a flat road at $\qty{25}{km/h}$, which part of @eq:bik-power does a lighter bicycle change, and by how much? On a long climb?

Show a friend: walk beside a bicycle and hold it only by the saddle. Lean it a little to one side while you walk, and ask your friend to watch the front wheel. The wheel turns into the lean, and the bicycle turns to that side. Then explain it with @eq:bik-steer-torque.

## Where it goes

A bicycle stays up because it steers its contacts back under the centre of mass. The rider does it on purpose, and at the right speeds the bicycle does it by itself through the trail, the spin of the front wheel and the place of its masses. The power and the brake of @sec:bik-power-and-braking come back later in this volume. In Chapter 12 the friction of @sec:bik-turning and the hardest stop set the stopping distance of a car or a motorbike on a dry and a wet road. The drag of a rider is the drag of M1, and the same $v^3$ law sets the power of a car at high speed. The eigenvalues of @eq:bik-eigen are the method that engineers use for any system that can swing, from a bridge in the wind to the control of an aircraft.
