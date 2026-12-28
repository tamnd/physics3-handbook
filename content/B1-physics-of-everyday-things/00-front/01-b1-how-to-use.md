---
title: How to use this book
---

A free kick goes around the wall and then drops into the goal. An egg in boiling water is cooked at the edge and raw at the centre after four minutes. Water in a pot on a mountain boils, but it does not get as hot as water in a pot by the sea. A guitar string sounds higher when you turn its peg. You can measure each of these effects at home with a phone, a kitchen and a few cheap things. The model of each one starts from the mechanics of M1 or the physics of school, and adds one or two new ideas. This book takes twelve such effects, one in each chapter. For each one you make a model, you measure the effect, and you compare the two with an honest error bar. @fig:b1-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:b1-chapter-graph {fig=b1-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters: Part I Sport and the body, Part II The kitchen, Part III Sound, light, weather, safety. A bar above the boxes says M1 Mechanics, and an arrow goes from it down to each box. One arrow goes from Part II to Part III. A bar below the boxes names the volumes to read next: M2 Oscillations and Waves, T1 Thermal Physics and B2 Energy and Environmental Physics, with arrows from the three boxes down to it."}
The twelve chapters of this book in three parts. Every chapter uses M1. The arrow from Part II to Part III says that a chapter of Part III uses a chapter of Part II: the weather of Chapter 11 uses the vapour pressure of Chapter 7. Inside a part, Chapter 3 uses Chapter 1, and Chapter 7 uses Chapter 6. The bar at the bottom names the books to read next.
:::

## Why read it

Physics is not only in the lab. It is in the curve of a free kick, the time it takes to boil an egg, the sound of a guitar, the clouds over your house and the heat of your body. A physicist looks at these things with the same tools as at a planet or an atom: a model with stated conditions, a measurement with an uncertainty, and a comparison of the two. This book teaches you to use these tools on the things around you. The effects are small enough to measure on a kitchen table, and large enough that a model with two or three numbers explains most of what you see. Where the model fails, the book shows the data that show the failure, and says what a better model adds.

When you finish the book, you can:

- compute the path of a kicked ball with drag and spin, and say how far the spin moves it;
- measure the height of your jump and the power of your legs with a phone, and explain why a small animal jumps about as high as a large one;
- measure the coefficient of restitution of a ball from the sound of its bounces, and say where the lost energy goes;
- estimate the power of your body at rest and at work, and the heat that it must lose;
- explain how a moving bicycle stays up and why it leans in a turn;
- predict the cooking time of an egg or a roast from its size, and measure the speed of light with a microwave oven and a bar of chocolate;
- explain why water boils at about 90 °C on the peak of Fansipan and at about 120 °C in a pressure cooker, and why salt melts ice;
- explain the rise of water in a narrow tube, the shape of a drop, and why tea leaves gather at the centre of a stirred cup;
- relate the pitch of a string to its tension, and read the harmonics of an instrument from a phone spectrum;
- explain the blue sky, the red sunset and the angle of the rainbow;
- find the dew point and the height of the cloud base from a weather station that you build at home;
- explain how a crumple zone and a helmet decrease the force on a body, and estimate the stopping distance of a car.

The twelve measurements together are the milestone of the book. The milestone check at the end of the book puts them side by side in one table, each with its lab, its model and its result with the error bar (@sec:b1-milestone-check).

## Who this book is for

The book is for students in the first year of university who have finished a first course of mechanics. It is also for adults who learn on their own, and for teachers who want examples from daily life for a course of physics. It comes after M1 Mechanics, and it is an elective: no later volume needs it. A reader who enjoys it can go on to M2 Oscillations and Waves, T1 Thermal Physics and B2 Energy and Environmental Physics.

You need M1: free-body diagrams, the motion of a projectile, drag, work, energy and power, impulse and momentum, and rolling. You also need the mathematics of school: powers, the exponential and the logarithm, the sine and the tangent, a straight-line fit and a plot on log-log axes. Math 3.0 teaches these in S15 Polynomials, S18 Exponentials and Logarithms, S19 Trigonometry and S22 Statistics, and N1 Calculus gives the derivatives and the integrals. You do not need M2, T1 or E1. A chapter can use a result from one of them, such as a standing wave, a latent heat or the refraction of light. Then it states the result in one paragraph with its conditions, and it names the volume that derives it. Take the test @sec:b1-are-you-ready first. It takes about 45 minutes. Each answer names the section of M1 or the book of Math 3.0 that teaches the skill.

## What this book takes from M1

M1 already teaches the mechanics of a ball, a runner and a crash. This book does not derive these results again. It recalls each result in one sentence, with a reference to its home, and then adds what M1 leaves out. These are the results that it takes:

- the projectile with no air, @mod:projectile, and its time of flight, range and height, @der:projectile-range, which Chapter 1 uses as the path with no drag and no spin;
- linear and quadratic drag, @mod:air-drag and @mod:drag, and the fall with quadratic drag, @der:fall-quadratic-drag, which Chapter 1 extends to a real ball with spin;
- the sprinter model, @mod:sprinter, with the splits of three sprinters in one race, @lab:sprinter-splits, which Chapter 2 extends with the force of the ground and the spring of the leg;
- the coefficient of restitution, @def:coefficient-of-restitution, the times between bounces, @der:bounce-times, and the bounce of a ball by ear, @lab:bounce-restitution, which Chapter 3 extends to the change of the coefficient with speed and temperature;
- impulse, @def:impulse, with the theorem of impulse and momentum, @der:impulse-momentum, and the energy of a crash, @lab:crash-pulse, which Chapters 2, 3 and 12 use;
- power, @def:power, and power as force times velocity, @der:power-force-velocity, which Chapters 2, 4 and 5 use;
- the rate of precession of a spinning top, @der:precession-rate, which Chapter 5 uses for the turning front wheel of a bicycle.

The program `trajectory` of M1 computes the path of a ball with drag. Chapter 1 uses it again, and adds the spin.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters and books that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section gives the observations, the models with their conditions, the derivations step by step, and worked examples with the numbers and the units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; some are data labs with a published data set. Each home lab has a box with safety rules.
7. Misconceptions: wrong ideas that many people have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the ideas with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can change the spin of a ball, the size of an egg or the tension of a string, and see the path, the temperature or the sound change. Five programs compute them. `kick` gives the path of a spinning ball with drag, and `cook` the temperature inside food. `string`, the program of M2, gives the motion of a plucked string, `rainbow` the rays in a drop of water, and `crash` a car or a head that stops in a crush zone. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step of a derivation to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: measurements support it, and Lean checks only the mathematics that follows from it. A measured relation, as the drag curve of a ball or the rate of energy use of a body, has no proof in Lean at all.

## The twelve effects

Each chapter starts from one effect that you can see, and its lab measures that effect. @fig:b1-effects shows the twelve, and the table gives the measurement and the model of each.

::: figure fig:b1-effects {fig=b1-front-effects width=1 alt="Twelve small drawings in a grid of four columns and three rows, each with the number of a chapter and a short name. 1: seen from above, a ball goes around a wall on a curved path to a goal, beside a dashed straight line. 2: a stick figure standing on the ground and the same figure higher, with an arrow up. 3: a ball that bounces on the ground in arcs that get lower. 4: a stick figure with wavy arrows that go out from the body. 5: a bicycle and its rider seen from the front, leaning by an angle from the vertical. 6: an egg cut in half in a pot of water, with a cooked outer ring around a raw centre. 7: a pot of water with bubbles beside a mountain. 8: a narrow tube and a wide tube in a dish of water; the water stands higher in the narrow tube. 9: a string between two posts, with its first and second shapes of vibration. 10: two arcs of a double rainbow above the ground. 11: a cloud with a flat base, and an arrow from the ground up to the base. 12: a car that hits a wall, with its front folded in a zigzag."}
The twelve effects of the book, one for each chapter. Each drawing shows what you see. The chapter gives the model, and its lab gives the measurement that tests the model.
:::

| Chapter | The effect | What you measure | The model |
| --- | --- | --- | --- |
| 1 | A spinning ball curves | the drop or the curve of a thrown ball, from a video | drag and the Magnus force |
| 2 | A jump has a height | the flight time and the take-off speed, from the phone at your waist | the impulse of the ground and the energy of the flight |
| 3 | A cold ball bounces less | the times between bounces, by ear, cold and warm | the coefficient of restitution and the energy lost in the squash |
| 4 | The body makes heat | the heart rate and the work of a step test | the metabolic power and the efficiency of a muscle |
| 5 | A bicycle leans in a turn | the lean and the steer of a bicycle with no rider | the lean in a turn and the self-stable bicycle |
| 6 | An egg cooks from the outside in | the cooked radius after a set time | heat conduction: the time grows as the square of the size |
| 7 | Water boils below 100 °C on a mountain | the boiling point and the air pressure | the saturation vapour pressure of water |
| 8 | Water climbs a narrow tube | the rise of water in straws and between glass plates | surface tension and the contact angle |
| 9 | A tighter string sings higher | the pitch against the tension | the waves on a string and its modes |
| 10 | The rainbow has an angle | the angle of a bow from a glass of water and from a hose | refraction and reflection in a drop |
| 11 | Clouds have a flat base | the dew point and the height of the base | the cooling of rising air |
| 12 | A crush zone saves an egg | the largest safe drop height and the crush distance | the stopping distance and the mean deceleration |

## The labs and the kit

You do most labs at home, in the kitchen, in a yard or in a park, with a phone and things that you have or can buy for little money. The phone runs the free app phyphox, which reads the acceleration, the rotation, the sound, the spectrum of a sound and, on some phones, the air pressure. A free video tracker, such as the program Tracker or a phone app, gives the positions of a ball in each frame of a video. The kit costs about 90 US dollars in 2026 besides the phone, the kitchen and the bicycle. If you do not have an item, each lab names a data set or simulated readings that you can use instead. @fig:b1-kit-map shows which chapter uses which item.

| Item | Chapters | About (US dollars) |
| --- | --- | --- |
| A phone with phyphox and a free video tracker | 1 to 12 | your own phone |
| A phone clamp and a small tripod | 1, 3, 5, 8, 10 | 10 |
| A tape measure of 5 m, a metre rule, string, tape | 1, 2, 3, 5, 9, 12 | 5 |
| Six balls: a beach ball or a light plastic ball, a tennis ball, a ping-pong ball, a squash ball, a superball, a basketball | 1, 3 | 15 |
| A kitchen scale that reads to 1 g, up to 6 kg, and a small scale that reads to 0.1 g | 1, 6, 7, 9, 12 | 20 |
| A kitchen probe thermometer that reads to 0.1 °C | 6, 7 | 10 |
| A kettle, a pot with a lid, a microwave oven with its turntable, a bar of chocolate, eggs | 6, 7 | your own kitchen |
| Ice, table salt, a glass jar | 7 | 0 |
| Two glass plates from photo frames, clear straws of three sizes, a glass of tea with leaves | 8 | 3 |
| A guitar, or one steel guitar string on a plank with two screws | 9 | 8 |
| A round flask or a round glass of water, a garden hose with a spray nozzle, a glass of water with a few drops of milk, a polarising film or polarised sunglasses | 10 | 5 |
| An ESP32 board with a BME280 sensor of temperature, humidity and pressure, a USB cable, a clear plastic bottle | 11 | 12 |
| Raw eggs, plastic bags, printer paper, newspaper, card, a cushion | 12 | 2 |
| A bicycle | 5 | your own bicycle |

::: figure fig:b1-kit-map {fig=b1-front-kit-map width=1 alt="A grid with the fourteen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter that uses an item. The phone is used in all twelve chapters. The tape measure is used in Chapters 1, 2, 3, 5, 9 and 12, the tripod in Chapters 1, 3, 5, 8 and 10. Each of the last eight items is used in one or two chapters."}
The kit of the book and the chapters that use each item. The phone is in every row of dots: it is the timer, the accelerometer, the microphone, the camera and, on some phones, the barometer of the book.
:::

A lab gives its readings in a table, and you fill in the table with your own readings. Some readings in this book were not measured with the kit: a value from a model with noise added, so that you can see the method before you do the lab. The text and the caption of each such table or plot say "simulated", and a simulated reading is never given as a measurement. When you have your own readings, use them in place of the simulated ones.

## Safety

Most hazards of this book are in the kitchen. The Sun is the other main hazard: damage to the eye from the Sun has no pain, and it does not heal. Read these rules before the first lab. Each home lab repeats the rules that it needs in its own safety box.

- **Hot water, steam and hot oil burn.** Work with an adult in the kitchen. Turn the handles of pots in, away from the edge of the stove. Use oven gloves for anything above 50 °C. Never open a pressure cooker while it is under pressure. This book has no lab with a pressure cooker, only data and a model.
- **The microwave oven.** Take out only the turntable, never a cover or a panel. Put a cup of water in the oven with the chocolate, so that the oven never runs empty. Run it for no more than 20 s at a time. Put no metal in the oven.
- **Never look at the Sun**, with your eyes or through any optics: binoculars, a lens, a round flask of water, the zoom of a phone or the viewfinder of a camera. The rainbow lab puts the Sun behind you, and you look away from it.
- **Balls and bicycles.** Kick and throw in an open space, away from windows, people and roads. Do the bicycle lab in an empty car park or a closed yard, with a helmet, at walking speed, with a friend who catches the bicycle.
- **Jumps and exercise.** Jump on a flat floor that does not slip, in shoes, away from furniture. Stop an exercise test if you feel pain, dizziness or shortness of breath. If you have a condition of the heart or the lungs, do the data version of the lab.
- **Falls.** Drop eggs and balls from a stable chair or a step, never from a window, a balcony or a ladder. Drop a phone only onto a cushion from no more than 1 m, or do not drop it at all.
- **Strings under tension.** Wear glasses when you tune a string on a plank: a string that breaks can hit the eye. Keep your face out of the line of the string.
- **Electronics.** The weather station runs from a USB port or a USB power bank only. Do no wiring to the mains. Keep water away from the board.
- **Cold.** Ice with salt gets as cold as −20 °C. Do not hold the jar with bare hands for long: it can freeze the skin.
- **Food.** Do not eat food from a lab unless it was cooked safely. Wash your hands after work with raw eggs.

## Numbers, units and constants

The book uses SI units, and three units of daily life beside them.

- Temperatures are in kelvin in the formulas and in degrees Celsius in the kitchen and the weather. The temperature in kelvin is the temperature in degrees Celsius plus 273.15, and a change of 1 °C is a change of 1 K.
- Food energy is in kilojoules. A food label in many countries gives the kilocalorie, and $1\ \mathrm{kcal} = 4.184\ \mathrm{kJ}$ exactly.
- The speeds of cars are in km/h beside m/s, and $1\ \mathrm{m/s} = 3.6\ \mathrm{km/h}$.

The acceleration of free fall is $g = \const{g}$ unless a section needs the value of a place. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025], and the properties of water from the releases of the International Association for the Properties of Water and Steam. Each number from a measurement has an uncertainty, with the way in which it was found. A value from a model that the text has not checked against data is called a model value. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty and compare it with the model.

