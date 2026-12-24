---
title: Galileo's ship
---

On a long flight at cruise, a passenger pours a drink, and it falls straight into the cup. A pen dropped on the tray lands below the hand. The plane may move at \qty{250}{m/s} over the ground, but nothing in the cabin shows it. Is there any experiment inside the cabin, with the windows shut, that could find that speed? This section answers no, for every experiment in mechanics, and turns the answer into a principle.

## The cabin of a ship

Galileo asked the same question about a ship, in his *Dialogue* of 1632 [@galilei1967, Second Day]. His speaker Salviati tells the reader to "shut yourself up with some friend in the main cabin below decks on some large ship". Take flies and butterflies, a bowl with fish in it, and a bottle that drips into a narrow jar below. First watch them with the ship at anchor. The flies fly equally in all directions, the fish swim to every side of the bowl, and the drops fall into the jar. Then let the ship move as fast as you like, as long as the motion is smooth and does not rock. Nothing changes. The drops still fall into the jar, and they do not lag toward the stern, although the ship moves forward while each drop falls. A jump carries you the same distance toward the bow as toward the stern (@fig:gal-ship).

::: figure fig:gal-ship {fig=r1-01-ship width=1}
Galileo's cabin, after his *Dialogue* of 1632 [@galilei1967]. (a) The ship at anchor: the drops from a bottle fall into the jar below it, the fish swim to every side, the butterflies fly to every side. (b) The ship moves smoothly to the right: everything in the cabin happens just as before. Only a look out of a window shows the motion.
:::

M1 drew the same fact for a ball dropped in a train (@fig:galilean-frames). In the frame of the train the ball falls straight down. In the frame of the ground it moves on a parabola, and the hand moves with it, so the ball lands under the hand in both. The two frames describe one fall in two ways, and both agree on where the ball lands.

Galileo used the cabin for an argument about the Earth. His opponents said that the Earth cannot turn and move round the Sun, because we would feel it: a stone dropped from a tower would land far to the west of its foot. The cabin shows why we feel nothing. On the Earth we are all in one large cabin.

## A phone on a plane

A phone has an accelerometer, and it can try the experiment on a plane. @fig:gal-plane shows the readings that such a flight gives. The readings are simulated, with the noise of a real phone. During the take-off run the phone reads about \qty{2.5}{m/s^2} forward, and on landing about \qty{3}{m/s^2} backward. In cruise, for hours, it reads zero within the noise, whatever the speed of the plane.

::: figure fig:gal-plane {fig=r1-01-plane width=1}
The forward acceleration that a phone on the tray of a plane records during a flight. The readings are simulated, with a noise of \qty{0.05}{m/s^2}. (a) The whole flight: the take-off run near \qty{2.5}{m/s^2}, the climb, an hour of cruise near zero, and the landing near \qty{-3}{m/s^2}. (b) Ten minutes of cruise at \qty{250}{m/s}: the readings scatter about zero.
:::

The phone measures acceleration, not velocity. A change of velocity shows up as a reading. A constant velocity, of any size, gives zero.

::: example ex:gal-plane-speed (Can a phone find the speed of a plane?)
*Estimate.* In @fig:gal-plane the take-off run lasts about \qty{30}{s} at about \qty{2.5}{m/s^2}. Could the phone add up its readings over the whole flight, and find the speed in cruise in that way? Its accelerometer has a small offset of about \qty{0.02}{m/s^2}, a reading that is not zero when the acceleration is.

*Solution.* The take-off run gives a speed of about $2.5 \times 30 = \qty{75}{m/s}$, the speed at which the plane leaves the ground. The climb adds more, at accelerations too small to read well. Each second the offset adds \qty{0.02}{m/s} of false speed, and in an hour of cruise, $0.02 \times 3600 = \qty{72}{m/s}$. So the sum of the readings drifts by a speed that is a third of the true speed in an hour. And the sum only works because the phone was on the ground at the start. Shut in the cabin during cruise, with no record of the start, it has nothing to add up.

*Check.* Navigation systems on planes do add up their accelerations, with sensors whose offsets are a thousand times smaller. Even they are reset from outside, by radio beacons or satellites. Nothing inside the cabin can tell its speed.
:::

## Inertial frames

M1 called a frame in which a body with no force on it keeps a constant velocity an [[inertial-frame|inertial frame]] (@def:inertial-frame). The cabin of a plane in steady cruise is an inertial frame, to a good approximation. So is a frame fixed to the ground, if we ignore the turning of the Earth. A frame that moves at a constant velocity relative to an inertial frame is inertial too, because the two frames measure the same acceleration for every body (@prop:same-acceleration). A body with no force on it has zero acceleration in one, so it has zero acceleration in the other.

So there is not one inertial frame but a whole family of them, each moving at a constant velocity relative to the others. The take-off and the landing are different. During them the cabin accelerates, a pen on the tray slides, and the phone reads a value that is not zero. An accelerating frame is not inertial, and its acceleration can be felt (M1, Chapter 13).

## The principle of relativity

Galileo's cabin and the phone are two cases of one claim. Newton put it in his *Principia* as a corollary of his laws: bodies enclosed in a space move among themselves in the same way whether the space is at rest or moves uniformly straight forward [@newton1999, Corollary 5 of the Laws]. Physicists now state it as a principle.

::: definition def:gal-relativity (Principle of relativity of mechanics)
The **principle of relativity** of mechanics: the laws of mechanics have the same form in every inertial frame. No experiment in mechanics done inside a closed laboratory can tell whether the laboratory is at rest or moves at a constant velocity.
:::

The principle is about laws, not about the values of quantities. In the cabin of the plane a pen at rest has no kinetic energy. In the frame of the ground the same pen moves at \qty{250}{m/s} and has a large one. Velocities, momenta and kinetic energies change from frame to frame. What stays is the form of the laws that relate them: the second law, the conservation of momentum, the law of gravity. @sec:gal-transformation shows how this works.

The principle also says something about rest. If no experiment can tell rest from uniform motion, then "at rest" is not a property of a body by itself. A body is at rest in one frame and moves in others, and no frame is the true frame of rest. The Earth itself moves round the Sun at about \qty{30}{km/s}, and the Sun moves round the centre of the galaxy at about \qty{230}{km/s}. Neither speed can be felt in a closed room.

::: check chk:gal-relativity
1. A train moves on a straight, smooth track at a constant \qty{40}{m/s}. A child throws a ball straight up in a coach. Where does it come down, and why?
2. A lift falls freely in a shaft. Is its frame an inertial frame? What would a phone in it read?
3. The orbit of the Earth bends with a radius of \qty{1.5e11}{m} at a speed of \qty{29.8}{km/s}. Find the acceleration of the Earth toward the Sun, and say whether the frame of the Earth is inertial for an experiment on a table.
4. In the cabin of a plane at cruise, a cup of tea has no kinetic energy; seen from the ground it has a lot. Does this break the principle of relativity?
:::
