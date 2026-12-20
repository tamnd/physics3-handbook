---
title: Notes
---

## History

Statics is the oldest part of mechanics that still reads as physics. In the third century BC Archimedes of Syracuse wrote *On the Equilibrium of Planes*. He took as axioms that equal weights at equal distances balance, and that equal weights at unequal distances do not, and from these he proved the law of the lever, @eq:lever-law. In the same work he found the centres of gravity of a triangle and of a parallelogram. A later writer, Pappus of Alexandria, gives him the famous words "give me a place to stand, and I will move the Earth".

Nearly two thousand years later, in 1586, the Flemish engineer Simon Stevin published *De Beghinselen der Weeghconst*, the elements of the art of weighing. He found the force that holds a body on a smooth slope with a thought experiment. A closed chain of balls laid over a triangle does not turn by itself, because if it did, it would turn for ever. From this he got the law of the inclined plane and an early form of the rule that forces add as vectors. He liked the argument so much that he put the picture of the chain on the title page of his book. The Feynman lectures tell the story and use the argument [@feynman1963, Chapter 4]. In 1687 Pierre Varignon showed that the torque of a sum of forces at one point is the sum of their torques, the rule behind each torque equation of this chapter.

The Tower of Pisa shows how far the rigid model can carry you. Its construction started in 1173 and stopped twice, from 1178 to 1272 and from 1278 to 1360, and the tower started to lean during the work. The builders tried to correct the lean as they built, so the axis of the tower is a little curved. The pauses let the soft clay under the tower grow stronger under the load, and without them the foundation would probably have failed during the construction. The tower was closed in 1990. A committee of engineers then led the works that stopped the lean: first lead on the north side, then the slow removal of soil from under the north side of the foundation. The tower reopened at the end of 2001 [@burland2009].

## Uses today

Each building, bridge and crane starts as a problem of statics: the loads, the support forces and the forces in each member, as in @ex:beam-two-loads and @ex:roof-truss. Engineers add a margin of safety and then check the stress in each member against the strength of the material, as in @fig:stress-strain. The table of loads in the cab of each crane comes from the torque equation of @exr:tower-crane. In medicine and in sport, the forces on joints and muscles, as in @ex:biceps and @exr:knee-squat, explain why lifting with a bent back hurts and how to design tools and chairs that reduce the load. Robots that walk slowly keep the point under their centre of gravity inside the base of support of their feet, as in @sec:stability. Safety rules for ladders, such as the rule of four to one, come from @eq:ladder-climber with a large margin. A person near the top needs the most friction, and a wet or dusty floor gives much less than a dry one. Buses and lorries are tested on a platform that tilts sideways, as in @ex:bus-tipping, and the rules for loads on a roof come from the tipping angle.

## Other books

Morin gives statics a chapter of its own, with many hard problems of balancing forces and torques and full solutions [@morin2008, Chapter 2]. Kleppner and Kolenkow treat the equilibrium of a rigid body as a special case of rotation about a fixed axis, with careful vector work [@kleppner2014]. French works out real cases with the forces drawn to scale [@french1971]. The Feynman lectures derive the law of the lever from the conservation of energy, the principle of virtual work, which is a second path to every result of this chapter [@feynman1963, Chapter 4].

## Talk about it

- A friend says that a book at rest on a table has no forces on it. How do you convince your friend that there are two, and that they cancel?
- A spanner with a long handle loosens a tight nut that a short one cannot. Does the long spanner give you more energy? Where does the advantage come from?
- Some bridges are built so that the forces in every member follow from statics by itself, and others are statically indeterminate on purpose. What does an engineer gain and lose with each choice?

## Where it goes

This chapter applied the method of statics to a ladder, where friction enters the equations, and asked whether an equilibrium survives a small push. Chapter 11 returns to a field of gravity that changes from point to point, the cause of the small shift of @fig:cg-tall-building and of the tides. Volume M2, Oscillations and Waves, starts from a body that is pushed a little away from a stable equilibrium, as in @sec:stability, and oscillates about it. Volume M3, Analytical Mechanics, turns the law of the lever into the principle of virtual work, which gives the conditions of equilibrium of any system from its energy. It also gives the stability from the second derivative of that energy. Volume M7, Continuum Mechanics and Elasticity, adds the changes of shape that the rigid model leaves out. These include stress and strain in a beam, the forces in statically indeterminate structures such as the ladder with friction at both ends, and the buckling of a strut. They also include the soil under a foundation, which set the real limit of the Tower of Pisa.