The back matter gives the other units of daily life and the constants with all their digits (@sec:b1-units-and-constants), and the properties of water and air with their sources (@sec:b1-water-and-air).

## Notation

The book uses these conventions from Chapter 1 to the end.

- A symbol has one meaning in the book. Where a chapter needs a letter for a second meaning, the meaning is local to that chapter, and the table of symbols at the end of the chapter says so. The lean angle of a bicycle in Chapter 5 and the relative humidity in Chapter 11 are both $\phi$. The trail of a bicycle in Chapter 5 is $c$, and in Chapters 6 and 10 $c$ is the speed of light. In Chapter 9, $k$ is the wave number, $n$ the number of a mode and $\omega$ the angular frequency. In the other chapters, $k$ is the thermal conductivity, $n$ the refractive index and $\omega$ the spin of a ball. In Chapter 6 $D$ is the thermal diffusivity and $\tau$ a time constant; in Chapter 10 $D$ is the deviation of a ray and $\tau$ the optical depth.
- Named numbers without units, as the Reynolds number $\mathrm{Re}$, the Froude number $\mathrm{Fr}$ and the Biot number $\mathrm{Bi}$, are in upright letters.
- Each model states its conditions in its box: no air, no spin, a constant drag coefficient, a uniform sphere, a thin string, and so on. Each later use of the model names the condition again where it matters.
- Decelerations in a crash are in m/s², and also in multiples of $g$.

