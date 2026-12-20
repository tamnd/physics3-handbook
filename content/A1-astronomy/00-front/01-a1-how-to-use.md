---
title: How to use this book
---

Stand outside on a clear night for an hour, and the stars turn slowly around one point of the sky. Watch the Moon for a week, and it grows from a thin curve to a half disk. Hold binoculars still on Jupiter, and four small points sit in a line beside it, in a new place each night. This book starts from things like these, which you can see from your window, and it ends with the age of the universe. On the way you measure the size of the Earth with a stick, weigh Jupiter with its moons, and read the speed of a galaxy in its light. @fig:a1-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:a1-chapter-graph {fig=a1-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. Part I The Solar System is on the left, Part II Stars in the middle, Part III The universe on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III."}
The thirteen chapters of this book in three parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II uses the magnitudes of Chapter 4 and the spectra of Chapter 5. Part III uses them too, with the distances of Chapter 6.
:::

## Why read it

Astronomy is the oldest science and one of the newest. The calendar, the hour and the map come from the sky. Physics began when Newton showed that the force that drops an apple also holds the Moon in its orbit. Today the sky is a laboratory that no one can build on the Earth. It has gas hotter than the centre of the Sun, matter denser than a nucleus, and light that has travelled for thirteen billion years. Each of these was found by people who measured angles, times and colours with care, as you do in this book.

When you finish the book, you can:

- find your latitude, the time and the positions of the Sun, the Moon and the planets on the sky, with a phone and with the program `skychart`;
- measure the size of the Earth from a shadow, and the size of the Sun from a pinhole image;
- weigh Jupiter from its moons, seen through binoculars over a week, with the third law of M1;
- convert between flux, luminosity, distance and magnitude, and say what a telescope can resolve;
- read a spectrum: the lines of an element, the temperature from the peak, the velocity from the shift;
- get the distance of a star from its Gaia parallax with an honest uncertainty, and place it on the Hertzsprung-Russell diagram;
- explain why the Sun shines for ten billion years and what is left when a star runs out of fuel;
- fit the Hubble law to galaxy spectra from SDSS and estimate the age of the universe from $1/H_0$;
- find the radius of a planet of another star from a light curve of the TESS satellite.

The fit of the Hubble law is the milestone of the book. At the back of the book, one page puts together the five steps of the distance ladder that you measured or computed, each with its uncertainty, and ends with the age of the universe.

## Who this book is for

The book is for students in the first year of university who have finished a first course of mechanics. It is also for adults who learn on their own and have looked at the night sky without a method. It comes after M1 Mechanics. A2 Stars and A4 Observational Astronomy start from it, and A3 Galaxies and Cosmology follows A2.

You need M1: the law of gravitation, circular motion, energy, the centre of mass, and Kepler's laws of Chapters 11 and 12. You also need the mathematics of school: similar triangles, the sine and the tangent, logarithms and powers of ten. Math 3.0 teaches these in S16 Euclidean Geometry, S18 Exponentials and Logarithms and S19 Trigonometry, and N1 Calculus gives the derivatives and the integrals. The labs use the mean, the standard deviation and the straight-line fit of S22 Statistics and of F2 Measurement and Uncertainty, which you can read at the same time. You do not need E1: light enters this book as a wave with a speed and a wavelength. Take the test @sec:a1-are-you-ready first. It takes about 45 minutes. Each answer names the section of M1 or the book of Math 3.0 that teaches the skill.

## What this book takes from M1

M1 Chapters 11 and 12 already teach the law of gravitation and the orbits of the planets. This book does not prove them again. It recalls each result in one sentence, with a reference to its home, and uses it on the sky. These are the results it takes:

- Kepler's first law, @law:kepler-first, and his second law, @law:kepler-second, with the orbit of Mars from the data of Tycho Brahe in @xp:tycho-mars;
- the third law, @eq:kepler-third-law, derived in @der:kepler-third-law, and the periods of the planets in @xp:planet-periods;
- the masses of two stars that orbit each other, @ex:binary-masses, and their centre of mass in @fig:barycentre;
- the speed on a circular orbit, @eq:circular-speed, the energy of an orbit, @eq:vis-viva, and the escape speed, @eq:escape-speed;
- the orbit of Mars that you draw in @lab:mars-orbit, and the cause of the seasons in @mis:seasons-distance, which Chapter 1 meets again.

The program `orbit` of M1 Chapter 12 computes an orbit step by step. Chapters 3 and 13 use it again for the moons of Jupiter and for the planets of other stars.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters and books that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section gives the laws with the observations that support them, the models with their assumptions, the derivations step by step, and worked examples with the numbers and the units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are observations at home with the kit below; some are data labs with a historic or a modern data set. Each observation has a box with safety rules.
7. Misconceptions: wrong ideas that many students have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the ideas with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can change the date, the place or the mass of a planet, and see the sky or the light curve change. Four programs of this book compute them: `skychart` for the sky, `hrdiagram` for the stars of Gaia, `hubblefit` for the Hubble law and `transit` for the light of a star that a planet crosses. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step of a derivation to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: observations support it, and Lean checks only the mathematics that follows from it. A measured law, as the Hubble law, has no proof in Lean at all.

## The labs and the kit

You make most observations at home or near it, with a phone, a pair of binoculars and things from the kitchen. The phone runs the free app phyphox, which reads the tilt, the light and the time, and a free planetarium app or Stellarium Web, which shows the sky for any place and time. The kit costs about 65 US dollars in 2026 besides the phone, and the binoculars are most of it. If you have no binoculars, each lab names a data set that you can use instead. @fig:a1-kit-map shows which chapter uses which item.

| Item | Chapters | About (US dollars) |
| --- | --- | --- |
| A phone with phyphox and a planetarium app | 1, 2, 3, 4, 6, 7, 10, 13 | your own phone |
| A phone clamp and a small tripod | 1, 3, 6, 10 | 10 |
| Binoculars, 7 × 50 or 10 × 50 | 3, 10 | 40 |
| A straight stick of about 1 m, a plumb line (a string and a nut), a level, a tape measure | 2 | 5 |
| Card, kitchen foil, a pin, a ruler | 2, 7 | 0 |
| A piece of a DVD, or a grating of 500 or 1000 lines per millimetre | 5 | 5 |
| A desk lamp with an LED bulb, a ball of 3 to 6 cm on a thread | 13 | 0 |
| A red torch, to keep your eyes adapted to the dark | 1, 3, 4, 10 | 3 |

::: figure fig:a1-kit-map {fig=a1-front-kit-map width=1 alt="A grid with the eight items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that uses an item. The phone is used in Chapters 1, 2, 3, 4, 6, 7, 10 and 13. The binoculars are used in Chapters 3 and 10. Chapters 8, 9, 11 and 12 use no item, because their labs are data labs."}
The kit of the book and the chapters that use each item. Look at the four empty columns: Chapters 8, 9, 11 and 12 have data labs, with stars from Gaia, a pulsar, galaxies from SDSS and the cosmic microwave background.
:::

Each observing lab gives a northern and a southern option, so that you can do it from any place on the Earth. In Chapter 1, for example, a reader in the north finds the celestial pole from Polaris, and a reader in the south finds it from the Southern Cross. In Vietnam Polaris is low, from about 9° above the horizon at Cà Mau to about 23° at Hà Giang, so you need a clear view to the north.

## Safety

The Sun is the main danger of astronomy. Read these rules before the first lab. Each lab repeats the rules that it needs in its own safety box.

**Never look at the Sun**, with your eyes or through any optics: binoculars, a telescope, the zoom of a phone or the viewfinder of a camera. This holds at sunrise and sunset and in a partial eclipse too. Damage to the eye has no pain, and it does not heal.

- Observe the Sun only by a pinhole image on a card, by the shadow of a stick, or by the images of the Solar Dynamics Observatory. For an eclipse, use only filters made to the standard ISO 12312-2, and only for the eclipse.
- This book never projects the Sun through binoculars or a telescope. The only live view of the Sun is a pinhole image on a card, in Chapters 2 and 7. Stand with your back to the Sun and look only at the card.
- Never point binoculars or a telescope at the Sun, not even with a cap on one lens or a card behind it. Never point a phone camera at the Sun or near it: the Sun can damage the sensor of a phone too.
- Observe at night with another person, and tell someone where you are. Watch for traffic, cold, water and uneven ground. Do not climb on a roof. Observe only on land where you may be.
- Do not use a laser pointer to point at stars. A beam can blind a pilot, and it is against the law in many countries.
- The desk lamp of Chapter 13 has an LED bulb, which stays cool. Do not touch a halogen or a filament bulb.

## Numbers, units and constants

The book uses SI units, and the units of astronomy where astronomers use them. Each unit of astronomy has its SI value at its first use.

- The astronomical unit is exact since 2012: $1\ \mathrm{au} = \const[full]{au}$.
- The parsec is the distance at which 1 au makes an angle of one arcsecond: $1\ \mathrm{pc} = 648\,000/\pi\ \mathrm{au}$, about $3.086 \times 10^{16}\ \mathrm{m}$.
- The light-year is the distance that light travels in a Julian year of 365.25 days, about $9.461 \times 10^{15}\ \mathrm{m}$.
- The mass, the radius and the luminosity of the Sun, $M_\odot$, $R_\odot$ and $L_\odot$, are the nominal values of IAU 2015 Resolution B3 [@prsa2016].
- The magnitude is a logarithmic measure of brightness, and Chapter 4 defines it.

The other constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025]. Each number from a measurement has an uncertainty. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty and compare it with the accepted value.

