---
title: Notes
---

## History

The MacTutor biography of Roger Cotes (1682 to 1716), a mathematician at Cambridge, says that he invented radian measure [@oconnor2005]. The word radian is usually credited to James Thomson, the elder brother of Lord Kelvin. It first appeared in print on 5 June 1873, in examination questions that he set at Queen's College, Belfast. The mathematician Thomas Muir had weighed the names rad, radial and radian in 1869, and took radian in 1874 [@mactutor-words-r]. Today the SI lists the radian as the coherent unit of plane angle, and its definition is the one in @eq:rot-radian [@bipm2019].

## Uses today

Makers give the rate of motors, drills and car engines in rpm. A bicycle computer counts the turns of the wheel and multiplies the count by the circumference, as in @sec:rot-angle. The IERS Conventions give the mean angular velocity of the Earth as \qty{7.292115e-5}{rad/s} [@petit2010]. The gyroscope in a phone measures its angular velocity about three axes in rad/s, with a counterclockwise turn as positive [@android-motion-sensors]. Android builds a rotation vector sensor on the gyroscope, and names games, augmented reality, compasses and camera stabilisation among its uses. A raw gyroscope gives noise and a slow drift, so an app must estimate this drift and take it away [@android-motion-sensors]. The free app phyphox shows the raw readings in rad/s [@phyphox-gyroscope].

## What learners think

Many learners think that all points of a turning wheel move at the same speed. The whole wheel has one angular velocity, but each point has its own speed. A point far from the axis moves along a longer arc in the same time. The question about points A and B at the start of the chapter tests this idea, and @eq:rot-speed settles it.

## Other books

- The free OpenStax College Physics brings in the radian and $v = r\omega$ in its Section 6.1, "Rotation Angle and Angular Velocity" [@urone2022]. Its Section 10.1 treats the angular acceleration, and Section 10.2 the four equations for a constant angular acceleration.
- The free OpenStax University Physics gives the angular variables in its Section 10.1, "Rotational Variables" [@ling2016]. Its Section 10.2 treats rotation with a constant angular acceleration, and Section 10.3 links the angular and the linear quantities.
- Monteiro and co-workers fixed a phone to a playground merry-go-round and recorded its angular velocity with the gyroscope [@monteiro2014]. They turned it both ways and put the phone at several distances from the centre. Their short paper also links $\omega$ to the acceleration toward the centre, the topic of S17.

## Where it goes

Chapter 11 shows how a net torque gives an angular acceleration, brings in the moment of inertia, and treats a wheel that rolls. In S17, a point that moves round a circle at a steady speed still has an acceleration, toward the centre. At university level, M1 Mechanics treats the angular velocity as a vector along the axis in its Chapters 2 and 8.
