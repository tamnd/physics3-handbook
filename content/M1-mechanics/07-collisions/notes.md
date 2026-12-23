---
title: Notes
---

## History

The first correct laws of the elastic collision came from Christiaan Huygens. He found them in the 1650s and printed a short summary in 1669, but his full treatise, *De motu corporum ex percussione*, appeared only in 1703, after his death [@blackwell1977]. His method is the one of @sec:centre-of-mass-frame. He starts from one case that symmetry settles: two equal bodies that meet with equal and opposite speeds bounce back with the same speeds. Then he puts the collision on a boat that moves along a canal at a steady speed. A man on the boat sees the symmetric collision, and a man on the bank sees a collision of a moving body with a body at rest. Both must see a possible collision. With boats of other speeds, Huygens gets every collision of equal bodies, and with more steps, of unequal bodies too. He also notes two rules that hold in each elastic collision. The relative speed is the same before and after it, and so is the sum of the masses times the squares of the speeds.

In the same years Wallis, Wren and Huygens sent their laws to the Royal Society (@sec:conservation-of-momentum, Chapter 5). Newton tested them with two balls on long strings, in the Scholium that follows his laws of motion [@newton1999, Scholium to the Laws]. He let one ball swing into the other from a known height and read the heights of the swings after the collision. He took care to correct for the drag of the air. For balls of tightly wound wool the relative speed after the collision was about 5/9 of the relative speed before, and for glass balls about 15/16. These ratios are coefficients of restitution of about 0.56 and 0.94. Newton found that the ratio for one pair of balls stayed about the same in his other trials, which is the model of @sec:restitution.

## Uses today

Sports rules set the coefficient of restitution of the ball. The rules of tennis fix the bounce height of a ball dropped from \qty{254}{cm} (@ex:tennis-ball-e). Golf limits the "spring-like effect" of the face of a club. The makers of other balls, such as squash balls and table tennis balls, test their bounce in the same way.

Crash engineers use the centre-of-mass frame. The energy that a crash must absorb is $\tfrac12 \mu v_\text{rel}^2$, and the change of velocity of each car, $\Delta v$, is the number that predicts the injuries in it. The tests against a rigid barrier at a fixed speed stand for the head-on collision of two equal cars (@ex:head-on-vs-wall).

Newton's cradle, the desk toy of @fig:newtons-cradle, shows the elastic collisions of @sec:collisions-in-1d. Pull one ball out and let it go, and one ball leaves at the other end. Let two balls go, and two balls leave. The conservation of momentum would also allow one ball to leave at twice the speed, but then the kinetic energy would be twice as large as at the start. When some balls leave with one common speed and the others stay at rest, only the same number of balls keeps both. The real toy is more subtle. The balls touch, so the push runs through the row as a wave. The result is close to that of separate collisions but not the same. The balls in the middle move a little, and after many swings the whole row swings together.

::: figure fig:newtons-cradle {fig=m1-07-newtons-cradle width=1}
Newton's cradle. (a) One ball swings in and one ball swings out at the other end. (b) Two balls in, two balls out. (c) What momentum would allow but energy forbids: one ball out at twice the speed. Its kinetic energy would be twice that of the two balls that came in.
:::

The reduced mass is everywhere in the physics of molecules and atoms. The vibration of a molecule of two atoms has the angular frequency $\sqrt{k/\mu}$ for the stiffness $k$ of its bond. So the same molecule with a heavier isotope vibrates more slowly, and its lines in the infrared move. The lines of deuterium in @exr:deuterium-line are another example.

## Where it goes

The scattering angle of @sec:collisions-in-2d is the main tool of nuclear and particle physics. The way the angles of the outgoing particles depend on the impact parameter tells the force between them, as the alpha particles of Geiger and Marsden showed. The path of a probe in a gravity assist (@sec:real-collisions) is a hyperbola, one of the orbits of Chapter 12. Chapter 9 adds the angular momentum, the second quantity that a collision with no external torque keeps; a ball that hits a bat off centre also starts to spin. Chapter 12 uses the reduced mass again. Two bodies that attract each other move like one body of mass $\mu$ about a fixed centre, and Kepler's third law gets the sum of the masses. Volume M3, on analytical mechanics, reduces the problem of two bodies in the same way with a Lagrangian. Volume T3, on kinetic theory, treats a gas as a large number of elastic collisions between molecules, and finds its pressure, its viscosity and its conduction of heat from them. In particle physics the energy that a collision can use is the energy in the centre-of-mass frame, which is the reason why colliders send two beams against each other.

## Other books

- Kleppner and Kolenkow treat collisions in the centre-of-mass frame, with the reduced mass and the scattering of particles [@kleppner2014].
- Morin has many hard problems on collisions, with full solutions [@morin2008, Chapter 5].
- French gives a careful account of collisions, with the experiments and the history [@french1971, Chapter 9].
- Feynman shows how the conservation of momentum and the symmetry of a collision in a moving frame give the results of Huygens [@feynman1963, Chapter 10].

## Talk about it

- People say that a heavy car "wins" a crash with a light one. What exactly does it win? Use the change of velocity of each car in your answer.
- A ball keeps the same fraction of its speed at each bounce. Is it surprising that it stops after a finite time? Compare with the paradox of Achilles and the tortoise.
- Why is it easier to break a glass on a tiled floor than on a wooden floor? What does the floor change: $e$, the contact time, or both?
- In @fig:lab-to-cm-frame the same collision looks different in two frames. Which frame is the true one?