## Notation

The book uses these conventions from Chapter 1 to the end.

- Angles on the sky are in degrees (°), arcminutes (′) and arcseconds (″), with milliarcseconds (mas) for Gaia. Derivations use radians.
- Right ascension $\alpha$ is in hours, minutes and seconds, and 1 h of right ascension is 15°. Declination $\delta$ is in degrees.
- Altitude $h$ is measured up from the horizon. Azimuth $A$ is measured from north through east.
- The latitude of the observer is $\phi$. M1 writes $\lambda$ for it, but this book keeps $\lambda$ for the wavelength.
- A magnitude always has the index of its band, as $m_V$ or $M_G$, so that $m$ and $M$ stay masses. Magnitudes are in the Vega system unless the text names the AB system.
- The parallax is $\varpi$, as in the Gaia archive.
- On a map of the sky, north is up and east is left, as you see the sky when you face south.

The worked examples use three cities: Hanoi (21.0° N), Ho Chi Minh City (10.8° N) and Sydney (33.9° S). The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The size of the universe

The distances of this book span twenty decades. @fig:a1-scale puts them on one axis, from the radius of the Earth to the cosmic microwave background, with the chapter that measures each one. No single method covers this range. Each chapter adds one step to a ladder, and each step stands on the step below it.

::: figure fig:a1-scale {fig=a1-front-scale width=1 alt="A horizontal axis of distance in metres on a log scale, from 10 to the 6th to 10 to the 27th, with a tick every factor of 1000. Marked on it from left to right: the radius of the Earth, the Moon, the Sun at 1 au, Neptune at 30 au, the nearest star at 1.3 pc, the centre of the Milky Way at 8 kpc, the Andromeda galaxy at 0.76 Mpc, the Virgo cluster at 16 Mpc, and the cosmic microwave background at about 14 Gpc."}
The distances of the book on one log axis in metres. Look at the gap between Neptune and the nearest star: four factors of ten with nothing in them. Chapter 6 crosses it with the parallax.
:::

## The three parts

Part I, Chapters 1 to 5, is the Solar System. It starts with the sky from your window: the turning sky, coordinates, time and the seasons. It goes on to the Earth, the Moon and the Sun, measured with shadows and eclipses, and to the planets and Kepler's laws. It ends with light, telescopes and spectra, the tools for the rest of the book. Part II, Chapters 6 to 9, is the stars. It measures their distances, studies the Sun as a star, sorts the stars on the Hertzsprung-Russell diagram, and follows them to their deaths as white dwarfs, neutron stars and black holes. Part III, Chapters 10 to 13, is the universe. It goes from the Milky Way to the galaxies and the Hubble law, and from there to the Big Bang. It ends close to home again, with the planets of other stars.

## Reading paths

You can read the book in order. The four paths below are shorter.

- The Solar System: Chapters 1 to 4.
- The stars: Chapters 4 to 9.
- Cosmology: Chapters 4 to 6 and 10 to 12. It leads to the milestone, the age of the universe.
- The planets: Chapters 1 to 5 and 13.

The paths of the stars and of cosmology start at Chapter 4. It begins with light, and from Chapters 1 to 3 it needs only the angle on the sky, which it recalls.
