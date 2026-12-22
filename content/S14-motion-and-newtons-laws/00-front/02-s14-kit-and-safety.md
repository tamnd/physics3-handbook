---
title: The kit and the safety rules
---

Each lab of this book needs a phone and things from home. Nothing needs a laboratory. @fig:s14-kit-map shows which chapter uses which item, and the table gives a rough price for the items that you may have to buy.

| Item | Chapters | About (US dollars, 2026) |
| --- | --- | --- |
| A phone with phyphox | 1, 4, 7, 9 | your own phone; phyphox is free |
| A computer with Tracker | 2, 3, 5, 6, 11, 13 | Tracker is free |
| A second phone or a tablet to film, on a stack of books or a small tripod | 2, 3, 5, 6, 11, 13 | 10 for a tripod |
| A tape measure of 3 to 5 m, a metre stick, a ruler, masking tape | all | 5 |
| A board or a shelf of about 1.5 m, and books to tilt it | 3, 10 | from home |
| A marble or a small steel ball, and a tennis ball | 3, 4, 5 | 2 |
| A toy car or a small cart with free wheels, and a rubber band | 2, 6, 7 | 5 |
| Two luggage scales or two spring force meters of 0 to 20 N | 8 | 15 |
| A kitchen scale that weighs up to 5 kg | 7, 12, 13 | 15 |
| Paper cupcake cases or coffee filters | 11 | 2 |
| A long fishing line or a thin copper wire, bags of water, safety goggles | 12 | 10 |
| Two water bottles of 0.5 L to 1.5 L, a smooth round rod or a pulley wheel, a strong string | 13 | 5 |
| Cushions or a folded towel, to catch a phone or a ball | 1, 4, 7, 9 | from home |

::: figure fig:s14-kit-map {fig=s14-00-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that uses an item. The tape measure is used in every chapter. The phone with phyphox is used in Chapters 1, 4, 7 and 9, and the computer with Tracker in Chapters 2, 3, 5, 6, 11 and 13."}
The kit of the book and the chapters that use each item. Each chapter uses the tape measure and at least one other item.
:::

If you buy every item, the kit costs about 70 US dollars. The prices are rough and change from place to place. Use what you have: a stack of books can hold up a board, and a broom handle can be the rod of the pulley in Chapter 13.

## phyphox

phyphox is a free app for Android and iOS from RWTH Aachen University [@staacks2018]. It reads the sensors of the phone and shows the data as graphs while it records. This book uses three of its tools.

- The acoustic stopwatch starts at one loud sound and stops at the next one. It measures the time between a clap and the thud of a ball on the floor to about a millisecond. Chapters 1 and 4 use it.
- The accelerometer reads the acceleration of the phone along three axes fixed to the phone. Chapter 7 uses it on a cart.
- The "elevator" tool reads the accelerometer and the air pressure together, and gives the acceleration, the velocity and the height of a lift. Chapter 9 uses it.

Write down the sample rate that phyphox shows for your phone, because it limits what you can measure.

## Tracker

Tracker is a free program of the Open Source Physics project for Windows, macOS and Linux. You open a video, set the scale from a ruler in the picture, and click on the moving body in each frame. Tracker gives a table of the time and the position, and it plots the position-time and velocity-time graphs.

Film with the phone on a fixed stand, at right angles to the motion, and put a metre stick in the picture at the distance of the motion. Use 30 or 60 frames per second, and the slow-motion mode for a fast motion. Write down the frame rate.

## Safety

Read these rules before the first lab. Each lab repeats the rules that it needs in its own safety box. Each rule has its reason.

- Drop things only from a standing height of at most 2 m, onto a cushion. Do not stand on a chair or a table to drop a thing, and do not drop a thing where people walk below. A fall from a chair and a falling object both hurt people.
- Do not drop a phone onto a hard floor. Let it fall onto a cushion or a folded towel from a small height, or keep it in your hand. A broken screen can cut you.
- In a lift, ride normally with the phone flat on your hand or on the floor, and ride with another person. Do not jump, and do not stop the doors. A lift has limits of safety, and a person can be trapped in it.
- A wire or a line with a load on it can break and whip back. Wear safety goggles, keep your face away from the line of the wire, and keep the load low over a soft surface. A broken wire can hurt an eye.
- A stretched rubber band can break or slip and snap back. Hold it at its ends, and do not point it at a person. It can hurt an eye.
- Bottles that hang from a string fall when the string breaks. Keep your feet away from the place below the bottles, and use bottles of 1.5 L or less. A falling bottle hurts a foot.
- Work on a floor or a table with space around it, away from stairs. Pick up each ball after a run, because a ball on the floor can make a person fall.
- The labs use no laser pointer, no mains electricity and no flame.

## Numbers, units and constants

The book uses SI units. Chapter 1 gives the base units and the prefixes. The only physical constant that the book uses is the acceleration of free fall near the ground, $g = \const{g}$. Its value changes a little from place to place, and Chapter 9 shows by how much. The standard value $g_\mathrm{n} = \const[full]{g_n}$ is a value that people agreed on, not a measurement, and the book names it only where a standard uses it.

Each measured number has an uncertainty. The worked examples keep all the digits until the end and round the result to the number of significant figures that the inputs allow. The labs give each result with its uncertainty and compare it with a value from a data set or from the theory.

## Measured and simulated readings

Each lab gives a table of readings and a graph of them. Some of these readings come from a real measurement, and the lab names who made it and when. The other readings are simulated: a program made them from the laws of the chapter, with a random spread of the size that a real measurement at home has. A lab with simulated readings says so in the text and in the caption of each figure that shows them. Use simulated readings to learn the analysis, and then do the measurement yourself. Your own readings are the test of the law.