The worked examples use four places in Vietnam: Hanoi, Đà Lạt, Ho Chi Minh City and the peak of Fansipan, at 3143 m. Where a second case helps, they use London or Denver. The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The three parts

Part I, Chapters 1 to 5, is sport and the body. It starts with a kicked ball, its drag and its spin. It goes on to running and jumping, and to the bounce of a ball and the collision of a bat. Then it treats the body as an engine that burns food and must lose heat, and the bicycle, which stays up when it moves. Part II, Chapters 6 to 8, is the kitchen. It follows heat into food, water as it boils and freezes, and water at small scales, where surface tension matters more than gravity. Part III, Chapters 9 to 12, is sound, light, weather and safety. It goes from the string of a guitar to the colours of the sky and the rainbow, and then to the weather over your house. It ends with the physics that keeps a body safe in a crash.

## Reading paths

You can read the book in order. The four paths below are shorter. Each path includes the chapters that its chapters use, as @fig:b1-chapter-graph shows.

- Sport: Chapters 1 to 5.
- The kitchen: Chapters 6 to 8.
- Sound, light and weather: Chapters 6, 7, 9, 10 and 11. Chapter 11 uses the vapour pressure of Chapter 7, and Chapter 7 uses the heat flow and the heat capacity of Chapter 6.
- A course of one term: Chapters 1, 3, 6, 7, 10 and 12, one effect of each kind.
