---
title: The kit
---

Every home lab of this volume needs a phone and things from home. Nothing needs a laboratory. @fig:m1-kit-matrix shows which lab uses which item, and the table below gives a rough price for the items that you may have to buy.

::: figure fig:m1-kit-matrix {fig=m1-00-kit-matrix width=1.0}
The kit of the home labs. A dot means that the lab of that chapter uses the item. Each lab uses the phone. Most other items serve one, two or three labs.
:::

| Item | Labs (chapters) | Rough price |
| --- | --- | --- |
| a phone with phyphox | all | the phone you have; phyphox is free |
| a second phone, to film or to record | 12, 13 | borrow one |
| a tape measure of 3 m or more | 1, 2, 10, 11, 12 | 3 US dollars |
| strong string, about 3 m | 3, 11, 12 | 1 US dollar |
| small weights: a spool, nuts or washers | 3, 12 | from home |
| a toy cart and two toy cars | 3, 5 | 5 US dollars |
| a board or a shelf about 1 m long, for a ramp | 2, 4, 8 | from home |
| marbles and balls of three kinds | 2, 7, 8, 13 | 3 US dollars |
| a salad spinner | 2 | 8 US dollars |
| paper coffee filters | 4 | 2 US dollars |
| modelling clay | 5 | 2 US dollars |
| a kitchen scale that reads to 1 g | 6 | 8 US dollars |
| rubber bands | 6 | 1 US dollar |
| plastic bottles | 6, 9 | from home |
| tins of food, and a ring such as a roll of tape | 8 | from home |
| a swivel chair | 9 | from home |
| a box | 10 | from home |
| a turntable for the kitchen table | 13 | 8 US dollars |

If you buy every item, the kit costs about 45 US dollars. The prices are rough and change from place to place. Use what you have: a tray on a round table can be a turntable, and a stack of books can hold up a ramp.

## phyphox

phyphox is a free app for Android and iOS from RWTH Aachen University. It reads the sensors of the phone: the accelerometer, the gyroscope, the magnetometer, the barometer, the microphone and the satellite position. It shows the data as graphs while it records, and it exports them as a table of numbers. You can start and stop a record from a computer on the same network, so that you do not touch the phone while it moves.

The phone samples each sensor at a rate that depends on the phone, often 100 times per second or more. phyphox shows the rate of your phone. Write it down in each lab, because it limits what you can measure.

## The axes of the phone

The sensors use three axes fixed to the phone, as @fig:m1-phone-axes shows. The axis $x$ points to the right of the screen, $y$ to the top of the screen, and $z$ out of the screen. The gyroscope gives the angular velocity about the same three axes.

::: figure fig:m1-phone-axes {fig=m1-00-phone-axes width=1.0}
(a) The axes of the sensors, fixed to the phone. (b) A phone at rest, face up on a table, reads about 9.8 m/s² on $z$, upward. (c) A phone in free fall reads about zero on each axis. The accelerometer does not measure the acceleration of the phone: it measures the push of everything except gravity, per kilogram.
:::

The reading of the accelerometer surprises most people. A phone at rest on a table has no acceleration, but it reads 9.8 m/s² upward. A phone in free fall has an acceleration of 9.8 m/s² downward, but it reads zero. The sensor holds a small mass on springs, and it measures how far the springs stretch. The springs stretch when the case pushes the mass, and gravity pulls the case and the mass alike. So the sensor measures the force on the phone from everything except gravity, divided by the mass. Chapter 1 uses this fact in its first lab, Chapter 4 explains it with the normal force, and Chapter 13 comes back to it with the principle of equivalence.

phyphox has two acceleration tools. "Acceleration with g" shows the reading of the sensor. "Acceleration without g" subtracts an estimate of gravity that the phone makes from its other sensors. The labs use the first one, so that you know what the numbers mean.

## Video

Some labs film a motion and measure the positions frame by frame: the toy cars of Chapter 5, the rolling race of Chapter 8 and the marble on the turntable of Chapter 13. Tracker, a free program of the Open Source Physics project, does the measurement. Film with the phone on a fixed stand, at right angles to the motion, with a ruler in the picture for the scale. Use the slow-motion mode of the phone when the motion is fast, and write down its frame rate.

## Before each lab

- Put the phone in a case. Work over a bed, a sofa or a cushion when the phone can fall.
- Save each record with the date, the lab and the run in its name.
- Keep the raw file. The analysis starts from it, and a second reader can check your work.
