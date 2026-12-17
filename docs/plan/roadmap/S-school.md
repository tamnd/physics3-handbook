# Shelf S: School physics

Shelf S holds the science and physics of school as one sequence of 25 volumes: 7 elementary volumes for school years 1 to 5, 6 middle volumes for years 6 to 8, and 12 high volumes for years 9 to 12. The sequence goes from pushes and pulls, light, sound, heat, magnets and the sky in the first years, through measurement, energy, waves, circuits and space in the middle years, to Newton's laws, fields, quanta, relativity and the cosmos in high school. Two high volumes have a special role: S23 Experiments and Data is a companion that a student reads beside the other high volumes from year 9 on, and S24 and S25 take a strong student to the syllabus of the International Physics Olympiad (IPhO) with school mathematics. The codes follow the order of reading: every prerequisite of a volume has a smaller code. Each volume has one milestone that the reader can show at the end ("I can find g with a pendulum and my phone"). This file decides the volumes, their prerequisites, budgets and chapters, the experiments and the misconceptions of each volume, how a reader finds the first volume, the mathematics that each volume takes from Math 3.0, and how the shelf maps to the curricula of the United States (NGSS and AP), Vietnam (GDPT 2018), the International Baccalaureate, England (A-level) and the IPhO.

## How the shelf works for a self-learner

The design of a volume at each level (voice, size, experiments, figures, check-yourself questions, problems, the note for adults) is in [levels.md](levels.md), and the design of a chapter is in [../40-the-chapter.md](../40-the-chapter.md). This section adds what is special to shelf S.

1. **One sequence of science.** A child meets physics as part of science, together with the Earth and the sky. The elementary and middle volumes therefore include the physical science and the Earth and space science of school (the seasons, the Moon, climate, the solar system), and leave life science and chemistry to other books. From S14 on, the volumes are physics only.
2. **With an adult first, then alone and with friends.** S1 to S3 are read with an adult: the adult reads the text aloud, the child does the activity and answers aloud. From S4 on the child reads alone, and each chapter has a game, a challenge or a "show a friend" activity. Each chapter of S1 to S13 opens with a note for adults (levels.md): the goal of the chapter, the ideas that children often bring, and how to help. Each chapter of S14 to S25 has a note for teachers.
3. **Safety is part of every activity.** In S1 to S7 an activity that needs heat, a sharp tool, a hot drink, glass, a chair to stand on or a small part that a younger child can swallow has the mark "with an adult". These rules hold in every elementary volume: no mains electricity, ever; no button cells or coin cells (a child can swallow them, and they burn the throat); batteries no bigger than AA or 9 V; never look at the Sun, not even with sunglasses; no lasers; no chemicals except food and water. From S8 on each rule comes with its reason, and from S14 on each experiment has a safety box. A class 2 laser pointer (less than 1 mW) appears from S10, always with the rule "never into an eye, never at a person", and with an adult in the middle volumes.
4. **Predict, try, explain.** Every activity starts with "What do you think will happen?", and the reader writes or draws the prediction before the activity. The misconceptions of each volume are named from physics education research, and the activity that tests each one is in the chapter.
5. **The tools grow with the reader.** Elementary volumes use things from the kitchen, the bathroom and the garden: toy cars, balls, ramps of books, cups, ice, magnets, AA batteries, torches. From S8 on the reader uses a phone with the free app phyphox (Staacks and others, 2018) for its sensors, a kitchen scale, a measuring jug and a stopwatch; S11 adds a cheap multimeter; S14 adds video analysis with the free program Tracker. A microcontroller (Arduino or ESP32) with cheap sensors starts in S23, as levels.md says. S23 is read beside the high volumes from year 9 on: each high chapter points to the S23 chapter that teaches the method of its experiment.
6. **Real data from real experiments.** From S8 on most chapters analyse a historic or a modern experiment with its published numbers: Galileo's ramp, Ohm's wires, Millikan's drops, Hubble's galaxies, the Mauna Loa carbon dioxide record. In the elementary volumes the historic experiments are stories with pictures, and the child repeats them at home.
7. **Mathematics from Math 3.0.** A volume uses no mathematics beyond the Math 3.0 school volumes of its grade. The table below names the Math 3.0 volume for each physics volume. Where the catalogue does not list a Math 3.0 volume that a physics volume needs, the section "Proposed changes" says so.
8. **Lean stays hidden.** As levels.md says, the school volumes show no Lean. The build checks the arithmetic of every number in the text and the units of every formula with the units library of Physlib (formerly PhysLean, at github.com/leanprover-community/physlib, on Lean v4.36.0), which has `Physlib/Units` with dimensions and SI units. The high volumes have a few "A computer checked this" boxes. S24 and S25 show more of them, because an olympiad student likes to see a proof checked.
9. **Two languages, one set of numbers.** The volumes are written in English and translated into Vietnamese. Units are SI; the Vietnamese edition uses the decimal comma and the terms of the GDPT 2018 textbooks ("lực", "khối lượng riêng", "cảm ứng điện từ"). The order of topics follows the catalogue, which is close to the US order; the Standards section shows where the Vietnamese programme teaches a topic in another year.

### Where to start

A reader of any age takes the first row whose task they cannot do with confidence, and starts at that volume. Each task takes a few minutes with pencil, paper and things from home. An adult who wants to restart physics often starts at S8 or S14; the first chapter of each volume reviews what the volume needs, and confirms the choice. S12, S13 and S16 are not on the list: read S12 and S13 in grade 8, before S22 needs S13, and S16 in grade 10, before S25 needs it.

| Can you do this without help? | If not, start at |
| --- | --- |
| Show with a toy car three things that a push can do, and say why a rolling ball stops | S1 Pushes and Pulls |
| Say why your shadow is long in the evening, and how the sound of a drum gets to your ear | S2 Light and Sound |
| Say why an ice cube melts in your hand, and why a wool hat keeps your head warm | S3 Hot and Cold |
| Light a torch bulb with one AA battery and two wires, and say which things a magnet picks up | S4 Magnets and Electricity |
| Show with a lamp and a ball why day and night happen and why the Moon changes shape | S5 Earth, Moon and Sky |
| Find the thickness of one page of a book with a ruler, and the volume of a stone with a jug | S6 Measuring the World |
| Lift a heavy book with a ruler and a pencil, and say where to push to make it easiest | S7 Energy and Machines |
| A bicycle goes 900 m in 3 minutes: find its speed in m/s, and draw the forces on a book at rest on a table | S8 Motion and Forces |
| Find the density of a stone with a kitchen scale and a measuring jug, and say why ice floats | S9 Matter and Particles |
| Find how far away a storm is from the time between the flash and the thunder, and where the image in a flat mirror is | S10 Sound and Light Waves |
| Say what happens to two bulbs in series when you add a third bulb, and why | S11 Electricity and Magnetism at School |
| A car speeds up from 0 to 20 m/s in 8 s: find its acceleration and the distance it travels; say why a passenger falls forward when it brakes | S14 Motion and Newton's Laws |
| A cart of 3 kg at 4 m/s hits a cart of 2 kg at rest and sticks: find the speed after and the energy lost | S15 Energy, Momentum and Rotation |
| Find the period of a pendulum 1 m long, and say why astronauts in the space station float | S17 Oscillations, Circular Motion and Gravitation |
| Find where a lens with a focal length of 10 cm makes the image of an object 30 cm away, and the wavelength of a laser from a grating pattern | S18 Waves and Optics |
| A 9 V battery with an internal resistance of 1 Ω drives two 4 Ω resistors in parallel: find the current and the terminal voltage | S19 Electric Circuits |
| Find the force on a wire of 0.2 m with 3 A at right angles to a field of 0.5 T, and say why a magnet falls slowly in a copper pipe | S20 Electric and Magnetic Fields |
| Find the energy of a photon of green light in eV, and what is left of 8 g of iodine-131 after 24 days | S21 Quanta, Atoms and Nuclei |
| Say why muons made high in the air reach the ground, and how Hubble's data show that the universe expands | S22 Relativity and the Cosmos |
| Measure g five times, give the result with its uncertainty, and fit a straight line to data | S23 Experiments and Data (read beside S14 to S22) |
| Solve a problem from a national physics olympiad in mechanics in one hour | S24 Olympiad Physics: Mechanics (after S17) |
| All of the above | M1 Mechanics, E1 Electricity and Magnetism, F1 Estimation, Scaling and Dimensional Analysis |

### The mathematics each volume needs

The physics volumes use only the mathematics of the Math 3.0 school volumes of the same grade (Math 3.0 roadmap, `math3-handbook/docs/plan/roadmap/S-school.md`). The column "Math 3.0 in the catalogue" is the field `math3` of the block; "Math 3.0 used" names the Math 3.0 volumes that teach each tool. A volume reads its Math 3.0 volumes side by side: the elementary volumes need no Math 3.0 volume as a prerequisite, but they use only the counting and measuring that a child learns in the same year.

| Volume | Grades | Math 3.0 in the catalogue | Mathematics the volume uses | Math 3.0 used | Fits the grade? |
| --- | --- | --- | --- | --- | --- |
| S1 | 1, 2 | none | Counting, comparing, lengths in hand spans and blocks | math3:S1, math3:S2 | Yes |
| S2 | 1, 2 | none | Counting, comparing, more and less | math3:S1, math3:S2 | Yes |
| S3 | 2, 3 | none | Reading a scale to 100, picture and bar graphs; "below zero" in words only | math3:S2, math3:S3 | Yes; negative numbers wait for math3:S10 |
| S4 | 3, 4 | none | Counting, tables of yes and no, bar graphs | math3:S3 | Yes |
| S5 | 3, 4 | none | Clock time, lengths of shadows in cm, tables | math3:S2, math3:S4 | Yes |
| S6 | 4, 5 | math3:S4 | Metric units, decimals of a cm and a kg, dividing by 10, 100, 1000, line graphs | math3:S4, math3:S6 | Needs math3:S6 (proposed change 1) |
| S7 | 4, 5 | none | Multiplying to compare turning effects, bar graphs, "how many times" | math3:S3, math3:S4 | Yes |
| S8 | 6, 7 | math3:S9 | Speed as a rate, distance-time graphs, proportion W = mg | math3:S8, math3:S9 | Yes |
| S9 | 6, 7 | none | Density as a rate (mass per volume), decimals, volume of a box | math3:S6, math3:S7, math3:S9 | Needs math3:S9 (proposed change 2) |
| S10 | 7, 8 | none | Speed = distance ÷ time, inverse proportion f = v/λ, angles with a protractor | math3:S7, math3:S9 | Yes, through the closure of S8 |
| S11 | 7, 8 | none | Rearranging V = IR, sums and reciprocals for resistors | math3:S9, math3:S11 | Needs math3:S11 (proposed change 3) |
| S12 | 8 | none | Percent, rates (power), kWh, line graphs and trend lines | math3:S6, math3:S9, math3:S13, math3:S14 | Needs math3:S14 (proposed change 4) |
| S13 | 8 | none | Scale models, powers of ten with positive exponents, angle as a part of 360° | math3:S4, math3:S7, math3:S9 | Yes; Eratosthenes by scale drawing |
| S14 | 9, 10 | math3:S14 | Slopes and areas of motion graphs, the quadratic x = v₀t + at²/2, scientific notation, Pythagoras, similar triangles for slopes | math3:S12, math3:S14, math3:S15 | Needs math3:S15 (proposed change 5); no trigonometry |
| S15 | 10 | math3:S19 | Sine and cosine for components, simultaneous equations for collisions | math3:S14, math3:S19 | Yes |
| S16 | 10 | none | Proportion, the gas laws as graphs, T⁴ | math3:S14, math3:S15 | Yes, through the closure of S15; cooling as "halves in equal times" without e |
| S17 | 11 | none | Radians, sine graphs, T² against r³ as a straight line | math3:S19 | Yes, through the closure of S15 |
| S18 | 11 | none | Sine of an angle (Snell, gratings), small angles, the lens formula, decibels | math3:S17, math3:S18, math3:S19 | Needs math3:S18 for decibels (proposed change 6) |
| S19 | 11 | none | Systems of linear equations (Kirchhoff), reciprocals for parallel resistors, graphs of I against V | math3:S14, math3:S17 | Yes, through the closure of S15 |
| S20 | 11, 12 | math3:S23 | Vectors, exponential decay of RC circuits, rates of change as ΔΦ/Δt | math3:S18, math3:S23 | Yes; no cross product (math3:S23 has none), so the right-hand rule and F = qvB sin θ |
| S21 | 12 | none | Exponentials and half-lives, logarithmic plots, chance of a decay | math3:S18, math3:S21 | Needs math3:S21 for counting statistics (proposed change 7) |
| S22 | 12 | none | Square roots (the Lorentz factor), slopes of data, powers of ten | math3:S12, math3:S14, math3:S18 | Yes |
| S23 | 9, 10, 11, 12 | math3:S22 | Mean, spread, standard deviation, straight-line fits, linearising with logs | math3:S13, math3:S14, math3:S18, math3:S22 | Part III needs math3:S22 at grade 11; parts I and II need only math3:S13 and math3:S14 (proposed change 8) |
| S24 | 11, 12 | math3:S24 | Derivatives and integrals of simple functions, separable first-order equations, vector product, conics, small-angle and Taylor approximations | math3:S23, math3:S24, and the start of math3:N1 | Calculus goes beyond math3:S24 (proposed change 9) |
| S25 | 12 | none | As S24, plus complex phasors and flux integrals over simple shapes | math3:S23, math3:S24 | As S24 (proposed change 9) |

## Summary

| Code | Title | Level | Grades | Prerequisites | Pages | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Pushes and Pulls | elementary | 1, 2 | none | 130 | A push or a pull starts, stops and turns things |
| S2 | Light and Sound | elementary | 1, 2 | none | 130 | Shadows from straight light; sound from things that shake |
| S3 | Hot and Cold | elementary | 2, 3 | S1 | 140 | Heat goes from warm to cold; read a thermometer |
| S4 | Magnets and Electricity | elementary | 3, 4 | S1 | 150 | Build a circuit with a switch; test what a magnet attracts |
| S5 | Earth, Moon and Sky | elementary | 3, 4 | S2 | 150 | Day, night and the Moon's phases with a lamp and a ball |
| S6 | Measuring the World | elementary | 4, 5 | S1 | 160 | Measure length, mass, time and volume in SI units |
| S7 | Energy and Machines | elementary | 4, 5 | S3, S4, S6 | 170 | Levers trade force for distance; energy changes form |
| S8 | Motion and Forces | middle | 6, 7 | S7 | 240 | Speed from graphs; balanced and unbalanced forces |
| S9 | Matter and Particles | middle | 6, 7 | S3, S6 | 220 | The particle model; density; why things float |
| S10 | Sound and Light Waves | middle | 7, 8 | S2, S8 | 240 | The speed of sound measured; reflection and refraction |
| S11 | Electricity and Magnetism at School | middle | 7, 8 | S8 | 240 | Ohm's law measured; an electromagnet and a motor built |
| S12 | Energy, Resources and Climate | middle | 8 | S7, S9 | 220 | A home energy budget; the greenhouse effect from data |
| S13 | Space and the Universe | middle | 8 | S5, S10 | 240 | The seasons; the size of the Earth; the scale of the cosmos |
| S14 | Motion and Newton's Laws | high | 9, 10 | S8 | 320 | Predict motion from forces with Newton's laws |
| S15 | Energy, Momentum and Rotation | high | 10 | S14 | 320 | Solve problems with energy, momentum and torque |
| S16 | Heat and Gases | high | 10 | S12, S15 | 260 | Specific heat, latent heat and the gas laws measured |
| S17 | Oscillations, Circular Motion and Gravitation | high | 11 | S15 | 300 | g from a pendulum; Kepler's third law from gravitation |
| S18 | Waves and Optics | high | 11 | S10, S17 | 320 | The wavelength of light from a CD; lens images predicted |
| S19 | Electric Circuits | high | 11 | S11, S15 | 280 | Any DC circuit solved with Kirchhoff's rules |
| S20 | Electric and Magnetic Fields | high | 11, 12 | S17, S19 | 340 | Fields, potential, induction and the RC time constant |
| S21 | Quanta, Atoms and Nuclei | high | 12 | S18, S20 | 320 | Planck's constant from LEDs; half-life from counts |
| S22 | Relativity and the Cosmos | high | 12 | S13, S21 | 280 | Time dilation from muons; the age of the universe from data |
| S23 | Experiments and Data | high | 9, 10, 11, 12 | S14 | 260 | Every result with its uncertainty; a microcontroller lab |
| S24 | Olympiad Physics: Mechanics | high | 11, 12 | S17 | 380 | Solve IPhO problems in mechanics |
| S25 | Olympiad Physics: Fields, Waves, Heat and Modern Physics | high | 12 | S16, S21, S24 | 400 | Solve IPhO problems in all other parts of the syllabus |

Totals: 25 volumes, 6,210 pages; by level: elementary 7 volumes, 1,030 pages; middle 6 volumes, 1,400 pages; high 12 volumes, 3,780 pages.

The graph has two roots, S1 (forces) and S2 (light and sound). S1 opens heat (S3), magnets and electricity (S4) and measurement (S6), which meet in S7 Energy and Machines; S2 opens the sky (S5). In the middle years S7 opens S8 Motion and Forces and, with S9 Matter and Particles, S12 on energy and climate; S8 opens waves (S10, with S2), electricity (S11) and the high volumes (S14); S5 and S10 meet in S13 Space and the Universe. In high school S14 opens S15 and the companion S23; S15 opens heat (S16, with S9), oscillations and gravitation (S17) and circuits (S19, with S11); S17 opens waves (S18, with S10), fields (S20, with S19) and the olympiad (S24); S18 and S20 meet in S21 Quanta, Atoms and Nuclei, and S13 and S21 meet in S22 Relativity and the Cosmos; S16, S21 and S24 meet in S25. S15 opens the first university volumes M1, F1 and F3, S22 opens F7 History of Physics, and S23 opens F2 Measurement and Uncertainty.

Each volume block has the parts of every shelf (Why read it, Milestone, Chapters, Experiments, Simulations, Sources, Lean, Links). Two parts follow Links on this shelf only, so that the common order stays the same on every shelf: "Misconceptions", the wrong ideas that readers of this age often bring, with the research that found them, and "For adults" (S1 to S13, one note for each chapter: the goal, the ideas children bring, how to help) or "For teachers" (S14 to S25).

## Elementary

### S1 Pushes and Pulls

```yaml
code: S1
title: Pushes and Pulls
slug: pushes-and-pulls
shelf: S
level: elementary
grades: [1, 2]
prereqs: []
math3: []
pages: 130
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** You push a swing and you pull a door every day. In this book you find out what a push or a pull can do: start a thing, stop it, turn it and change its shape. You test each idea with toy cars, balls and ramps, and you say what will happen before you try.

**Milestone.** You can show with a toy car that a push or a pull can start, stop, speed up, slow down or turn a thing, and that a bigger push makes a bigger change.

**Chapters.** 1 Push or pull?: which of the things you do in a day are pushes and which are pulls? The child sorts actions from home and the playground into two groups. 2 Starting and stopping: what makes a still ball roll, and what makes a rolling ball stop? A push or a pull is needed to start a thing and to stop it. 3 A bigger push: does a harder push send a car farther? The child pushes a car with one finger, two fingers and a flick, and counts the floor tiles. 4 Turning: how do you make a rolling ball go round a corner? A push from the side changes the direction. 5 Ramps: which ramp sends a car farthest? Higher ramps send it farther, and a fair test changes one thing at a time. 6 Rough and smooth: why does a car roll farther on the kitchen floor than on a carpet? Rubbing (friction) slows things down, more on rough ground. 7 Squash, stretch and twist: can a push change the shape of a thing? Dough stays squashed, a sponge and a rubber band spring back. 8 Falling: why does a dropped ball go down? The Earth pulls everything down, and a heavy ball and a light ball land together. 9 Pulls without touching: how does a magnet move a paper clip through paper? Some pulls work at a distance. 10 Pushing back: why do you roll backwards when you push a wall on skates? A push always comes with a push back, as in a tug of war. 11 Make a marble run: can you build a run that drops a marble into a cup? The child uses every idea of the book in one design.

**Experiments.** Home activities: (1) a ramp of a board or a tray on a stack of books, with a toy car, and the distance counted in floor tiles or hand spans for 1, 2 and 3 books; (2) a ball rolled on the floor, a towel and a carpet, with the distance in hand spans; (3) two balls of the same size and different weight (a tennis ball and a ball of play dough) dropped together from shoulder height onto a tray, with a second person who listens for one sound or two; (4) a rubber band hung from a hook with a paper cup at the end, and the stretch marked on paper for 1, 2, 3 and 4 coins (with an adult: coins are small parts for a younger brother or sister); (5) a magnet that pulls a paper clip through paper, card, a book and a plate; (6) a tug of war on grass with a soft rope; (7) a balloon rocket on a string between two chairs; (8) a marble run from toilet-roll tubes and tape. Historic experiments as stories: the Apollo 15 hammer and feather drop on the Moon (NASA film, 1971), which the child watches and compares with the drop of a feather and a ball at home; Galileo's story of balls rolled on ramps (1638).

**Simulations.** The child sees no code; the site shows animations that these Go programs draw. `ramp`: a car on a ramp with friction; the check is that the order of the distances for 1, 2 and 3 books is the order that a class of children measures. `drop`: two balls fall side by side, first without air and then with air for a ball and a feather; the check is that the two balls land together within one frame. `springback`: a band stretched by 1 to 4 coins; the stretch grows by the same step for each coin while the band is not overstretched.

**Sources.** Driver, Guesne and Tiberghien (eds.), *Children's Ideas in Science* (1985); Osborne and Freyberg, *Learning in Science: The Implications of Children's Science* (1985); Allen, *Misconceptions in Primary Science* (2010); Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005).

**Lean.** Not shown. The build checks every count in the text and the units of the few numbers (hand spans, coins) with Physlib/Units. There is no physics claim at this level that a proof could add to.

**Links.** Math 3.0: none in the catalogue; the volume uses only the counting and comparing of math3:S1 Numbers to 100 and the lengths of math3:S2, read in the same year. Opens: S3, S4 and S6.

**Misconceptions.** Children often think that a moving thing stops by itself because "its push runs out" (the impetus idea; Watts 1983; Osborne in Osborne and Freyberg 1985), and chapter 6 shows that a ball rolls much farther on a smooth floor. Many think that heavy things fall much faster than light ones (Driver and others 1994), and chapter 8 tests it with two balls of the same size. Many think that a table cannot push, because only living things push (Minstrell 1982); at this age the book only says "the table holds the book up", and S8 returns to it. Many think that a magnet must touch to pull, or that the Earth's pull needs air (Bar, Zinn and Rubin 1997); chapters 8 and 9 test both.

**For adults.** 1 The goal is the two words push and pull; children often say that a thing moves "because it wants to", so ask "what pushed it, or what pulled it?". 2 The goal is that starting and stopping both need a push or a pull; children think that stopping happens by itself, so ask "what stopped it?" and point at the floor. 3 The goal is "bigger push, bigger change"; children count carelessly, so count the tiles together. 4 The goal is that a push from the side turns a thing; let the child try to make a ball turn without touching it. 5 The goal is a fair test; children change two things at once, so ask "what did you change?". 6 The goal is friction as a push against the motion; children think a carpet is "sticky", which is a good start. 7 The goal is that pushes change shapes; children may say a sponge is "strong", so ask what happens when you let go. 8 The goal is that the Earth pulls everything down and that weight does not change the time of a fall; children expect the heavy ball to win, so let them predict aloud first. 9 The goal is a pull at a distance; children think the magnet must touch, so slide paper between them. 10 The goal is that pushes come in pairs; children think the wall does nothing, so let them feel the skates roll back. 11 The goal is to plan, try and change; praise the second try, not only the success.

### S2 Light and Sound

```yaml
code: S2
title: Light and Sound
slug: light-and-sound
shelf: S
level: elementary
grades: [1, 2]
prereqs: []
math3: []
pages: 130
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** You see because light gets into your eyes, and you hear because something shakes. In this book you make shadows, look in mirrors, build a string telephone and a rubber-band guitar, and find out how light and sound travel to you.

**Milestone.** You can explain a shadow with light that goes in straight lines, say that you see a thing when light from it comes into your eyes, and show that every sound comes from a thing that shakes.

**Chapters.** Part I, Light. 1 Light and dark: can you see in a room with no light at all? Things are seen only when light comes from them into the eye. 2 Where light comes from: what gives light and what only sends it on? The Sun, lamps and fire give light; the Moon and a book send it on. 3 Shadows: why does your shadow have your shape? Light goes in straight lines and an object blocks it. 4 Long and short shadows: why is your shadow long in the evening? A low lamp makes a long shadow. 5 See-through or not: what lets light through? Clear, cloudy and solid materials. 6 Mirrors: why do you see yourself in a spoon? Shiny things send light back. Part II, Sound. 7 Shaking makes sound: what moves when a drum sounds? Rice on a drum, a ruler on a table, a hand on your throat. 8 High and low, loud and soft: how do you make a higher note? Shorter, tighter and faster shaking. 9 Sound travels: how does a sound get through a wall or a string? Sound goes through air, water, wood and string. 10 Sending messages: how did people talk far away before phones? Drums, lights and a string telephone; the child sends a coded message with a torch.

**Experiments.** Home activities: (1) a dark box with a small hole and a toy inside, to show that nothing is seen without light; (2) shadow puppets with a torch, and a shadow stick in the garden marked at three times of the day; (3) a torch shone at a glass of water, baking paper and a book to sort the materials; (4) mirror writing, and a periscope from a milk carton and two small plastic mirrors (with an adult: the carton is cut with scissors); (5) rice grains on cling film over a bowl, with a pan banged near it; (6) a ruler pressed on a table edge and plucked at different lengths; (7) a rubber-band guitar on a box; (8) water glasses tapped with a spoon at different water levels; (9) a string telephone from two paper cups; (10) an ear on a table while a friend scratches the far end. Historic experiments as stories: Ibn al-Haytham and the camera obscura (about 1020), which the child builds from a shoe box (with an adult for the cutting; never point it at the Sun); signal fires and drums as long-distance messages. Safety for the whole volume: never look at the Sun, not even through dark glass; no lasers; no loud sounds near the ear.

**Simulations.** The child sees no code; the site shows animations drawn by these Go programs. `shadow`: a lamp, a stick and the ground; the check is that the length of the shadow follows the straight line from the lamp past the top of the stick. `mirror`: rays from a toy to a flat mirror and to the eye; the check is that each angle of reflection equals the angle of incidence. `string-phone`: a wave on a string between two cups, slack and tight; the check is that the wave reaches the far cup only when the string is tight in the model.

**Sources.** Driver, Guesne and Tiberghien (eds.), *Children's Ideas in Science* (1985), chapter on light by Guesne; Allen, *Misconceptions in Primary Science* (2010); Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005); Harlen and Qualter, *The Teaching of Science in Primary Schools* (6th edition, 2014).

**Lean.** Not shown. The build checks the counts in the text and the arithmetic of the shadow lengths in the figures; nothing more to check at this level.

**Links.** Math 3.0: none in the catalogue; the volume uses the counting and comparing of math3:S1 and math3:S2. Opens: S5 and S10.

**Misconceptions.** Many children, and many adults, think that the eye sends something out to see (extramission; Winer and others 2002), and that light "stays" around a lamp instead of travelling (Guesne 1985); chapter 1 uses the dark box to test both. Many think that a shadow is a thing that the object makes or leaves, like a reflection (Driver and others 1994); chapter 3 shows the shadow as the place where light is missing. Many think that the Moon gives its own light; chapter 2 sorts sources from reflectors and S5 returns to it. Many think that sound cannot go through solids, or that loud means high (Watt and Russell 1990, in the Primary SPACE project; Driver and others 1994); chapters 8 and 9 test both.

**For adults.** 1 The goal is "light from the thing into the eye"; children often say "I see because I look", so ask where the light went in the dark box. 2 The goal is sources and reflectors; children think a mirror or the Moon makes light, so try a mirror in a dark room. 3 The goal is the shadow as missing light; ask the child to draw the line from the torch past the edge of the hand. 4 The goal is shadow length and lamp height; let the child move the torch, not the object. 5 The goal is three kinds of material; children sort by colour, so ask "does light come through?". 6 The goal is that shiny things send light back; ask what the mirror shows and why it is "the wrong way round". 7 The goal is "sound comes from shaking"; children think sound is made by the hitting, so watch the rice after the hit. 8 The goal is high and low, loud and soft as two different things; children mix them, so play a quiet high note and a loud low note. 9 The goal is that sound travels through things; children think walls stop all sound, so let them listen through a table. 10 The goal is a code that a friend can read; let the child invent it and test it on you.

### S3 Hot and Cold

```yaml
code: S3
title: Hot and Cold
slug: hot-and-cold
shelf: S
level: elementary
grades: [2, 3]
prereqs: [S1]
math3: []
pages: 140
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Ice melts in your hand and soup cools on the table. In this book you find out how warm things warm cold things, why a coat keeps you warm, and how to read a thermometer. You race ice cubes, build a cup that keeps a drink cold, and make frost on a can.

**Milestone.** You can read a thermometer, say that heat goes from the warmer thing to the colder thing until they are equally warm, and pick a material that keeps an ice cube from melting longest.

**Chapters.** 1 Warm and cold: can your hand tell how cold a thing is? A metal spoon and a wooden spoon in the same room feel different but are equally warm. 2 The thermometer: how do you measure "how warm"? Reading the scale in degrees Celsius, and the temperatures of a day, of your body and of a fridge. 3 Warming up: what happens to cold milk in a warm room? It warms until it is as warm as the room. 4 Cooling down: why does hot cocoa get cold but never colder than the room? Heat goes from the warmer thing to the colder thing. 5 Melting and freezing: what makes ice turn to water and back? Ice melts when it gets heat and water freezes when it loses heat. 6 The ice cube race: which place melts an ice cube fastest? Hands, metal, wood, sun and shade. 7 Keeping warm, keeping cold: why does a coat keep you warm? A coat makes no heat; it slows the heat that leaves you, and the same coat keeps ice cold. 8 Sun and shade: why is the black car hotter than the white car? Sunlight warms things, dark things more. 9 Water in the air: where does the water on a cold can come from? Water from the air condenses on cold things, and puddles dry by evaporation. 10 Below zero: how cold is a winter night? Temperatures below 0 °C as "degrees below zero", and frost.

**Experiments.** Home activities: (1) a metal spoon, a wooden spoon and a plastic spoon from the same drawer, touched and then measured with a kitchen thermometer; (2) a glass of cold milk and a cup of warm tap water left on the table and measured every 10 minutes, as a picture graph (with an adult: no water hotter than the hand can hold); (3) ice cubes on a metal tray, a wooden board, a plate and in a hand, with the melting time in minutes; (4) "keep the ice cube": cups wrapped in wool, foil, newspaper and nothing, with the cube that lasts longest as the winner; (5) two cans painted black and white in the sun, with a thermometer in each; (6) a can with ice and salt, stirred, which gets frost on the outside (with an adult: the salty ice is colder than a freezer and can hurt skin); (7) a wet cloth outside in sun and in shade, and the time to dry; (8) a jar of water in the freezer, with the level marked before and after. Historic experiments as stories: Galileo's air thermometer (about 1593); Fahrenheit and Celsius and their scales (1724, 1742); the ice houses that kept ice through summer with straw. Safety: no boiling water, no stove and no oven for the child; an adult pours anything warmer than the hand.

**Simulations.** The child sees no code; the site shows animations drawn by these Go programs. `cooling`: a hot cup in a room; the check is that the temperature falls fast at first and then slowly towards the room temperature, never below it. `ice-race`: ice on metal and on wood with heat flowing from the surface; the check is that the cube on metal melts first, as children find. `coat`: a warm body with and without a layer; the check is that the layer slows the flow and adds no heat.

**Sources.** Erickson, "Children's conceptions of heat and temperature", *Science Education* (1979); Allen, *Misconceptions in Primary Science* (2010); Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005), the probes on mittens and on ice cubes; Harlen and Qualter, *The Teaching of Science in Primary Schools* (6th edition, 2014).

**Lean.** Not shown. The build checks the readings and times in the text and the units (°C, minutes) with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the volume uses reading a scale to 100 and picture and bar graphs (math3:S2, math3:S3). Temperatures below zero are words only ("5 degrees below zero"); negative numbers come in math3:S10. Opens: S7 and S9.

**Misconceptions.** Children often think that a coat or a mitten makes heat (Watson and Konicek 1990), and chapter 7 puts a thermometer in an empty mitten overnight. They think that metal is colder than wood in the same room (Erickson 1979; Driver and others 1994), and chapter 1 measures both. They think that cold flows into things as a substance of its own (Erickson 1979), and the book always speaks of heat going out. They think that the water on a cold can leaks through the can (Osborne and Cosgrove 1983), and chapter 9 uses a dry can and coloured water to test it. Many mix heat and temperature (Wiser and Carey 1983; Lewis and Linn 1994); the book uses "how warm" for temperature and "heat" for what moves, and S9 and S16 make the difference exact.

**For adults.** 1 The goal is that the hand is a poor thermometer; children say "metal is cold", so measure both spoons together. 2 The goal is reading a scale; children read the number above or below the line, so read it together at eye level. 3 The goal is "warms until it is as warm as the room"; ask the child to predict the last reading. 4 The goal is the direction of heat flow; children say "the cold goes into the cocoa", so ask "where does the heat go?". 5 The goal is melting and freezing as heat in and heat out; children say ice "disappears", so weigh nothing, just keep the water in a cup. 6 The goal is a fair race; check that the cubes are the same size. 7 The goal is that a coat slows heat; children are sure the coat is warm, so put a thermometer inside a coat on a chair. 8 The goal is that sunlight warms dark things more; children think colour is only for looks, so feel the two cans. 9 The goal is condensation from the air; children think the can leaks, so use coloured water inside. 10 The goal is temperatures below zero as words; children may think nothing is colder than ice, so read a weather report together.

### S4 Magnets and Electricity

```yaml
code: S4
title: Magnets and Electricity
slug: magnets-and-electricity
shelf: S
level: elementary
grades: [3, 4]
prereqs: [S1]
math3: []
pages: 150
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Magnets hold notes on the fridge, and electricity lights your room. In this book you find out what magnets pull, how a compass finds north, and how to make a bulb light with a battery and two wires. At the end you build a switch, a buzzer game and a magnet that you can turn on and off.

**Milestone.** You can build a circuit with an AA battery, a bulb or an LED and a switch, say why it needs a complete loop, sort materials into conductors and insulators, and say which things a magnet attracts.

**Chapters.** Part I, Magnets. 1 What does a magnet pull?: is every metal attracted? Iron and steel are, aluminium, copper and coins of most other metals are not. 2 Two ends: why do two magnets sometimes push apart? North and south poles; like poles push, unlike poles pull. 3 Through things: does the pull go through paper, water and your hand? Magnetic pull at a distance through many materials. 4 The compass: how does a needle find north? A floating magnetized needle, and the Earth as a giant magnet. Part II, Static electricity. 5 Balloon tricks: why does a rubbed balloon stick to a wall? Charges from rubbing, and pushes and pulls between charges. Part III, Circuits. 6 Light a bulb: how many ways can you connect one battery, one bulb and two wires? Only a complete loop works. 7 Conductors and insulators: which things let electricity through? A tester with a bulb or an LED. 8 Switches: how does a switch turn a light off? A switch opens and closes the loop. 9 More bulbs, more batteries: what happens with two bulbs, or two batteries? Brighter and dimmer, as a first look. 10 Electricity can be dangerous: why are sockets different from batteries? Mains electricity can kill; batteries of 1.5 V are safe. 11 Magnets from electricity: can a wire make a magnet? A coil on a nail with an AA battery picks up paper clips. 12 Build a game: can you build a steady-hand buzzer game? A wire loop, a battery and a buzzer.

**Experiments.** Home activities: (1) magnet fishing: a magnet on a string and a box of things to sort; (2) a bar magnet and paper clips with paper, card and water in between; (3) a floating compass: a sewing needle stroked 30 times with a magnet and floated on a cork in a bowl of water (with an adult: the needle is sharp); (4) a balloon rubbed on hair that picks up bits of paper and bends a thin stream of tap water; (5) one AA battery, two wires with crocodile clips and a torch bulb or an LED, and the four ways to connect them; (6) a conductor tester from the same circuit, used on a spoon, a pencil lead, a coin, foil, plastic, wood and water with salt; (7) a switch from a paper clip and two drawing pins on card; (8) a lemon battery from two lemons, copper coins and galvanized nails that lights a red LED (with an adult: a knife cuts the lemon, and nobody eats the lemon after); (9) an electromagnet from a steel nail, 50 turns of insulated wire and one AA battery, for 10 seconds at a time (with an adult: the wire and the battery get warm); (10) a steady-hand game with a wire loop and a buzzer. Historic experiments as stories: William Gilbert's small Earth magnet, the "terrella" (1600); Benjamin Franklin and the kite (1752), with the warning that it was very dangerous and that some people died repeating similar experiments; Ørsted's compass near a wire (1820). Safety for the whole volume: never touch a socket or anything that plugs in; no button or coin cells; at most two AA batteries; disconnect a wire that gets warm.

**Simulations.** The child sees no code; the site shows animations drawn by these Go programs. `circuit-play`: a drag-and-drop circuit with a battery, bulbs, wires and a switch; the check is that a bulb lights only when it is in a closed loop with the battery, for all wirings of up to 6 parts. `compass-field`: compass needles around a bar magnet; the check is that each needle lies along the field of the magnet's two poles. `balloon`: charged balloon and paper bits; the check is that the paper moves only when the balloon is near.

**Sources.** Osborne and Freyberg, *Learning in Science* (1985), chapter on electric current; Allen, *Misconceptions in Primary Science* (2010); Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005); Gilbert, *De Magnete* (1600), for the pictures of the terrella.

**Lean.** Not shown. The build checks the counts in the text and the voltages (1.5 V, 3 V) with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the volume uses counting, tables of yes and no, and bar graphs (math3:S3). Opens: S7.

**Misconceptions.** Children often think that a single wire from the battery to the bulb is enough, or that current comes from both ends of the battery and "clashes" in the bulb (Osborne 1983; Shipstone 1984); chapter 6 lets the child try every wiring. Many think that a magnet attracts every metal, or that bigger magnets are always stronger (Driver and others 1994; Barrow 1987); chapters 1 and 3 test both. Many think that the Earth's magnetic pull is gravity (Bar, Zinn and Rubin 1997); chapter 4 shows that a compass turns but does not fall. Some think that the bulb uses up the electricity so that less comes back (Shipstone 1984); the book only says "the bulb uses the energy, the current goes round", and S11 measures it.

**For adults.** 1 The goal is that only some metals are magnetic; children think "metal sticks", so test a drink can. 2 The goal is two poles; children think the middle is strongest, so hang paper clips along a bar magnet. 3 The goal is pull at a distance; let the child count sheets of paper until the clip falls. 4 The goal is the Earth as a magnet; children think the needle points to the North Pole "because it is cold", so check the compass far from metal. 5 The goal is charges from rubbing; children call it "sticky", so ask what changed after rubbing. 6 The goal is the closed loop; let the child try wrong ways first, and ask "where does it go round?". 7 The goal is conductors and insulators; children think all metal-looking things conduct, so test a pencil lead and a painted can. 8 The goal is a switch as a gap; let the child find the gap with a finger. 9 The goal is a first look at brightness; do not explain yet, ask for a prediction and a reason. 10 The goal is safety; say clearly that batteries are safe and sockets are not, and why the two are different. 11 The goal is a magnet made by current; children think the nail is "charged", so show it is magnetic only while the battery is on. 12 The goal is to build and fix; when the game fails, ask "where is the loop broken?".

### S5 Earth, Moon and Sky

```yaml
code: S5
title: Earth, Moon and Sky
slug: earth-moon-and-sky
shelf: S
level: elementary
grades: [3, 4]
prereqs: [S2]
math3: []
pages: 150
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Every day the Sun moves across the sky, and every month the Moon changes shape. In this book you watch the sky, keep a Moon diary, and use a lamp and a ball to explain what you see. You find the planets, the brightest stars and the patterns that people have named.

**Milestone.** You can show with a lamp and a ball why day and night happen and why the Moon has phases, and you can find the Moon, two planets and three constellations in the sky with a star chart.

**Chapters.** 1 The Sun's path: where is the Sun in the morning, at noon and in the evening? A shadow stick records the path of the Sun in one day. 2 Day and night: why does the Sun rise and set? The Earth turns once each day; a lamp and a globe show it. 3 Is the Earth flat?: how can you tell that the Earth is round? Ships over the horizon, the round shadow on the Moon in an eclipse, and photographs from space. 4 Down is everywhere: why do people in Australia not fall off? Down means towards the centre of the Earth. 5 The Moon diary: how does the Moon change in a month? The child draws the Moon every clear evening for a month. 6 Phases with a lamp: why does the Moon change shape? Half of the Moon is always lit, and from the Earth you see different parts of the lit half. 7 Eclipses: why does the Moon sometimes go dark? Shadows of the Earth and the Moon. 8 The year: why does the Sun's path change from summer to winter? A shadow stick in two seasons; the full reason waits for S13. 9 The planets: which "stars" move among the others? The planets of the solar system, with a scale model on a pavement. 10 Star patterns: how do you find the Pole Star or the Southern Cross? Constellations, a star chart and a planisphere. 11 Seeing more: what did the first telescopes show? Galileo's Moon and the moons of Jupiter, and binoculars at home.

**Experiments.** Home activities: (1) a shadow stick (a pencil in clay on card in the sun), with the tip of the shadow marked every hour on one day, and again a few months later; (2) a Moon diary for one month with the date, time, direction and drawing; (3) the phases of the Moon with a lamp, a ball on a pencil and the child's head as the Earth in a dark room (with an adult: a lamp without a shade gets hot); (4) an eclipse model with the same lamp, a ball and a small bead; (5) a solar system on a pavement or a long road, with the planets at the right distances from a football Sun, and the sizes given as seeds and grains; (6) a planisphere made from a printed template, used outside on a clear night (with an adult, at night); (7) Jupiter's four big moons with ordinary binoculars held still against a wall, drawn on three nights; (8) the time of sunset each week for a month, from the child's own watching. Historic data: Galileo's drawings of Jupiter's moons in Sidereus Nuncius (1610), which the child compares with their own drawings; the times of sunrise and sunset for the child's town from the US Naval Observatory Astronomical Applications tables. Safety for the whole volume: never look at the Sun, with or without glasses, binoculars or a telescope; the shadow stick is the safe way to watch it.

**Simulations.** The child sees no code; the site shows animations drawn by these Go programs. `sun-path`: the Sun's path for any town and date; the check is the time of local noon and the day length against the USNO tables for three towns. `moon-phase`: the lit part of the Moon seen from the Earth for each day of a month; the check is the dates of the full and new Moons of 2026 against published tables. `scale-walk`: the solar system at the scale of the pavement model; the check is that the distances are the real orbit sizes divided by the same number.

**Sources.** Rey, *The Stars: A New Way to See Them* (1952); Rey, *Find the Constellations* (1954); Vosniadou and Brewer, "Mental models of the earth", *Cognitive Psychology* (1992); Plait, *Bad Astronomy* (2002).

**Lean.** Not shown. The build checks the scale model numbers (each planet distance divided by the same factor) and the times in the text.

**Links.** Math 3.0: none in the catalogue; the volume uses clock time, lengths of shadows in cm and tables (math3:S2, math3:S4), and the pavement model uses division by one large number, which the book does for the child in a table. Opens: S13.

**Misconceptions.** Many children believe that the Earth is flat, or hollow with people inside, or a ball with people only on top (Nussbaum and Novak 1976; Vosniadou and Brewer 1992); chapters 3 and 4 work on this. Many think that the Moon's phases come from the Earth's shadow (Baxter 1989; Trundle, Atwood and Christopher 2002); chapter 6 shows that the shadow of the Earth gives eclipses, not phases. Many think that the Sun goes round the Earth or "goes to sleep" behind hills at night (Vosniadou and Brewer 1994). Many think that summer comes because the Earth is closer to the Sun (Schneps and Sadler 1987, *A Private Universe*); chapter 8 only plants the question, and S13 answers it. Many think that the Moon is out only at night (Baxter 1989); the Moon diary includes daytime Moons.

**For adults.** 1 The goal is the Sun's path as a pattern; children say "the Sun moves", which is fine for now. 2 The goal is that the Earth turns; children believe the Sun moves round the Earth, so let them be the Earth and turn by the lamp. 3 The goal is evidence for a round Earth; ask "how could you check?" before you show photos. 4 The goal is "down is towards the centre"; children draw people only on the top of the globe, so stick small figures all round it. 5 The goal is a month of careful watching; help with the time and the direction, not the drawing. 6 The goal is the half-lit Moon; children say the Earth's shadow makes phases, so ask where the Earth's shadow points in the model. 7 The goal is eclipses as shadows; ask why there is no eclipse every month, and accept "the Moon goes above or below". 8 The goal is a question to keep; do not give the tilt answer yet. 9 The goal is the size of space; walk the model together and let the child feel the distances. 10 The goal is to find patterns with a chart; go out together on a clear night, away from lights. 11 The goal is to see what Galileo saw; hold the binoculars steady on a wall or a fence.

### S6 Measuring the World

```yaml
code: S6
title: Measuring the World
slug: measuring-the-world
shelf: S
level: elementary
grades: [4, 5]
prereqs: [S1]
math3: [math3:S6]
pages: 160
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Scientists measure everything: how long, how heavy, how much and how fast. In this book you learn to measure like a scientist, with the right tool and the right unit. You measure the thickness of a page, the mass of a grain of rice and the beat of your heart, and you find out why everyone in science uses the same units.

**Milestone.** You can measure a length, a mass, a time, a volume and a temperature with the right tool and SI unit, measure a tiny thing by measuring many of them together, and say how sure you are of a measurement.

**Chapters.** 1 Why measure?: whose foot is the right foot? Hand spans and feet differ, so people agreed on standard units. 2 Length: how long is your room in metres? Rulers, tape measures, centimetres and millimetres. 3 Very small and very large: how thick is one page? Measure 100 pages and divide; how far is your school? Steps and maps. 4 Mass: how heavy is an apple in grams? A homemade balance and a kitchen scale. 5 Volume: how much water fills a cup? Millilitres and litres, and the volume of a stone by the water it pushes up. 6 Time: how long is a minute? Clocks, a water clock, a pendulum and the phone stopwatch. 7 Temperature, again: how warm is the water in the pond? Thermometers in °C, from S3, now with care for reading errors. 8 Measure again: why do three measurements of the same thing differ? Repeats, the middle value, and how sure you are. 9 Tables and graphs: how do you show what you measured? Tables, bar graphs and line graphs. 10 The metric system: why is 1 kilometre 1000 metres? The SI and its prefixes. 11 Measuring for a reason: how much did a bean plant grow in a week? A whole investigation, from a question to a graph.

**Experiments.** Home activities: (1) the length of a table in hand spans by three people, then in centimetres; (2) the thickness of a page from 100 pages, and the mass of one grain of rice from 100 grains on a kitchen scale; (3) a balance from a coat hanger and two cups, used with coins; (4) the volume of a stone or a toy in a measuring jug; (5) a water clock from a plastic bottle with a small hole (with an adult: the hole is made with a hot needle or a drill), checked against a phone stopwatch; (6) a pendulum from string and a washer, with the time for 10 swings; (7) a reaction-time test with a dropped ruler, read from a table; (8) a bean plant measured each day for two weeks, as a line graph; (9) the temperature of tap water, fridge water and garden water. Historic measurements as stories: the metre from the survey of Delambre and Méchain (1792 to 1798); the kilogram cylinder in Paris and the new definition of the SI in 2019 (BIPM, *The International System of Units*, 9th edition, 2019).

**Simulations.** The child sees no code; the site shows tools drawn by these Go programs. `ruler-read`: a zoomable ruler with objects to measure; the check is that every answer in the book agrees with the drawn object within half a millimetre. `many-to-one`: a stack of N pages or grains with a total; the check is that the total divided by N gives the single value used in the text. `pendulum-clock`: a pendulum with adjustable length; the check is that 10 swings of a 25 cm pendulum take about 10 s, as the child measures.

**Sources.** BIPM, *The International System of Units (SI)*, 9th edition (2019), the brochure for adults; Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005); Harlen and Qualter, *The Teaching of Science in Primary Schools* (6th edition, 2014); Alder, *The Measure of All Things* (2002), for the story of the metre.

**Lean.** Not shown. The build checks every unit conversion in the text (mm, cm, m, km; g, kg; mL, L) with Physlib/Units, and every division of a total by a count.

**Links.** Math 3.0: math3:S4 Big Numbers (multiplying and dividing by 10, 100 and 1000; kg, litres and km). The volume also uses decimals such as 12.5 cm and line graphs, which are in math3:S6 Decimals and Percent (grades 4 and 5); see proposed change 1. Opens: S7 and S9.

**Misconceptions.** Children often start a ruler reading at 1 instead of 0, or count the marks instead of the spaces (Driver and others 1994; the same error is common in mathematics education); chapter 2 uses a broken ruler to test it. Many think that a measurement made twice must give the same number, and that a different number means a mistake (Allie and others 1998, for older students; Buffler, Allie and Lubben 2001); chapter 8 shows that repeats differ and that the spread tells you how sure you are. Many think that a heavier object has a bigger volume, or that big things are heavy (Smith, Carey and Wiser 1985); chapters 4 and 5 compare a big sponge and a small stone. Many think that time is measured only by clocks; chapter 6 makes clocks from water and pendulums.

**For adults.** 1 The goal is why people need standard units; let each person measure with their own foot first. 2 The goal is careful reading of a ruler; watch for a start at 1 instead of 0. 3 The goal is the "many to find one" trick; let the child invent it before you show it. 4 The goal is mass with a balance and a scale; children think big means heavy, so weigh a balloon and a coin. 5 The goal is volume by water pushed up; children think a heavy stone pushes up more water than a light stone of the same size, so try both. 6 The goal is that anything that repeats can be a clock; ask the child to design one. 7 The goal is careful reading at eye level; read the same thermometer from above and from the side. 8 The goal is that repeats differ; praise honest numbers that do not agree. 9 The goal is a clear graph; ask "what does a reader need to know?". 10 The goal is the logic of prefixes; let the child find kilo, centi and milli on packages. 11 The goal is a full investigation; let the child choose the question.

### S7 Energy and Machines

```yaml
code: S7
title: Energy and Machines
slug: energy-and-machines
shelf: S
level: elementary
grades: [4, 5]
prereqs: [S3, S4, S6]
math3: []
pages: 170
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** A lever lets you lift a heavy box, and a battery runs a toy car. In this book you find out how simple machines make work easier, and how energy moves from food, batteries, wind and sunlight into motion, light, sound and heat. You build a lever, a pulley, a rubber-band car, a balloon rocket and a solar oven.

**Milestone.** You can show that a lever or a pulley lets a small force lift a big load by moving farther, and you can follow the energy in a toy from its source to the places where it ends, including the heat that always comes out.

**Chapters.** Part I, Machines. 1 The lever: how can a child lift an adult on a seesaw? The balance rule: a bigger load closer to the pivot balances a smaller load farther away. 2 Three kinds of levers: why are scissors, a wheelbarrow and tweezers different? Where the pivot, the load and the effort are. 3 Wheels and axles: why is a door handle easier to turn than its spindle? A wheel is a lever that goes round. 4 Pulleys: how did builders lift stones? One fixed pulley turns the force; two pulleys halve it, and you pull twice as far. 5 Ramps and screws: why do roads zigzag up mountains? A longer slope needs a smaller push. 6 Gears: why does a bicycle have gears? Big and small wheels trade turns for force. Part II, Energy. 7 What is energy?: what do a moving car, a stretched band and a battery have in common? They can make things happen. 8 Stored energy: where is the energy in a wound-up toy? Springs, rubber bands, raised things, food and fuel. 9 Energy on the move: how does a battery light a bulb? Energy goes from place to place by pushes, electricity, light, sound and heat. 10 Energy from the Sun: where does the energy in your breakfast come from? Plants store sunlight, and wind and rain come from the Sun too. 11 Where does it go?: why does a bouncing ball stop? Energy spreads out as heat and sound; it is never used up, but it becomes less useful. 12 Build a machine: can you build a car that travels 3 metres on one rubber band? A design project with every idea of the book.

**Experiments.** Home activities: (1) a ruler balanced on a pencil with coins at different places, to find the balance rule; (2) a nutcracker, scissors and tongs sorted into the three classes; (3) pulleys from cotton reels on coat hangers, with a bag of coins lifted by one and by two pulleys and the string pulled measured; (4) a toy car pulled up a ramp of books with a rubber-band force meter, at two slopes; (5) bicycle gears counted and the turns of the back wheel for one turn of the pedals; (6) a rubber-band car from a box, straws and bottle caps; (7) a balloon rocket on a string, timed over 3 m; (8) a ball dropped from 1 m and its bounce heights measured against a wall; (9) a pizza-box solar oven that melts chocolate (with an adult: the food and the foil get hot); (10) a pinwheel turned by breath and by a fan, which lifts a paper clip on a thread. Historic machines as stories: Archimedes and the lever ("give me a place to stand", told as a legend); the pulleys of medieval cranes; James Joule's falling weights that warm water (1845 to 1850), told with a picture and no formula. Safety: the solar oven only with an adult; no flames, no hot glue gun without an adult.

**Simulations.** The child sees no code; the site shows animations drawn by these Go programs. `seesaw`: loads at positions on a lever; the check is that the lever balances exactly when load times distance is the same on both sides, in every example of the book. `pulley`: one to four pulleys; the check is that force times distance pulled stays the same for each setup. `bounce`: a ball that loses a fixed fraction of its energy at each bounce; the check is that the bounce heights match the shape of the child's measurements, falling by about the same fraction each time.

**Sources.** Macaulay, *The Way Things Work Now* (2016); Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapters on energy; Allen, *Misconceptions in Primary Science* (2010); Keeley, Eberle and Farrin, *Uncovering Student Ideas in Science*, volume 1 (2005).

**Lean.** Not shown. The build checks the balance rule in every lever example (load times distance on both sides) and the arithmetic of the pulley and gear numbers.

**Links.** Math 3.0: none in the catalogue; the closure through S6 gives math3:S4. The volume uses multiplication to compare turning effects, "how many times", and bar graphs (math3:S3, math3:S4). No formula is written; the balance rule is a sentence. Opens: S8 and S12.

**Misconceptions.** Children often think that a machine gives you energy for free, or that a lever makes the work smaller (Driver and others 1994); chapter 4 measures how far you pull. Many think that energy is a fuel or a substance that is used up and disappears (Solomon 1983; Watts 1983 on energy frameworks); chapter 11 follows the energy of a bouncing ball into heat and sound. Many think that only living or moving things have energy (Watts 1983); chapter 8 shows energy stored in a raised book. Many think that batteries store electricity rather than energy (Shipstone 1984); chapter 9 uses the word energy for what the battery gives.

**For adults.** 1 The goal is the balance rule; let the child find it with coins before you say it. 2 The goal is to see pivot, load and effort; ask the child to point to each on a tool. 3 The goal is a wheel as a lever; let the child turn a door handle by its spindle. 4 The goal is "less force, more pulling"; children think a pulley is magic, so measure the string. 5 The goal is the ramp trade; ask why roads zigzag. 6 The goal is gears as levers that turn; count the teeth together. 7 The goal is energy as "can make things happen"; children think only people have energy, so list things that move. 8 The goal is stored energy; let the child wind a toy and feel the spring. 9 The goal is energy moving from place to place; ask "where did it come from, and where did it go?". 10 The goal is the Sun as the source of most energy on Earth; follow a sandwich back to the Sun. 11 The goal is that energy spreads out and becomes less useful; children say "the energy is gone", so feel a warm ball after many bounces. 12 The goal is to design, test and improve; keep a record of each try.

## Middle

### S8 Motion and Forces

```yaml
code: S8
title: Motion and Forces
slug: motion-and-forces
shelf: S
level: middle
grades: [6, 7]
prereqs: [S7]
math3: [math3:S9]
pages: 240
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Everything that moves has a speed, and every change of motion has a cause. In this book you measure speeds with a stopwatch and your phone, draw graphs of your own walks, and find the forces that start, stop and steer things. You find the first laws of physics in your own data.

**Milestone.** You can find a speed from a distance-time graph that you recorded yourself, draw the forces on an object as arrows, and predict whether the object speeds up, slows down or keeps its motion from the balance of the forces.

**Chapters.** Part I, Motion. 1 Where and when: how do you say exactly where a thing is? Position from a reference point, and time from a start. 2 Speed: who is faster, a cyclist or a runner? Speed as distance divided by time, in m/s and km/h. 3 Distance-time graphs: can you walk a graph? The slope of the line is the speed. 4 Changing speed: what does a graph of a car at a red light look like? Speeding up and slowing down, and speed-time graphs. Part II, Forces. 5 Forces as arrows: how big is a push? Forces have a size in newtons and a direction, measured with a force meter. 6 Balanced forces: what holds a book on a table? The table pushes up as hard as the Earth pulls down. 7 Unbalanced forces: what changes the motion of a puck on ice? An unbalanced force changes speed or direction; with no force, motion goes on. 8 Friction: why do shoes grip? Friction depends on the surfaces and on how hard they press. 9 Air and water resistance: why does a parachute work? Drag grows with speed until it balances weight. 10 Gravity and weight: would you weigh less on the Moon? Weight is the pull of gravity, W = mg; mass stays the same. 11 Springs: how does a spring scale work? The stretch is proportional to the force, Hooke's law, found from data. 12 Pairs of forces: who pushes harder when a truck hits a fly? Forces come in equal and opposite pairs. 13 Safe roads: why does a car need 75 m to stop at 100 km/h? Reaction distance and braking distance, seat belts and crumple zones.

**Experiments.** One in each section; the main ones: (1) a walk along a tape measure with a friend who calls the time every 5 s, plotted as a distance-time graph, then repeated with the phyphox accelerometer; (2) a toy car filmed with a phone at 30 frames per second against a ruler, frame by frame; (3) a force meter from a rubber band and a ruler, calibrated with 0.5 L and 1 L water bottles (about 5 N and 10 N); (4) a spring stretched by bags of rice on a kitchen scale, plotted to find Hooke's law and its limit; (5) a shoe on a board tilted until it slips, on three surfaces and with weights inside; (6) cupcake paper cases dropped from 2 m, one to four stacked, timed by phone video; (7) a balloon rocket and a skateboard push between two friends for the force pairs; (8) a dropped-ruler reaction time turned into a reaction distance at 50 km/h. Real data: Galileo's ratios of distances in equal times (1, 3, 5, 7) from *Two New Sciences* (1638), checked with a marble on a ruler track; the 10 m split times of Usain Bolt's 9.58 s run in Berlin in 2009 from the biomechanics report of the IAAF (now World Athletics), as a speed-time graph; the table of typical stopping distances in the UK Highway Code. Safety: the reason for each rule is given; nobody stands on chairs to drop things, and the skateboard push is on grass or a soft floor.

**Simulations.** Each has a slider on the site and a picture in the book. `walk-graph`: a walker with a speed slider; the check is that the slope of the drawn graph equals the speed set. `forces-box`: a box with arrows for the forces; the check is that the box keeps its speed exactly when the arrows sum to zero. `filters`: falling paper cases with drag proportional to the square of the speed; the check is that four stacked cases fall at twice the terminal speed of one, as the measurement shows. `stopping`: reaction and braking distances; the check is the Highway Code table within 2 m.

**Sources.** Hewitt, *Conceptual Physics* (12th edition, 2015), chapters 2 to 6; Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapters on forces and motion; Keeley and Harrington, *Uncovering Student Ideas in Physical Science*, volume 1, *45 New Force and Motion Assessment Probes* (2010); Epstein, *Thinking Physics* (3rd edition, 2002).

**Lean.** Not shown. The build checks every number and the units of every formula (m/s, N, N/kg, N/m) with Physlib/Units.

**Links.** Math 3.0: math3:S9 Ratio and Rate (speed, distance and time, proportion y = kx for W = mg and Hooke's law), with math3:S8 (tables and graphs) in its closure. Opens: S10, S11 and S14.

**Misconceptions.** The idea that a moving object needs a force to keep moving, and that the force is in the direction of motion, is the most studied misconception in physics (Viennot 1979; Clement 1982; Halloun and Hestenes 1985); chapter 7 tests it with a puck on ice and an air-hockey video. Many think that a table or a floor cannot push (Minstrell 1982); chapter 6 uses a book on a flexible ruler and then on the table. Many read a distance-time graph as a picture of the path (McDermott, Rosenquist and van Zee 1987), or confuse "where" with "how fast" (Trowbridge and McDermott 1980); chapter 3 has the reader walk graphs. Many think that heavier things fall faster, and that there is no gravity in space (Gunstone and White 1981); chapters 9 and 10 test both. Many think that the bigger or faster object pushes harder in a collision (Maloney 1984); chapter 12 measures both forces with two force meters.

**For adults.** 1 The goal is a reference point; ask "measured from where?". 2 The goal is speed as a rate; students divide the wrong way, so keep the units in every step. 3 The goal is slope as speed; students draw the path, so walk the graph together. 4 The goal is changing speed; ask what the speed is at each moment of a stop. 5 The goal is forces as arrows with sizes; students draw arrows of any length, so ask "how long, and why?". 6 The goal is the push of a table; students say the table "is just in the way", so press a ruler bridge and watch it bend. 7 The goal is that motion goes on without a force; this idea takes time, so return to it in every later chapter. 8 The goal is friction as a force against sliding; ask what would happen with no friction at all. 9 The goal is drag that grows with speed; let students predict the stack of four before the drop. 10 The goal is mass versus weight; ask what changes on the Moon and what does not. 11 The goal is a law found in data; insist on a graph before the rule. 12 The goal is equal and opposite pairs; students say "the truck pushes harder", so use two force meters. 13 The goal is physics for safety; use the data, not fear.

### S9 Matter and Particles

```yaml
code: S9
title: Matter and Particles
slug: matter-and-particles
shelf: S
level: middle
grades: [6, 7]
prereqs: [S3, S6]
math3: [math3:S9]
pages: 220
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Ice, water and steam are the same stuff in three forms. In this book you find out why, with one simple idea: everything is made of tiny particles that move. With that idea you explain melting, boiling, smells that spread, balloons that shrink in the cold, ships that float and the air that presses on you.

**Milestone.** You can explain the three states of matter, changes of state, diffusion and expansion with the particle model, measure the density of a solid and a liquid with a kitchen scale and a jug, and predict whether an object floats.

**Chapters.** Part I, Particles. 1 Solids, liquids and gases: what makes them different? Shape, volume, flow and how much they squash. 2 The particle model: what is inside a drop of water? Tiny particles with empty space between them, and the evidence for them. 3 How small is a particle?: how thin can a film of oil be? Franklin's oil on a pond and the size of a molecule. 4 Particles move: why does a smell spread through a room? Diffusion, Brownian motion, and faster particles in hotter things. 5 Changes of state: why does the temperature of melting ice not rise? Melting, boiling, evaporation and condensation with particles. 6 Expansion: why do bridges have gaps? Particles move more and take more room when they are hotter. 7 Mass stays the same: where does the sugar go when it dissolves? Mass is conserved in every change. 8 Inside atoms: what are particles made of? Atoms with a nucleus and electrons, elements and molecules, as a first picture. Part II, Density and pressure. 9 Density: why is a kilogram of iron so small? Mass per volume, measured. 10 Floating and sinking: why does a steel ship float? Density and Archimedes' principle. 11 Pressure: why do snowshoes work? Force on an area, and pressure in a liquid that grows with depth. 12 The air presses: why does a straw work? Atmospheric pressure and a phone barometer.

**Experiments.** One in each section; the main ones: (1) a syringe with the end closed, pushed with air, then with water; (2) drops of food colouring in hot and in cold water, photographed every 30 s; (3) pepper on water and one drop of oil, with the area of the oil patch measured to estimate the thickness of the film; (4) the heating curve of crushed ice in a pan on a stove, read every 30 s (with an adult: the stove and the hot water); (5) a balloon on an empty bottle put in warm and then in cold water; (6) sugar dissolved in water in a closed jar on a kitchen scale, and an effervescent tablet in a sealed bag on the scale; (7) the density of a stone, a piece of wood, oil and salt water with a kitchen scale and a measuring jug; (8) Archimedes with a kitchen scale: a jug of water on the scale, and a stone hung on a thread into the water, so that the increase of the reading is the weight of the water pushed aside; (9) a Cartesian diver from a pen cap in a plastic bottle; (10) a bottle with three holes at different heights; (11) a card held on an upside-down glass of water, over a sink; (12) the phyphox barometer carried up and down the stairs, about 12 Pa for each metre. Real data: Franklin's teaspoon of oil on Clapham pond (Philosophical Transactions, 1774) and Rayleigh's film measurements (1890), which give a size of about one nanometre; Périer's readings of the mercury barometer at the foot and the top of the Puy de Dôme for Pascal (1648); Perrin's counts of particles in Brownian motion (1909). Safety: hot water and the stove with an adult, because steam burns faster than hot water; the can-crushing demonstration is a video, not an activity.

**Simulations.** Each has a slider on the site and a picture in the book. `particles`: a two-dimensional box of particles with a temperature slider; the check is that the mean kinetic energy follows the set temperature and that diffusion is faster when hot. `heating-curve`: ice heated at a steady rate; the check is that the flat part lasts longer in proportion to the mass. `float`: blocks of any density in water and in oil; the check is that the part under the surface equals the ratio of the densities. `pressure-depth`: water jets from a bottle; the check is that the pressure grows in proportion to the depth.

**Sources.** Hewitt, *Conceptual Physics* (12th edition, 2015), chapters on atoms, liquids and gases; Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume 1 (1963), chapter 1, "Atoms in motion"; Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapters on particles and on air; Keeley, Eberle and Tugel, *Uncovering Student Ideas in Science*, volume 2 (2007).

**Lean.** Not shown. The build checks the density values against the units (g/cm³ and kg/m³), the conversion of every pressure to pascals, and the arithmetic of the oil-film estimate.

**Links.** Math 3.0: none in the catalogue; the closure gives math3:S4. The volume uses decimals (math3:S6), the volume of a box (math3:S7) and density as a rate (math3:S9, grades 6 and 7); see proposed change 2. Opens: S12 and S16.

**Misconceptions.** Students often give particles the properties of the substance: particles that melt, expand, get hot or are coloured (Ben-Zvi, Eylon and Silberstein 1986; Driver and others 1994); chapters 5 and 6 ask "what changes: the particles or their motion?". Many think that there is air or "stuff" between the particles (Novick and Nussbaum 1978). Many think that gases have no mass (Séré 1985), and chapter 7 weighs a bottle before and after pumping air in. Many think that the bubbles in boiling water are air or heat (Osborne and Cosgrove 1983). Many think that heavy things sink and light things float, without the idea of density (Smith, Carey and Wiser 1985; Hardy and others 2006); chapter 10 floats a big log and sinks a small coin. Many think that suction pulls, so that a straw pulls the drink up (Driver and others 1994); chapter 12 shows that the air outside pushes.

**For adults.** 1 The goal is to sort states by properties; ask "how would you squash it?". 2 The goal is the model and its evidence; students accept particles easily but not the empty space, so ask "what is between them?". 3 The goal is the size of a molecule from a measurement; let the students do the division themselves. 4 The goal is moving particles; ask why the colour spreads faster in hot water. 5 The goal is that energy goes into breaking the arrangement; ask why the thermometer stops rising. 6 The goal is expansion as more motion, not bigger particles; ask whether the particles grow. 7 The goal is conservation of mass; students think dissolved sugar has no weight, so weigh before and after. 8 The goal is a first picture of atoms; say clearly that it is a model. 9 The goal is density as mass per volume; keep units in every line. 10 The goal is floating by density; ask students to predict a log and a coin. 11 The goal is pressure as force per area; let students stand on one foot on soft sand. 12 The goal is that air pushes; avoid the word "suck" and ask what pushes the drink.

### S10 Sound and Light Waves

```yaml
code: S10
title: Sound and Light Waves
slug: sound-and-light-waves
shelf: S
level: middle
grades: [7, 8]
prereqs: [S2, S8]
math3: []
pages: 240
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Sound and light both reach you as waves. In this book you make waves on a slinky, measure the speed of sound with two phones, see your voice as a graph, bend light in water, make a camera from a box and split white light into colours. At the end you know how a phone sends a photo across the world with waves.

**Milestone.** You can describe a wave by its amplitude, wavelength and frequency, measure the speed of sound, and explain reflection, refraction and the images of mirrors and lenses with ray diagrams.

**Chapters.** Part I, Waves. 1 What is a wave?: what moves when a wave crosses a pond? Energy moves; the water moves up and down and stays. 2 Describing waves: how do you measure a wave? Amplitude, wavelength, frequency and the rule speed = frequency × wavelength, found from slinky data. Part II, Sound. 3 Sound is a wave in matter: can sound cross empty space? Compressions in air, and no sound in a vacuum. 4 The speed of sound: how far away is the storm? Two phones and the phyphox acoustic stopwatch give about 340 m/s. 5 Pitch and loudness: what makes a note high? Frequency gives pitch and amplitude gives loudness, seen with the phyphox audio scope and spectrum. 6 Echoes and resonance: how does a bat find a moth? Echoes, sonar and ultrasound, and resonance in bottles and instruments. 7 Noise and hearing: how loud is too loud? The ear, the hearing range, the decibel scale in words, and hearing protection. Part III, Light. 8 Light travels: how fast is light? Rays, the pinhole camera, and Rømer and Fizeau. 9 Reflection: where is the image in a mirror? The law of reflection with a protractor, and images behind a flat mirror. 10 Refraction: why does a straw look bent in water? Light changes direction at a boundary, and total internal reflection in a fibre. 11 Lenses and the eye: how does a magnifier work? Converging lenses, real and virtual images, the eye and glasses. 12 Colour: why is a red apple red? White light is a mix of colours; objects and filters take some of them away. 13 Light you cannot see: how does a TV remote talk to the TV? Infrared, ultraviolet and radio as light of other wavelengths, and waves that carry messages.

**Experiments.** One in each section; the main ones: (1) a slinky on a smooth floor for transverse and longitudinal waves, filmed to measure the speed and wavelength; (2) the speed of sound with two phones 20 to 50 m apart, each running the phyphox acoustic stopwatch, and a clap at each end; (3) the audio spectrum of a voice, a whistle, a guitar string and a bottle, with phyphox; (4) a bottle blown at three water levels, with the frequency against the air column; (5) the time between flash and thunder in a storm, watched from indoors; (6) a pinhole camera from a shoe box and baking paper; (7) a mirror on a protractor with a torch slit, or with a class 2 laser pointer (with an adult: never into an eye, never at a person); (8) a coin in a cup that appears when water is poured in, and the apparent depth of a coin in a glass; (9) a laser in a stream of water from a bottle, which follows the stream (with an adult, as for the laser); (10) a magnifying glass that makes an image of a window on paper, to find its focal length (never point a lens at the Sun: it can start a fire and blind); (11) a CD or DVD spectroscope from a cereal box, used on a lamp and on the sky (not the Sun); (12) a TV remote seen through a phone camera. Real data: Rømer's delay of the eclipses of Io (1676); Fizeau's toothed wheel (1849), with his distance and wheel speed, which give about 313 000 km/s; Newton's prism experiments (1672); the speed of sound measured with cannon fire by the Paris Academy (1738). Safety: the reason is given for each rule; earphones kept below 60% of the volume; laser and lenses as above.

**Simulations.** Each has a slider on the site and a picture in the book. `wave-string`: a wave with sliders for frequency and tension; the check is that speed = frequency × wavelength for every setting. `two-phones`: the acoustic stopwatch method; the check is that the speed computed from the time difference and the distance is independent of where the clap happens. `ray-box`: rays at mirrors and water; the check is that the angles of reflection equal the angles of incidence and that a coin in water appears at about three quarters of its depth. `lens-image`: a ray diagram for a converging lens; the check is that the image positions agree with the measured focal lengths of the book's lenses.

**Sources.** Hewitt, *Conceptual Physics* (12th edition, 2015), chapters on waves, sound and light; Rossing, Moore and Wheeler, *The Science of Sound* (3rd edition, 2002); Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapters on light and sound; Newton, *Opticks* (1704), for the prism pictures.

**Lean.** Not shown. The build checks every use of speed = frequency × wavelength and every speed of sound and light in the text, with units, with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S8 gives math3:S9. The volume uses speed as distance divided by time and the inverse proportion of frequency and wavelength (math3:S9), and angles with a protractor (math3:S7). Opens: S13 and S18.

**Misconceptions.** Many students think that the medium travels with the wave (Wittmann, Steinberg and Redish 1999, for older students; Driver and others 1994); chapter 1 watches a cork on water. Many think that sound can travel in empty space, or that a louder sound travels faster (Linder and Erickson 1989; Driver and others 1994); chapters 3 and 4 test both. Many confuse pitch and loudness (Driver and others 1994). Many think that eyes see by sending something out (Winer and others 2002). Many think that a mirror image is on the surface of the mirror, and that a person who steps back sees more of themselves in a small mirror (Goldberg and McDermott 1986); chapter 9 tests both. Many think that covering half of a lens removes half of the image (Goldberg and McDermott 1987); chapter 11 tests it. Many think that colour is in the object and that a filter adds colour to light (Driver and others 1994); chapter 12 uses filters and coloured lights.

**For adults.** 1 The goal is "energy moves, the medium stays"; ask students to watch one coil of the slinky. 2 The goal is a rule found in data; insist on a table first. 3 The goal is sound needs matter; show the bell-in-a-jar video and ask why the sound fades. 4 The goal is a careful measurement; students start the clocks late, so explain why the two-phone method avoids it. 5 The goal is pitch versus loudness; play a loud low note and a quiet high note. 6 The goal is echoes and resonance; ask what decides the note of a bottle. 7 The goal is care for hearing; let students check their own earphone levels. 8 The goal is rays; ask students to draw the path of the light in the pinhole camera. 9 The goal is where the image is; students say "on the mirror", so measure the distance to the image with a second candle. 10 The goal is bending at a boundary; ask which way the light bends going into water. 11 The goal is images from lenses; cover half the lens and let students predict. 12 The goal is subtraction of colours; ask what colour a red apple looks in blue light. 13 The goal is one family of waves; use the phone camera to see the remote.

### S11 Electricity and Magnetism at School

```yaml
code: S11
title: Electricity and Magnetism at School
slug: electricity-and-magnetism-at-school
shelf: S
level: middle
grades: [7, 8]
prereqs: [S8]
math3: [math3:S11]
pages: 240
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Electricity runs your phone, your lights and the motors of your world. In this book you measure current and voltage with a meter, find Ohm's law in your own data, build an electromagnet and a motor, and make a current with a magnet and a coil. At the end you can follow the energy from a power station to your room.

**Milestone.** You can measure current and voltage in series and parallel circuits, find a resistance from a graph of your own data, build an electromagnet and a simple motor, and explain how a generator makes a current.

**Chapters.** Part I, Charge and current. 1 Charges: why does a balloon stick to a wall? Positive and negative charges, attraction and repulsion, conductors and insulators, and lightning. 2 Current: what moves in a wire? A flow of charge, measured in amperes, the same at every point of a single loop. 3 Voltage: what does a battery do? The push of energy for each charge, in volts, measured across a part. 4 Resistance and Ohm's law: why does a thin wire get hot? Current against voltage for a resistor and for a bulb, and R = V/I. 5 Series and parallel: why do house lights not dim when you switch one on? The rules for current and voltage in series and in parallel. 6 Energy and power: why does a kettle need a thick cable? Power P = VI, energy in kilowatt-hours, fuses. 7 Electrical safety: why can mains electricity kill? Current through the body, the earth wire, circuit breakers and water. Part II, Magnetism and electromagnetism. 8 Magnetic fields: what is around a magnet? Field lines with a compass and with the phone magnetometer; the Earth's field. 9 Electromagnets: how does a scrapyard crane drop a car? Ørsted's discovery and coils that become magnets. 10 Motors: what makes a motor turn? A force on a current in a magnetic field. 11 Generators: where does the current in your home come from? A moving magnet in a coil makes a current, as Faraday found. 12 Transformers and the grid: why are power lines at high voltage? Transformers, alternating current and the path of energy from the power station to the home.

**Experiments.** One in each section; the main ones: (1) an electroscope from a jar, a straw and foil strips, with a charged balloon; (2) circuits with AA batteries, crocodile leads, torch bulbs, LEDs with 330 Ω resistors and a cheap multimeter; (3) current and voltage of a 100 Ω resistor and of a torch bulb for 1 to 4 AA cells, plotted, to find Ohm's law and where it fails; (4) two and three bulbs in series and in parallel, with the readings at each point; (5) the phyphox magnetometer moved around a bar magnet, and a compass near a wire with current from two AA cells for a few seconds (Ørsted); (6) an electromagnet with 25, 50 and 100 turns on a nail, with paper clips counted; (7) a homopolar motor from an AA battery, a neodymium magnet and copper wire (with an adult: the magnet pinches skin, and the battery gets hot in seconds); (8) a coil of 200 turns of wire with a magnet pushed in and out, read on the meter in mV; (9) a bicycle dynamo that lights its lamp. Real data: Ohm's measurements of current through wires of different lengths (1826 and 1827), fitted by the reader; the household's own electricity meter readings for a week. Safety: only batteries up to 9 V; never open a mains device; disconnect any wire that gets warm; strong magnets away from phones, cards and pacemakers.

**Simulations.** Each has a slider on the site and a picture in the book. `circuit-lab`: circuits with batteries, resistors and bulbs; the checks are that the current is the same in every part of a series loop, that the currents of parallel branches add, and that each reading agrees with Ohm's law. `field-lines`: the field of a bar magnet and of a coil; the check is that a compass needle drawn at each point lies along the field. `motor`: a loop in a magnetic field; the check is that the direction of rotation flips when the current or the field flips. `generator`: a magnet turning in a coil; the check is that the output voltage grows in proportion to the speed of turning.

**Sources.** Hewitt, *Conceptual Physics* (12th edition, 2015), chapters on electricity and magnetism; McDermott and the Physics Education Group, *Physics by Inquiry*, volume II (1996), the module on electric circuits; Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapter on electricity; Faraday, *Experimental Researches in Electricity*, volume 1 (1839), for the first induction experiments.

**Lean.** Not shown. The build checks every use of R = V/I and P = VI, the rules of series and parallel in the worked examples, and the units (A, V, Ω, W, kWh) with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S8 gives math3:S9. The volume uses rates and proportion (math3:S9) and rearranges R = V/I to find V or I, which is the solving for one letter of math3:S11 Expressions and Equations (grades 6 to 8); see proposed change 3. Opens: S19.

**Misconceptions.** The best-known error is that current is used up by a bulb, so that less current comes back (Osborne 1983; Shipstone 1984); chapter 2 measures the current on both sides of the bulb. Many think that a battery gives the same current in every circuit (Cohen, Eylon and Ganiel 1983); chapter 5 measures it with one, two and three bulbs. Many reason step by step around a circuit, so that a change "after" a bulb does not affect it (Shipstone 1984; McDermott and Shaffer 1992). Many use current and voltage as the same word (Driver and others 1994). Many think that magnetic field lines are real strings, or that a magnet attracts all metals (Driver and others 1994). Many do not know that the north pole of a compass points to a magnetic south pole near the geographic north (Guisasola, Almudí and Zubimendi 2004); chapter 8 says so with a picture.

**For adults.** 1 The goal is two kinds of charge; ask students to predict what two charged balloons do. 2 The goal is that current is not used up; let students measure before and after the bulb. 3 The goal is voltage as a push across a part; show that the voltmeter goes across, the ammeter in the loop. 4 The goal is a law from a graph and its limits; ask why the bulb's line curves. 5 The goal is the rules of series and parallel; ask students to predict before every reading. 6 The goal is power and energy; students mix kW and kWh, so read a bill together. 7 The goal is safety with reasons; never let a student test anything on mains. 8 The goal is fields as maps; let students draw with a compass first. 9 The goal is magnetism from current; ask what happens when the battery is turned round. 10 The goal is the motor effect; let students find out what changes the direction. 11 The goal is induction; ask why the magnet must move. 12 The goal is the grid; ask why power lines are high voltage, and accept "to lose less energy" as a start.

### S12 Energy, Resources and Climate

```yaml
code: S12
title: Energy, Resources and Climate
slug: energy-resources-and-climate
shelf: S
level: middle
grades: [8]
prereqs: [S7, S9]
math3: [math3:S14]
pages: 220
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Everything you do uses energy, and most of it still comes from burning coal, oil and gas. In this book you measure the energy of your own home, compare the energy sources of the world with real numbers, and read the evidence that the Earth is warming. At the end you can talk about energy and climate with numbers, not with slogans.

**Milestone.** You can make an energy budget of your home in kilowatt-hours per day, compute the efficiency of a device, explain the greenhouse effect with the flow of sunlight and infrared, and read the trend in the Mauna Loa carbon dioxide record and the global temperature record.

**Chapters.** Part I, Energy with numbers. 1 Joules and kilowatt-hours: how much energy is in a sandwich? Energy units on food, batteries and bills. 2 Motion and height: how does the dent in clay depend on speed? Kinetic and gravitational energy as patterns in data. 3 Power: how powerful are you? Energy per second, your own power on the stairs, and the power of devices. 4 Efficiency: where does the energy of a kettle go? Useful output divided by input, and the heat that always escapes. 5 Heat on the move: why does a house lose heat in winter? Conduction, convection and radiation, and how insulation slows them. Part II, Resources. 6 Energy at home: how many kilowatt-hours does your family use each day? A home energy budget from the meter. 7 Fossil fuels: where did the energy in oil come from? Ancient sunlight, burning and carbon dioxide. 8 Other sources: can sun and wind run a country? Solar, wind, water, nuclear and geothermal power compared by cost, land and carbon. Part III, Climate. 9 The greenhouse effect: why is the Earth not frozen? Sunlight in, infrared out, and gases that absorb infrared, from Foote and Tyndall to today. 10 The evidence: how do scientists know that the Earth is warming? The Keeling curve, the temperature record, sea level and ice. 11 What can people do?: which choices save the most energy? A plan with numbers for a home and a town.

**Experiments.** One in each section; the main ones: (1) a toy car from three ramp heights into a block of clay, with the dent depth against the speed from phone video; (2) the reader's own power, from the height of a staircase, their mass on a bathroom scale and the time to run up; (3) a kettle with 1 L of water heated by 50 °C, with the energy read from a plug-in energy meter, to find the efficiency (with an adult: the adult plugs in and pours, the student reads; mains and boiling water are dangerous); (4) the home electricity meter read every day for a week; (5) cups of warm water in four kinds of wrapping, with the temperature every 5 minutes; (6) convection with food colouring and an ice cube in warm water; (7) a small solar cell and motor at different angles to a lamp; (8) two jars under a lamp, one closed and one open, with the honest result that the closed jar warms mostly because it stops convection, and a discussion of why this is not the greenhouse effect of the atmosphere. Real data: the monthly carbon dioxide record of Mauna Loa from the NOAA Global Monitoring Laboratory and the Scripps Institution of Oceanography (from 1958); the NASA GISTEMP global temperature record (from 1880); the energy mix of countries from Our World in Data; Eunice Foote's jars in sunlight (*American Journal of Science and Arts*, 1856); Tyndall's absorption measurements of gases (*Philosophical Transactions*, 1861). Safety: the reason is given for each rule; no mains work by the student.

**Simulations.** Each has a slider on the site and a picture in the book. `energy-flow`: an energy flow diagram of a home; the check is that the energy in equals the energy out for every device and for the house. `one-layer`: a planet with a slider for the infrared that the air absorbs; the check is that with no absorbing air the planet settles at about −18 °C, and that the temperature rises as the absorption grows. `keeling-trend`: the monthly CO₂ record with a straight trend line and the yearly wave; the check is the trend of the last ten years in ppm per year. `home-budget`: the sum of the appliances of a home; the check is against the week of meter readings.

**Sources.** MacKay, *Sustainable Energy: Without the Hot Air* (2009); Smil, *Energy and Civilization: A History* (2017); IPCC, *Climate Change 2021: The Physical Science Basis*, Summary for Policymakers (2021); Driver, Squires, Rushworth and Wood-Robinson, *Making Sense of Secondary Science* (1994), chapter on energy.

**Lean.** Not shown. The build checks every energy and power conversion (J, kJ, kWh, W) and every efficiency in the text with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure gives math3:S4. The volume uses percent (math3:S6), rates (math3:S9), the mean (math3:S13) and trend lines on scatter plots (math3:S14 Linear Functions, grade 8); see proposed change 4. Opens: no school volume; B2 Energy and Environmental Physics takes the subject further at university.

**Misconceptions.** Many students think that energy is used up and disappears (Solomon 1983), and confuse energy with power or with force (Driver and others 1994); chapters 3 and 4 follow the energy that "disappears" into heat. Many think that the greenhouse effect is caused by the hole in the ozone layer, or that greenhouse gases are pollution in general (Boyes and Stanisstreet 1993); chapter 9 separates the two problems. Many think that greenhouse gases trap heat like a lid or reflect sunlight; chapter 9 shows that they absorb and emit infrared, and that sunlight passes through. Many confuse weather with climate, so that one cold winter seems to disprove warming; chapter 10 uses averages over 30 years. Many think that renewable sources have no costs at all; chapter 8 compares land, materials and cost with numbers.

**For adults.** 1 The goal is the units of energy; read labels together. 2 The goal is a pattern in data: double the speed, four times the dent; let students find it. 3 The goal is power as a rate; ask who is more powerful, a fast runner on the stairs or a slow walker with a heavy bag. 4 The goal is efficiency; students expect 100%, so ask where the rest went. 5 The goal is three ways that heat moves; ask which one a vacuum flask stops. 6 The goal is a real budget; respect the privacy of the family's bills, and allow made-up data. 7 The goal is where fossil energy comes from; ask what the plants of long ago needed. 8 The goal is honest comparison; ask for numbers for every claim. 9 The goal is the mechanism; ask students to draw sunlight in and infrared out. 10 The goal is reading evidence; let students fit the trend line before you show it. 11 The goal is choices with numbers; students may feel worried, so end with actions that make a measured difference.

### S13 Space and the Universe

```yaml
code: S13
title: Space and the Universe
slug: space-and-the-universe
shelf: S
level: middle
grades: [8]
prereqs: [S5, S10]
math3: []
pages: 240
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** The light that reaches your eye from a star left it years ago. In this book you explain the seasons, measure the size of the Earth as Eratosthenes did, find out how far away the stars are, and see how astronomers learned that the Milky Way is one galaxy among billions. You use the same data that astronomers use.

**Milestone.** You can explain the seasons with the tilt of the Earth, measure the circumference of the Earth from two shadows, and place the Moon, the Sun, the nearest star, the Milky Way and the farthest galaxies on one scale with the light-year.

**Chapters.** Part I, Earth and Moon. 1 The turning sky: why do the stars move in circles? The Earth's rotation, star trails and the Pole Star. 2 The seasons: why is it hot in summer? The tilt of the Earth, the height of the Sun and the length of the day, not the distance to the Sun. 3 Eclipses and tides: why is there no eclipse every month? The tilted orbit of the Moon, and the Moon's pull on the oceans. 4 The size of the Earth: how did Eratosthenes measure the Earth with a stick? Two shadows at noon, and a measurement shared with a school far away. Part II, The solar system. 5 Gravity holds the solar system: why does the Moon not fall? Newton's cannonball, orbits as falling, and gravity that depends on mass and distance. 6 Planets, moons and small bodies: what is out there? The planets, their moons, asteroids and comets, from NASA data. 7 The Sun: what makes the Sun shine? A star powered by fusion, its spots and its cycle of 11 years. Part III, Stars and galaxies. 8 Light from far away: what is a light-year? The speed of light and looking back in time. 9 How far are the stars?: how can you measure a distance you cannot walk? Parallax with your thumb, and the Gaia mission. 10 The lives of stars: why are stars different colours? Colour and temperature, spectra, and the life of stars. 11 Galaxies and the expanding universe: how big is the universe? Leavitt's stars, the Milky Way, galaxies and Hubble's discovery. 12 Other worlds: how do astronomers find planets around other stars? The transit method, and the search for life.

**Experiments.** One in each section; the main ones: (1) star trails with a phone on a tripod for a 30 s exposure, or a time-lapse, on a clear night (with an adult, at night); (2) a torch shone at a sheet of squared paper at a high and at a low angle, with the squares counted; (3) the length of the noon shadow of a 1 m stick once a month; (4) Eratosthenes: the noon shadows of two sticks measured on the same day at two towns far apart along a north-south line, with a partner school or a friend, and a scale drawing of the two angles to find the circumference; (5) thumb parallax and the distance to a tree from the angle; (6) a scale model of the solar system on a long road with the NASA data; (7) the four large moons of Jupiter with binoculars on three nights, compared with Galileo's drawings; (8) a transit model: a ball on a stick passes a lamp and the phyphox light meter records the dip (with an adult: the lamp is hot); (9) the CD spectroscope of S10 used on a street lamp, a candle and a white LED. Real data: the NASA Planetary Fact Sheet and JPL Horizons for the planets; the Gaia archive for star distances; the NASA Exoplanet Archive for transits; the daily sunspot number from SILSO (Royal Observatory of Belgium); Galileo's Sidereus Nuncius (1610); Henrietta Leavitt's table of 25 variable stars in the Small Magellanic Cloud (Harvard College Observatory Circular 173, 1912). Safety: the reason for each rule is given; never look at the Sun, with or without a lens; the shadow stick is the safe way.

**Simulations.** Each has a slider on the site and a picture in the book. `seasons`: the Earth with a tilt slider; the check is that the day length and the noon height of the Sun for three cities agree with the tables of the US Naval Observatory. `eratosthenes`: two shadows and the distance between two towns; the check is the circumference that the method gives for the real angles of Syene and Alexandria. `cannonball`: Newton's mountain with a speed slider; the check is that the orbit closes for one speed near 7.9 km/s. `parallax`: a near star against far stars; the check is that the distance in parsecs is 1 divided by the parallax in arcseconds. `transit`: a planet crossing a star; the check is that the dip equals the square of the ratio of the radii.

**Sources.** Comins, *Heavenly Errors: Misconceptions about the Real Nature of the Universe* (2001); Dickinson, *NightWatch: A Practical Guide to Viewing the Universe* (4th edition, 2006); Sagan, *Cosmos* (1980); Bailey and Slater, "A review of astronomy education research", *Astronomy Education Review* (2003).

**Lean.** Not shown. The build checks the scale-model numbers, every light-travel time and every unit conversion (km, AU, light-year, parsec) with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S10 gives math3:S9. The volume uses scale models and ratios (math3:S9), angles as parts of 360° (math3:S7) and powers of ten with positive exponents (math3:S4); Eratosthenes is done with a scale drawing, so the angle facts of parallel lines (math3:S12) are shown in a picture, not proved. Opens: S22.

**Misconceptions.** The best-known misconception of astronomy is that summer comes because the Earth is closer to the Sun (Schneps and Sadler 1987, *A Private Universe*; Sadler 1998); chapter 2 uses the torch on squared paper and the fact that the Earth is closest to the Sun in January. Many think that there is no gravity in space, so that astronauts float because there is no gravity (Gunstone and White 1981); chapter 5 shows that they fall all the time. Many think that the Moon's phases come from the Earth's shadow (Trundle, Atwood and Christopher 2002). Many think that all stars are at the same distance, or that a light-year is a time (Bailey and Slater 2003; Trumper 2001). Many think that the Sun is not a star (Bailey and Slater 2003). Many picture the Big Bang as an explosion from a centre into empty space (Prather, Slater and Offerdahl 2002); chapter 11 shows the expansion of space with a balloon and with a rubber band and beads.

**For adults.** 1 The goal is the Earth's turning; ask why the Pole Star stays still. 2 The goal is the tilt; this misconception is strong in adults too, so let students explain the January perihelion. 3 The goal is the tilted orbit of the Moon; use a hula hoop tilted round a lamp. 4 The goal is a measurement shared with others; help to find a partner, and accept a large error with an honest reason. 5 The goal is orbits as falling; ask what would happen to the Moon if gravity stopped. 6 The goal is the scale of the solar system; walk the model. 7 The goal is the Sun as a star; ask what keeps it hot for billions of years. 8 The goal is time and distance together; ask how old the light of the Sun is when it reaches you. 9 The goal is parallax; let students measure with their thumbs first. 10 The goal is colour as temperature; compare a candle, a bulb and an LED in the spectroscope. 11 The goal is the size of the universe and its expansion; use the balloon, and say that the model has limits. 12 The goal is how a measurement finds a planet; ask what a bigger planet does to the dip.

## High

### S14 Motion and Newton's Laws

```yaml
code: S14
title: Motion and Newton's Laws
slug: motion-and-newtons-laws
shelf: S
level: high
grades: [9, 10]
prereqs: [S8]
math3: [math3:S15]
pages: 320
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Three laws, written by Newton in 1687, predict the motion of a falling phone, a braking car and a lift. In this volume you learn to describe any straight-line motion with graphs and equations, to draw the forces on any object, and to use Newton's laws to predict what it does next. You test every prediction with your phone and with video.

**Milestone.** You can solve a problem of motion under constant forces (a block on a slope with friction, two masses over a pulley, a lift that speeds up) with a free-body diagram and Newton's second law, and check the answer with a measurement whose uncertainty you state.

**Chapters.** Part I, Describing motion. 1 Measuring motion: how precise is a phone stopwatch? SI units, scientific notation, significant figures and a first look at uncertainty, with the full method in S23. 2 Velocity: is a car at 50 km/h going north the same as one going south? Displacement and velocity, average and instantaneous velocity as slopes of position-time graphs. 3 Acceleration: what does a speed-time graph tell you that a speedometer does not? Acceleration as the slope, displacement as the area, and the equations of constant acceleration from the area. 4 Free fall: how long does a phone take to fall 1 m? The value of g measured by sound, and the effect of air. 5 Motion in two dimensions: where does a ball rolled off a table land? Vectors by scale drawing and by Pythagoras, relative velocity, and horizontal and vertical motion that do not affect each other. Part II, Newton's laws. 6 The first law: why do passengers lurch forward when a bus brakes? Inertia, and frames in which the law holds. 7 The second law: how does a cart respond to a pull? F = ma found with a phone on a cart, and mass as inertia. 8 The third law and free-body diagrams: who pushes whom when you walk? Interaction pairs, systems, and the diagrams that solve every problem. 9 Weight and apparent weight: why do you feel heavier in a lift that starts to go up? Normal force, weight and the reading of a scale, measured in a lift. 10 Friction and slopes: when does a book slide off a tilted board? Static and kinetic friction, and the parts of the weight along and across a slope, found with similar triangles. 11 Drag: how fast does a raindrop fall? Drag that grows with speed, and terminal speed. 12 Springs, ropes and materials: how much does a steel wire stretch? Hooke's law, tension, stress, strain and Young's modulus. 13 Newton's laws at work: how fast do two bottles over a pulley accelerate? Connected bodies, the Atwood machine and a method for any problem.

**Experiments.** One in each chapter with a full analysis: (1) the time of free fall from five heights with the phyphox acoustic stopwatch, and a straight-line fit of 2h against t² for g with its uncertainty; (2) a phone in a lift with the phyphox "elevator" experiment, which records acceleration and air pressure together; (3) a ball rolled off a table from a ramp, filmed and analysed in Tracker (Open Source Physics), with the landing distance for four heights; (4) a toy cart or a skateboard pulled by a rubber band held at constant stretch, with the phone accelerometer, for three masses; (5) a phone on a board tilted until it slides, with the angle from the phyphox inclination tool, on three surfaces; (6) cupcake cases or coffee filters dropped and filmed, with terminal speed against mass; (7) an Atwood machine of two water bottles over a smooth rod or a pulley, filmed, compared with the prediction; (8) the stretch of a long fishing line or thin copper wire under bags of water, for Young's modulus (safety: goggles, because a snapping wire whips). Real data: the landing distances in Galileo's folio 116v (1608) from the online edition of the Max Planck Institute for the History of Science; the Apollo 15 hammer and feather film (NASA, 1971), analysed frame by frame for the g of the Moon; the Highway Code stopping distances, now fitted with the equations of chapter 3. Safety: a safety box with each experiment; nothing is dropped from a height where people walk below.

**Simulations.** Short Go programs that the reader runs and changes. `kinematics`: makes position, velocity and acceleration graphs from any acceleration; the check is that the area under the velocity graph equals the displacement and the slope equals the acceleration, to rounding. `projectile`: a ball launched horizontally from any height; the check is that the landing distance grows as the square root of the height and agrees with Galileo's numbers within his errors. `fbd`: solves blocks on slopes and pulleys; the check is the closed-form acceleration and tension for each textbook case. `drag-fall`: falls with drag proportional to v²; the check is that the speed approaches the terminal speed √(mg/k).

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 1 to 6 and 12; Arons, *Teaching Introductory Physics* (1997), part I; Urone and Hinrichs, *College Physics* (OpenStax, 2012); Hewitt, *Conceptual Physics* (12th edition, 2015).

**Lean.** A few "A computer checked this" boxes: the equations of constant acceleration follow from the area under a straight velocity graph, an algebra identity that Mathlib checks; the parts of the weight along and across a slope from similar triangles. The build checks the units of every displayed equation with Physlib/Units. Physlib has no projectile or friction model; the volume needs none in Lean.

**Links.** Math 3.0: math3:S14 Linear Functions (slopes, y = mx + b, scatter plots and trend lines); the volume also uses Pythagoras and similar triangles (math3:S12, in the closure) and the quadratic x = v₀t + at²/2 with scientific notation and negative exponents, which are in math3:S15 Polynomials and Quadratic Equations (grade 9); see proposed change 5. Sine and cosine are not used: forces at an angle start in S15. Opens: S15 and S23.

**Misconceptions.** The idea that motion needs a force in its direction (Clement 1982; Halloun and Hestenes 1985) survives in many students after a first course; the Force Concept Inventory (Hestenes, Wells and Swackhamer 1992) measures it, and chapters 6 and 7 test it with carts. Many think that the acceleration is zero at the top of a throw, because the velocity is zero (Trowbridge and McDermott 1981). Many read graphs as pictures, or confuse the slope with the height (McDermott, Rosenquist and van Zee 1987; Beichner 1994). Many think that a ball leaving a curved tube keeps curving (McCloskey, Caramazza and Green 1980). Many think that the normal force always equals the weight, and that the bigger body exerts the bigger force in an interaction (Maloney 1984). Many think that friction always opposes motion, when it opposes sliding; chapter 8 shows that friction pushes a walker forward.

**For teachers.** Give the Force Concept Inventory before and after the volume, and use the predictions of each experiment as interactive lecture demonstrations (Sokoloff and Thornton 1997): students write a prediction, discuss it with a neighbour, and then see the result. The bridging analogy of a book on a spring, a soft board and a table (Clement 1993) helps with the normal force. Keep vectors to scale drawings and Pythagoras in this volume; components with sine and cosine come in S15. The experiments need only phones, Tracker and household materials; a class can share one Atwood machine.

### S15 Energy, Momentum and Rotation

```yaml
code: S15
title: Energy, Momentum and Rotation
slug: energy-momentum-and-rotation
shelf: S
level: high
grades: [10]
prereqs: [S14]
math3: [math3:S19]
pages: 320
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Some problems are hard with forces and easy with conservation laws. In this volume you learn the three great bookkeeping rules of mechanics: energy, momentum and angular momentum. With them you predict the speed of a roller coaster, the result of a crash, the spin of a skater and the flow of water from a tap, and you test each one at home.

**Milestone.** You can choose between energy, momentum and torque for a mechanics problem, solve collisions in one and two dimensions, find the conditions for an object to balance, and predict the order of a rolling race from the moments of inertia.

**Chapters.** Part I, Energy. 1 Forces at an angle: how hard does a sledge rope pull forward? Components with sine and cosine, slopes, and projectiles launched at an angle. 2 Work: when does a force do work? Work as force times displacement along the force, and the area under a force-distance graph. 3 Kinetic and potential energy: how fast is a ball after it falls 2 m? The work-energy theorem, gravitational energy mgh and elastic energy kx²/2. 4 Conservation of energy: why does a roller coaster need no motor after the first hill? Energy that changes form, and the energy that friction takes. 5 Power: how powerful is a car engine? Power as energy per time and as force times velocity, and efficiency. Part II, Momentum. 6 Impulse: why does a crumple zone save lives? Impulse as force times time and the area under a force-time graph. 7 Conservation of momentum: what happens when two carts collide? Elastic and inelastic collisions in one and two dimensions, recoil and explosions. 8 Centre of mass: why does a gymnast's centre of mass follow a parabola? The centre of mass and its motion. Part III, Rotation. 9 Torque and equilibrium: when does a ladder slip? Torque as force times lever arm, and the conditions for balance and stability. 10 Rotational motion: how fast is the edge of a spinning disc? Angle, angular velocity and angular acceleration. 11 Moment of inertia: why does a full can win a race against an empty one? Torque equals moment of inertia times angular acceleration, and rolling. 12 Angular momentum: why does a skater spin faster with her arms in? Rotational energy, angular momentum and its conservation. 13 Fluids in motion: why does water speed up in a narrow pipe? Pressure, buoyancy, the continuity equation and Bernoulli's equation as energy conservation.

**Experiments.** One in each chapter with a full analysis: (1) a pendulum or a ball on a curved track filmed in Tracker, with kinetic, potential and total energy plotted; (2) the reader's power on the stairs, with uncertainty; (3) the coefficient of restitution of a bouncing ball from the times between bounces with the phyphox "inelastic collision" experiment; (4) toy-car collisions filmed in slow motion, with momentum before and after; (5) a phone in a padded box dropped onto a cushion, with the acceleration peak and its area as the impulse; (6) a ruler ladder against a box, with the angle at which it slips; (7) a rolling race on a board of a full can, an empty can, a ball and a ring, timed by video; (8) a swivel chair with two water bottles and the phone gyroscope (with a second person to steady the chair); (9) water from holes in a bottle, with the speed from the range against √(2gh) (Torricelli). Real data: Benjamin Robins's ballistic pendulum measurements of musket-ball speeds (*New Principles of Gunnery*, 1742); acceleration records of car crash tests from the US NHTSA vehicle crash test database. Safety: a safety box with each experiment; the chair experiment only on a clear floor.

**Simulations.** Short Go programs. `energy-track`: a cart on any track with a friction slider; the check is that kinetic plus potential energy stays constant to 1 part in 10⁶ with no friction, and that the loss equals the work of friction otherwise. `collide`: two carts or two discs in one and two dimensions; the check is momentum conserved to rounding, and kinetic energy conserved only when elastic. `rolling`: the time of a rolling race for a ball, a cylinder, a ring and a can of liquid; the check is the closed formula with I/(mr²). `ladder`: the minimum friction for a ladder at any angle; the check is the torque balance about the foot. `torricelli`: a draining bottle; the check is v = √(2gh) and the draining time against the measured one.

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 7 to 11 and 14; Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume 1 (1963), chapters 4, 10, 18 and 19; Urone and Hinrichs, *College Physics* (OpenStax, 2012); Epstein, *Thinking Physics* (3rd edition, 2002).

**Lean.** A few "A computer checked this" boxes: the velocities after a one-dimensional elastic collision solve both conservation laws, an algebra fact that Mathlib checks; the work-energy theorem for a constant force. Physlib has point particles with kinetic energy, centre of mass and moment of inertia, the moment of inertia of a solid sphere, and a Bernoulli statement in its fluid dynamics; the boxes cite them where the statement matches. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: math3:S19 Trigonometry (sine and cosine for components, radians for rotation), with math3:S14 (simultaneous equations for collisions) in its closure. Opens: S16, S17, S19, and the university volumes F1, F3 and M1.

**Misconceptions.** Many students treat kinetic energy as conserved in every collision, or mix momentum and energy (Lawson and McDermott 1987; Singh and Rosengrant 2003); chapter 7 measures both in sticky and bouncy collisions. Many think that a force does work whenever it acts, even with no displacement. Many think that the heavier body gets the larger impulse in a collision. Many think that torque depends only on the force, not on where it acts, and that heavier objects roll down a slope faster (Rimoldini and Singh 2005; Ortiz, Heron and Shaffer 2005); chapter 11 races cans of different mass and the same shape. Many explain the lift of a wing with the false "equal transit time" story (Babinsky 2003); chapter 13 shows why it is wrong and what Bernoulli's equation does say.

**For teachers.** The volume follows the order of the AP Physics 1 units 3 to 6 and 8 (energy, momentum, torque, rotation, fluids). Ask for the choice of method before the solution: "forces, energy or momentum, and why?". Use energy bar charts (Van Heuvelen and Zou 2001) before any equation. The rolling race and the swivel chair are short and memorable; do them before the theory.

### S16 Heat and Gases

```yaml
code: S16
title: Heat and Gases
slug: heat-and-gases
shelf: S
level: high
grades: [10]
prereqs: [S12, S15]
math3: []
pages: 260
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** A kettle, a car engine, a fridge and the climate all obey the same laws of heat. In this volume you measure how much energy it takes to warm water and to melt ice, find the gas laws with a syringe and a kitchen scale, and explain them with molecules. At the end you know why no engine can turn all its heat into work.

**Milestone.** You can measure a specific heat and a latent heat with your own kettle, derive the pressure of a gas from moving molecules, use pV = nRT, and compute the best possible efficiency of a heat engine.

**Chapters.** 1 Temperature: what does a thermometer measure? Thermal equilibrium, temperature scales and the kelvin. 2 Heat and internal energy: is heat a substance? Heat as energy in transit, and Joule's paddle wheel. 3 Specific heat capacity: why does the sea warm slowly? Q = mcΔT, measured with a kettle and an energy meter. 4 Latent heat: why does sweat cool you? The energy of melting and boiling, and the flat parts of a heating curve. 5 Heat transfer: why does a metal bench feel colder than a wooden one? Conduction, convection and radiation, with the laws of Stefan-Boltzmann and Wien, and the energy balance of the Earth. 6 The gas laws: what happens to a gas when you squeeze it? Boyle's law, Charles's law and the pressure law, and absolute zero by extrapolation. 7 The ideal gas: how many molecules are in a breath? Moles, Avogadro's number, pV = nRT and Boltzmann's constant. 8 Kinetic theory: what is pressure made of? Pressure from molecules hitting a wall, temperature as average kinetic energy, and the speed of air molecules. 9 The first law: where does the energy of a hot gas go? Work done by a gas as the area under a pressure-volume graph, and the first law of thermodynamics. 10 Heat engines and the second law: why must a power station waste heat? Engines, fridges and heat pumps, the Carnot limit, and entropy as a first idea. 11 Heat in the world: why does water boil at a lower temperature on a mountain? Vapour pressure, humidity and dew, and cooking at altitude.

**Experiments.** One in each chapter with a full analysis: (1) the specific heat of water from a kettle and a plug-in energy meter, with the heat loss estimated from a cooling run (with an adult for mains and boiling water); (2) the method of mixtures with hot and cold water in a cup, with the uncertainty of each reading; (3) the latent heat of ice from the fall in temperature of warm water when ice melts in it; (4) a cooling curve of hot water in four cups, compared with "the difference halves in equal times"; (5) Boyle's law with a sealed syringe pushed down on a kitchen scale, with the force read from the scale and the volume from the syringe, plotted as p against 1/V; (6) a sealed syringe in water baths from cold to warm, plotted as V against T and extended to absolute zero (hot water with care); (7) the phyphox barometer in a car up a hill or in a lift, with the pressure against height; (8) an infrared thermometer on black and white surfaces in sunlight. Real data: Joule's measurements of the mechanical equivalent of heat (*Philosophical Transactions*, 1850); Boyle's table of pressures and volumes (1662); Perrin's determination of Avogadro's number (1909); the Earth's energy budget from the NASA CERES mission, compared with the simple balance of chapter 5. Safety: a safety box for each experiment; scalds are the main risk, and an adult handles boiling water.

**Simulations.** Short Go programs. `gas-box`: hard discs in a box; the checks are that the pressure from the momentum given to the walls equals NkT/V within 2%, and that the speeds settle to the Maxwell distribution. `pv-cycle`: Carnot and Otto cycles; the checks are the first law on each step and the efficiency against the formula. `conduction`: heat flowing through a wall in one dimension; the check is the straight-line temperature profile in the steady state. `earth-balance`: a planet with albedo and an absorbing layer; the check is 255 K with no absorbing layer and the measured average of about 288 K with a suitable layer.

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 18 to 20; Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume 1 (1963), chapters 39 to 45; Schroeder, *An Introduction to Thermal Physics* (2000), chapters 1 and 4, for the teacher; Hewitt, *Conceptual Physics* (12th edition, 2015).

**Lean.** A few "A computer checked this" boxes: the Carnot efficiency 1 − T_c/T_h from the two isothermal and two adiabatic steps as an algebra fact; pV = nRT and pV = NkT as the same law with R = N_A k. Physlib has an ideal gas, the Boltzmann constant and temperature units, and the build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S15 gives math3:S19 with math3:S14 to math3:S17. The volume uses proportion and straight-line graphs (math3:S14), powers such as T⁴ (math3:S15), and describes cooling as "the difference halves in equal times" with a table, without the exponential function. Opens: S25.

**Misconceptions.** Many students do not separate heat and temperature (Erickson 1979; Wiser and Carey 1983; Lewis and Linn 1994), and think that more heating makes boiling water hotter. Many treat heat and work as properties that a system has, and apply the first law poorly (Loverude, Kautz and Heron 2002; Meltzer 2004). Many think that the temperature of a gas depends only on its pressure, or that the molecules expand when heated (Kautz and others 2005). Many think that cold is a substance that flows. Many think that an engine could be 100% efficient with good enough engineering; chapter 10 shows the Carnot limit with the numbers of a real power station.

**For teachers.** The Vietnamese programme teaches this content in grade 12 (Vật lí nhiệt, Khí lí tưởng) and the catalogue in grade 10; both orders work, because the volume needs only S9 and S15. Use the Heat and Temperature Concept Evaluation or a few items from it as a pre-test. Keep the words exact: "heat" only for energy in transit, "internal energy" for what a body has. The syringe and kitchen-scale method for Boyle's law works with any plastic syringe and gives results within a few percent.

### S17 Oscillations, Circular Motion and Gravitation

```yaml
code: S17
title: Oscillations, Circular Motion and Gravitation
slug: oscillations-circular-motion-and-gravitation
shelf: S
level: high
grades: [11]
prereqs: [S15]
math3: []
pages: 300
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** The Moon goes round the Earth for the same reason that an apple falls, and a pendulum swings in time for a reason that also explains a guitar string and an atom. In this volume you measure g with a pendulum, weigh the Earth, and find Kepler's third law in the motion of Jupiter's moons. At the end you can compute the orbit of a satellite.

**Milestone.** You can measure g with a pendulum to 1%, explain circular motion with a centripetal force, derive Kepler's third law for circular orbits from Newton's law of gravitation, and find the mass of Jupiter from your own observations of its moons.

**Chapters.** Part I, Circular motion. 1 Radians and angular speed: how fast does a point on a wheel move? Angles in radians, angular speed and v = ωr. 2 Centripetal acceleration: why is a car that turns at constant speed accelerating? a = v²/r from the change of the velocity vector. 3 Forces in circles: what keeps a car on a curved road? Friction, banked tracks, loops and the conical pendulum; the "centrifugal force" as inertia seen from the turning car. Part II, Gravitation. 4 Newton's law of gravitation: why does the Moon fall? The Moon test and the inverse-square law. 5 Weighing the Earth: how big is G? Cavendish's experiment and the mass of the Earth. 6 The gravitational field: is g the same everywhere? The field g = GM/r², and its change with height and latitude. 7 Orbits: why is a geostationary satellite 36 000 km high? Circular orbits, Kepler's third law from data and from Newton, and Kepler's three laws. 8 Gravitational energy and escape: how fast must a rocket go to leave the Earth? Gravitational potential energy −GMm/r, found by summing small steps, and escape speed. Part III, Oscillations. 9 Simple harmonic motion: what do a spring and a pendulum have in common? Motion as the shadow of uniform circular motion, x = A cos ωt, and the period of a mass on a spring. 10 The pendulum: how did pendulum clocks keep time? The period of a pendulum, g from a pendulum, and the correction for large swings. 11 Damping and resonance: why did the Millennium Bridge in London sway? Energy in oscillations, damping and forced oscillations. 12 Oscillators everywhere: how does a quartz watch keep time? Clocks, seismometers and atoms in solids as oscillators.

**Experiments.** One in each chapter with a full analysis: (1) a phone in a salad spinner with the phyphox centripetal acceleration experiment, with a against ω² to find the position of the sensor; (2) a conical pendulum with the angle and the period; (3) a pendulum of 0.3 to 1.5 m timed over 20 swings, with T² against L for g and its uncertainty; (4) a phone hung as a pendulum with the phyphox pendulum experiment, at small and large amplitudes; (5) a mass on a spring or a phone on a rubber band with the phyphox spring experiment, for k from the period and from the stretch; (6) a damped oscillation with a card on the mass, with the amplitude after each swing; (7) the positions of Jupiter's four large moons on several nights with binoculars and a phone, or with Stellarium, to find their periods and orbit sizes and then the mass of Jupiter. Real data: Cavendish's 29 measurements of the density of the Earth (*Philosophical Transactions*, 1798); Newton's Moon test with the numbers of the *Principia* (1687); Kepler's table of periods and distances of the planets (*Harmonices Mundi*, 1619) against the NASA Planetary Fact Sheet; the orbit of the International Space Station from its CelesTrak orbital elements. Safety: a safety box with each experiment; the salad spinner is held down, and the phone is wrapped in a cloth.

**Simulations.** Short Go programs. `circular`: a point on a circle; the check is that the acceleration found from differences of positions equals v²/r. `orbit`: an orbit by the velocity Verlet method; the checks are that the energy is constant to 1 part in 10⁶ over 100 orbits and that T² is proportional to r³. `grav-energy`: the work against gravity from r to far away, summed in small steps; the check is that the sum approaches GMm/r as the steps get smaller. `oscillator`: a spring or a pendulum with damping; the checks are the period against 2π√(m/k) and 2π√(L/g) for small swings, and the measured large-swing periods of experiment 4. `resonance`: a driven oscillator; the check is that the amplitude peaks near the natural frequency, and that the peak is sharper with less damping.

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 4, 6, 13 and 15; French, *Vibrations and Waves* (1971), chapters 1 to 4; Newton, *The Principia*, translated by Cohen and Whitman (1999), Book III for the Moon test.

**Lean.** A few "A computer checked this" boxes: x = A cos ωt satisfies a = −ω²x; the small-angle period of a pendulum; Kepler's third law for circular orbits from GMm/r² = mv²/r. Physlib has the harmonic oscillator with its solutions, energy and period, the simple pendulum with its period formula and small-angle approximation, the damped harmonic oscillator, and the vis-viva equation of orbital mechanics; the boxes cite these. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S15 gives math3:S19 (radians and the graphs of sine and cosine). The volume uses square roots, radians, sine graphs and the plot of T² against r³ as a straight line. Ellipses are drawn and described, but their equations wait for math3:S24 and S24. Opens: S18, S20 and S24.

**Misconceptions.** Many students think that an object in circular motion feels a real outward force, and that it flies outward when released (McCloskey, Caramazza and Green 1980; Viennot 1979); chapter 3 films a ball released from a circular track. Many think that there is no gravity on the space station (Gunstone and White 1981); chapter 7 computes g at its height, about 90% of the value at the ground. Many think that a satellite needs an engine to stay in orbit. Many think that a heavier pendulum bob swings faster, or that a larger swing has a much longer period for small swings; chapter 10 tests both. Many think that resonance means "a big force"; chapter 11 shows that small pushes at the right time are enough.

**For teachers.** The Vietnamese programme splits this content across grades: circular motion in Vật lí 10, oscillations in Vật lí 11, and the gravitational field in the elective topic 11.1 (Trường hấp dẫn). The volume avoids calculus: simple harmonic motion comes from the reference circle, and the gravitational energy from a numerical sum. The Jupiter project needs three to five clear nights; Stellarium is a fair replacement.

### S18 Waves and Optics

```yaml
code: S18
title: Waves and Optics
slug: waves-and-optics
shelf: S
level: high
grades: [11]
prereqs: [S10, S17]
math3: [math3:S18]
pages: 320
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** A CD makes rainbows, a soap bubble has colours, and two notes close in pitch make a slow throb. Each is the work of waves that add up. In this volume you measure the wavelength of laser light with a ruler and a CD, the speed of sound with a glass of water, and the focal length of your phone camera. At the end you can explain how a telescope and a microscope work, and why neither can see without limit.

**Milestone.** You can predict and measure interference and diffraction patterns, find the wavelength of light from a grating, use Snell's law and the thin-lens equation to predict an image, and explain the limit that diffraction puts on an optical instrument.

**Chapters.** Part I, Mechanical waves. 1 Wave motion: what sets the speed of a wave on a string? Transverse and longitudinal waves, v = √(T/μ) measured, and energy in waves. 2 Superposition and interference: why are there quiet spots between two speakers? Waves add, path difference and phase. 3 Standing waves: why does a guitar string play one note? Modes of strings and pipes, harmonics, and resonance tubes. 4 Sound: why does an ambulance siren change pitch as it passes? Intensity and the decibel scale, the Doppler effect and beats. Part II, Light as a wave. 5 Diffraction and the double slit: how did Young show that light is a wave? Diffraction at a slit and a hair, and the double-slit pattern. 6 Gratings and spectra: why does a CD make rainbows? The diffraction grating and the spectra of lamps and of the Sun. 7 Thin films: why is a soap bubble coloured? Interference in thin films. 8 Polarisation: why do sunglasses cut glare? Polarised light, Malus's law, and the polarisation of screens and skies. 9 The electromagnetic spectrum: what do radio and X-rays have in common? Light as an electromagnetic wave, the spectrum, and radio communication. Part III, Rays and images. 10 Mirrors: how does a make-up mirror magnify? Reflection, curved mirrors and ray diagrams. 11 Refraction: why does a diamond sparkle? Snell's law measured, refractive index, total internal reflection, optical fibres and dispersion. 12 Lenses and the eye: where does a lens form an image? The thin-lens equation, magnification, the eye, glasses and the camera. 13 Optical instruments: how far can a telescope see? The magnifier, the microscope and the telescope, and the diffraction limit of resolution.

**Experiments.** One in each chapter with a full analysis: (1) a string over a table edge with bottles of water as the tension, plucked and recorded with the phyphox audio spectrum, for v against √T; (2) a tall glass with water as a resonance tube for a tone from the phyphox tone generator, for the speed of sound; (3) beats of two phone tones, and the Doppler shift of a tone-playing phone swung on a cord in an open space, recorded by a second phone; (4) a class 2 laser pointer through a human hair, for its thickness from the diffraction pattern; (5) a laser on a CD and a DVD, for their track spacings (about 1.6 µm and 0.74 µm); (6) a double slit cut in foil on a microscope slide (with an adult: the cutting blade), with the fringe spacing for the wavelength; (7) the light through two polarisers from old sunglasses or a sheet from an LCD, with the phyphox light sensor at each angle for Malus's law; (8) a laser into a clear box of water through the side, with the angles measured on paper for Snell's law and the critical angle; (9) the focal length of a lens from object and image distances; (10) a telescope from two lenses in tubes. Real data: Ptolemy's table of angles of refraction from air into water (*Optics*, about 150), tested against Snell's law; Young's Bakerian Lecture (*Philosophical Transactions*, 1804); Fraunhofer's dark lines in the solar spectrum (1814), with modern wavelengths from the NIST Atomic Spectra Database. Safety: class 2 lasers only (below 1 mW), never into an eye or at a person, no "green high-power" pointers; never look at the Sun through any lens.

**Simulations.** Short Go programs. `ripple`: a two-dimensional wave equation on a grid with two sources; the check is that the bright directions satisfy d sin θ = mλ. `standing`: a string and a pipe; the check is that the mode frequencies are nv/(2L) or nv/(4L) as the ends require. `doppler`: a moving source; the check is the observed frequency against the formula for any speed below the speed of sound. `slit`: a slit as many point sources added as phasors; the check is that the zeros fall where a sin θ = mλ. `raytrace`: rays through prisms and lenses by Snell's law; the check is that paraxial rays meet at the image of the thin-lens equation within 1%, and the drawing shows spherical aberration for wide rays.

**Sources.** Hecht, *Optics* (5th edition, 2017); French, *Vibrations and Waves* (1971); Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 16, 17 and 33 to 36; Rossing, Moore and Wheeler, *The Science of Sound* (3rd edition, 2002).

**Lean.** A few "A computer checked this" boxes: a harmonic wave A sin(kx − ωt) has speed ω/k and satisfies the wave equation; two waves of the same frequency add to a wave of the same frequency. Physlib has harmonic waves for the wave equation, electromagnetic plane waves in vacuum, and optics definitions of wavelength, frequency and polarisation; the boxes cite these. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S17 gives math3:S19. The volume uses the sine of an angle (Snell's law, gratings), small angles, the reciprocal form of the thin-lens equation (math3:S17) and the decibel scale, which needs logarithms from math3:S18 Exponentials and Logarithms (grades 10 and 11); see proposed change 6. Opens: S21.

**Misconceptions.** Many students think that the speed of a wave depends on how hard you shake the source (Maurines 1992; Wittmann, Steinberg and Redish 1999); chapter 1 changes the amplitude and the frequency and measures the speed. Many treat a double-slit pattern as an image of the slits, or think that a narrower slit gives a narrower spot (Ambrose, Shaffer, Steinberg and McDermott 1999); chapter 5 tests both with the hair and the slits. Many think that covering half of a lens removes half of the image, and place images without rays (Goldberg and McDermott 1987). Many think that the Doppler effect is a change of loudness. Many think that colour is a property of an object, not of the light it sends (Galili and Hazan 2000).

**For teachers.** The AP Physics 2 units 13 and 14 cover this content; the Vietnamese programme splits it between KHTN 9 (refraction and lenses) and Vật lí 11 (Sóng). Laser safety needs attention: check every pointer with a label, and keep them class 2. The hair and CD experiments give results within a few percent with a metre rule and a wall; they are among the best experiments of the shelf for showing that a home measurement can find a length of one micrometre.

### S19 Electric Circuits

```yaml
code: S19
title: Electric Circuits
slug: electric-circuits
shelf: S
level: high
grades: [11]
prereqs: [S11, S15]
math3: []
pages: 280
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Every device you own runs on a circuit. In this volume you measure the current and voltage of bulbs, LEDs and resistors with a multimeter, find the resistance of a pencil line, and learn the two rules that solve any circuit. At the end you can design a sensor circuit that switches on a light when it gets dark.

**Milestone.** You can analyse any circuit of batteries and resistors with Kirchhoff's rules, measure the internal resistance of a battery, explain the I-V curves of a resistor, a bulb and an LED, and design a voltage divider with a sensor.

**Chapters.** Part I, Current and voltage. 1 Charge and current: what moves in a wire, and how fast? Current as charge per second, the charge of the electron, and the slow drift speed of electrons. 2 Potential difference: what does a battery give each coulomb? Voltage as energy per charge, and the electron-volt. 3 Resistance: why does a bulb glow and a wire stay cool? Ohm's law, and I-V curves of a resistor, a bulb, a diode and an LED. 4 Resistivity: why are power cables thick? R = ρL/A measured with pencil lines on paper, and the effect of temperature. Part II, Circuit rules. 5 Series and parallel: why does a string of fairy lights go dark when one bulb fails? Resistors in series and in parallel, with the formulas proved from conservation of charge and energy. 6 Kirchhoff's rules: how do you solve a circuit with two batteries? The junction rule and the loop rule, and systems of linear equations. 7 Real batteries: why does a car's headlight dim when it starts? Emf and internal resistance, and the maximum power to a load. 8 Meters: does a meter change what it measures? Ammeters, voltmeters and their resistance. Part III, Circuits that do things. 9 Voltage dividers and sensors: how does a street light know it is dark? Dividers with an LDR and a thermistor, and the potentiometer. 10 Electrical power: what does a kilowatt-hour cost? P = VI = I²R, the energy bill and fuses. 11 Capacitors in circuits, a first look: how does a camera flash store energy? Charge and discharge with a large capacitor and an LED, timed by hand, with the theory in S20. 12 Electricity in the home: why is a ring main safe? Earth wires, fuses and residual-current devices, described only.

**Experiments.** One in each chapter with a full analysis, all from AA cells, a 9 V battery or a 5 V USB power bank: (1) I-V curves of a resistor, a torch bulb and an LED with a multimeter and a potentiometer; (2) the resistance of pencil lines of several lengths and widths on paper, for the resistivity of graphite; (3) the emf and internal resistance of an AA cell from a V against I line with several loads; (4) a circuit with two cells and three resistors, measured and compared with Kirchhoff's rules; (5) an LDR and a thermistor in a divider, calibrated against a light meter app and a kitchen thermometer; (6) the energy a phone charger uses in a night with a plug-in energy meter (no opening of any mains device); (7) a microcontroller reading a divider, for the reader who has started S23. Real data: Ohm's measurements with a thermocouple source and wires of different lengths (*Die galvanische Kette*, 1827, and his 1826 paper), fitted with his own formula; the energy label data of a refrigerator, and the reader's own electricity bill. Safety: a safety box with each experiment; no mains work of any kind, no lithium cells taken apart, and a resistor in series with every LED.

**Simulations.** Short Go programs. `circuit`: a netlist solver by Kirchhoff's rules and Gaussian elimination; the checks are the series and parallel formulas, the Wheatstone bridge balance, and the reader's measured circuit within the tolerance of the resistors. `battery`: a cell with internal resistance; the check is that the power to the load peaks when the load equals the internal resistance. `divider`: a sensor divider; the check is the output against the measured LDR curve. `drift`: electrons in a wire; the check is the drift speed I/(nAe) for a copper wire, about 0.1 mm/s for 1 A in 1 mm².

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 26 and 27; Horowitz and Hill, *The Art of Electronics* (3rd edition, 2015), chapter 1, for the teacher; McDermott and the Physics Education Group, *Physics by Inquiry*, volume II (1996), the units on electric circuits; Urone and Hinrichs, *College Physics* (OpenStax, 2012).

**Lean.** A few "A computer checked this" boxes: the formulas for resistors in series and in parallel follow from the junction and loop rules; the load resistance that takes the most power equals the internal resistance, an algebra fact that Mathlib checks. Physlib has no circuit model; the boxes use Mathlib alone. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S15 gives math3:S19 with math3:S14 (systems of linear equations for Kirchhoff's rules) and math3:S17 (reciprocals for parallel resistors). Opens: S20.

**Misconceptions.** Many students think that a battery gives a constant current, not a constant voltage, and that current is used up in a bulb (McDermott and Shaffer 1992; Shipstone 1984); chapter 3 measures the current before and after a bulb. Many reason locally: a change at one point affects only what comes after it (Shipstone 1984); chapter 5 changes one resistor and measures the whole circuit. Many confuse current, voltage, energy and power (Engelhardt and Beichner 2004, who wrote the DIRECT test). Many think that a short circuit has no current, because it has no resistance. Many think that electrons move at the speed of light in a wire; chapter 1 computes the drift speed.

**For teachers.** Use the DIRECT test or a few of its items as a pre-test and a post-test. The CASTLE curriculum (Steinberg and Wainwright 1993) with capacitors and bulbs is a good bridge from S11. The Vietnamese programme teaches this in Vật lí 11 (Dòng điện, mạch điện) and the elective topic 11.3 (Mở đầu về điện tử học) for sensors and simple electronics. Every experiment uses safe low voltages; the mains appears only in chapter 12 as a description, and as a plug-in energy meter.

### S20 Electric and Magnetic Fields

```yaml
code: S20
title: Electric and Magnetic Fields
slug: electric-and-magnetic-fields
shelf: S
level: high
grades: [11, 12]
prereqs: [S17, S19]
math3: [math3:S23]
pages: 340
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** A field fills empty space around a charge or a magnet, and it carries energy. Fields explain lightning, electric motors, power stations and the light from the Sun. In this volume you map an electric field in salt water, measure the Earth's magnetic field with your phone, charge a capacitor and time its discharge, and make a current with a moving magnet.

**Milestone.** You can compute electric and magnetic fields and forces for simple arrangements, follow the motion of a charged particle in a field, explain the charge and discharge of a capacitor with its time constant, and use Faraday's and Lenz's laws to explain a generator and a transformer.

**Chapters.** Part I, Electric fields. 1 Charge and Coulomb's law: how strong is the force between two charges? Charging by friction and induction, and the inverse-square law that Coulomb measured. 2 The electric field: what is in the space around a charge? Field lines, the field of a point charge and of parallel plates, and fields added as vectors. 3 Potential: why is a bird on a power line safe? Potential, equipotentials, and the field as the slope of the potential. 4 Charges in fields: how does an old television aim its electrons? Accelerating and deflecting charged particles, and the electron-volt. 5 Capacitors: how much energy does a capacitor store? Capacitance, the parallel-plate capacitor and the energy CV²/2. 6 Charge and discharge: how long does a camera flash take to recharge? The RC time constant, and the halving time as the step to the exponential. Part II, Magnetic fields. 7 Magnetic fields: what does a compass point to? Field lines of magnets and currents, the Earth's field, and the fields of a wire and a coil. 8 Forces on currents: how does a motor turn? The force on a wire F = BIL sin θ and the motor. 9 Charges in magnetic fields: how did Thomson find the electron? F = qvB sin θ, circular paths, the mass spectrometer and Thomson's e/m experiment. Part III, Induction. 10 Electromagnetic induction: how does a bicycle dynamo light a lamp? Magnetic flux and Faraday's law. 11 Lenz's law: why does a magnet fall slowly through a copper pipe? The direction of the induced current, eddy currents and magnetic brakes. 12 Generators and alternating current: what does "230 V" mean? Generators, peak and rms values. 13 Transformers and the grid: why do power lines carry high voltages? Transformers, power losses I²R and the national grid. 14 Fields and light: what is light made of? Changing fields make each other, and Maxwell's prediction of the speed of light, described.

**Experiments.** One in each chapter with a full analysis: (1) a balloon and paper bits, and an electroscope from a jar and foil; (2) the field map of salt water in a tray between two electrodes with a 9 V battery and a multimeter, with equipotentials drawn on graph paper; (3) the charge and discharge of a 1000 µF capacitor through a resistor from a 9 V battery, with the voltage read every 5 s or by a microcontroller, for the time constant; (4) the Earth's magnetic field and the field of a coil with the phone magnetometer (phyphox), with B against the current and the distance; (5) a simple motor from a battery, a magnet and a coil of wire; (6) a strong magnet dropped through a copper pipe and an aluminium pipe, timed, against a plastic pipe (with care: strong magnets pinch fingers, and are dangerous if swallowed, so keep them from young children); (7) a coil and a magnet with a multimeter or a microcontroller, for the induced voltage against speed; (8) a bicycle dynamo or a hand-crank torch, with the voltage against the turning rate. Real data: Coulomb's torsion balance readings (*Mémoires de l'Académie*, 1785); Thomson's table of e/m values for cathode rays (*Philosophical Magazine*, 1897); Millikan's oil-drop charges (1913), with the charges as multiples of e; the geomagnetic field at the reader's place from the NOAA World Magnetic Model calculator, against the phone reading. Safety: a safety box with each experiment; only 9 V or less, no high-voltage generators, and the neodymium magnets with care.

**Simulations.** Short Go programs. `field-map`: field lines and equipotentials of point charges; the checks are the inverse-square law for one charge and the uniform field between long plates. `capacitor`: an RC circuit by small time steps; the checks are that the voltage halves every RC ln 2 and that the energy given to the resistor equals CV²/2. `cyclotron`: a charge in a magnetic field; the check is the radius mv/(qB) and the period 2πm/(qB). `induction`: a magnet through a coil; the check is that the area under the voltage-time graph equals the change of flux times the number of turns.

**Sources.** Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 21 to 25 and 28 to 31; Purcell and Morin, *Electricity and Magnetism* (3rd edition, 2013), chapters 1 to 3, for the teacher; Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume 2 (1964), chapters 1 and 17; Faraday, *Experimental Researches in Electricity*, volume 1 (1839), first series.

**Lean.** A few "A computer checked this" boxes: the halving time of an RC discharge is RC ln 2; the radius of a circular path in a magnetic field; the energy of a capacitor as the area under a straight Q-V graph. Physlib has electromagnetism with charges, the field of a point particle, the magnetic field of an infinite wire and of a circular coil, and electromagnetic waves in vacuum; the boxes cite these where the statement matches. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: math3:S23 Vectors and Complex Numbers (fields as vectors, components and the angle in F = qvB sin θ). The cross product is not in math3:S23, so the volume gives the direction of magnetic forces by the right-hand rule and the size by the sine. The exponential discharge uses math3:S18 (exponentials and logarithms), which is in the closure of math3:S23. Opens: S21.

**Misconceptions.** Many students think that field lines are real paths that charges follow (Törnkvist, Pettersson and Tranströmer 1993). Many think that a magnetic field acts on a charge at rest, and that the force is along the field (Maloney, O'Kuma, Hieggelke and Van Heuvelen 2001, who wrote the CSEM); chapter 9 shows the force across both the field and the velocity. Many think that a steady magnetic field through a coil makes a current, and that only motion of the magnet counts (Guisasola, Almudí and Zubimendi 2004); chapter 10 shows that a change of flux is what matters. Many confuse potential and field, and think that the field is zero where the potential is zero. Many think that capacitors store charge, when they store energy and the total charge stays zero.

**For teachers.** Give the CSEM, or a few of its items, before and after the volume. The order follows the AP Physics C Electricity and Magnetism course and the A-level fields section, without calculus: the capacitor discharge uses halving times and the exponential function from Math 3.0, and Faraday's law uses ΔΦ/Δt. The Vietnamese programme teaches electric fields in Vật lí 11 and magnetic fields in Vật lí 12. The copper-pipe drop is the most striking experiment of the volume; let students predict the time first.

### S21 Quanta, Atoms and Nuclei

```yaml
code: S21
title: Quanta, Atoms and Nuclei
slug: quanta-atoms-and-nuclei
shelf: S
level: high
grades: [12]
prereqs: [S18, S20]
math3: [math3:S21]
pages: 320
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Around 1900, light turned out to come in packets, and atoms to have a tiny heavy nucleus. These two facts explain LEDs, lasers, the colours of fireworks, the energy of the Sun and the age of rocks. In this volume you measure Planck's constant with LEDs, see the spectrum of a street lamp with a home-made spectroscope, and count the radioactivity of a salt substitute.

**Milestone.** You can use E = hf to explain the photoelectric effect and line spectra, measure Planck's constant to about 10%, compute energy levels of hydrogen, explain the structure of the nucleus, and use half-lives in decay and dating problems.

**Chapters.** Part I, Quanta. 1 Light as particles: why does red light not tan your skin? Photons with E = hf, and the energy of a photon in electron-volts. 2 Planck's constant from LEDs: how does an LED choose its colour? The threshold voltage of LEDs against frequency. 3 The photoelectric effect: why did Einstein win the Nobel Prize? Einstein's equation, the work function and Millikan's test. 4 Matter waves: are electrons waves? De Broglie's wavelength, electron diffraction and the single-electron double slit. Part II, Atoms. 5 Spectra: how do astronomers know that the Sun has helium? Emission and absorption lines, and the Balmer formula. 6 Energy levels: why are the lines sharp? Bohr's model of hydrogen, energy levels and photons, and the Franck-Hertz experiment. 7 Lasers and LEDs: how does a laser make one colour? Stimulated emission and band gaps, described. 8 The nucleus: how did Rutherford find it? The Geiger-Marsden experiment and the size of the nucleus. Part III, Nuclei. 9 Nuclear structure: what is inside the nucleus? Protons and neutrons, Chadwick's discovery, isotopes and the strong force. 10 Radioactivity: what comes out of an unstable nucleus? Alpha, beta and gamma radiation, their ranges and their dangers. 11 Half-life: how old is a bone? Random decay, half-life, activity and radiocarbon dating. 12 Binding energy: where does nuclear energy come from? Mass defect, binding energy per nucleon, fission and fusion. 13 Radiation and you: how much radiation do you get in a year? Background radiation, doses in sieverts, and uses in medicine.

**Experiments.** One in each chapter with a full analysis: (1) LEDs of four or five colours with a potentiometer, a 9 V battery and a multimeter, with the threshold voltage against the frequency for h (each LED with its resistor); (2) a spectroscope from a cardboard tube and a piece of DVD, used on a fluorescent lamp, a sodium street lamp and the sky (never the Sun directly), with lines compared with the NIST Atomic Spectra Database; (3) a salt substitute (potassium chloride, with natural potassium-40) against table salt with a Geiger counter where a school or a club has one, with counts and their square-root uncertainty; (4) dice or coins as a decay model, with half the "nuclei" removed each throw; (5) a cloud chamber in a clear box with isopropyl alcohol and dry ice (with an adult: dry ice burns skin, and alcohol is flammable, so no flames and good air), with the tracks of background particles. Real data: Balmer's four wavelengths of hydrogen (1885), fitted with his formula; Millikan's photoelectric data (*Physical Review*, 1916), with h from the slope; Franck and Hertz's current against voltage (1914); Geiger and Marsden's counts against angle (*Philosophical Magazine*, 1913), against Rutherford's formula; half-lives and decay data from the IAEA LiveChart of Nuclides and the NNDC NuDat database. Safety: a safety box with each experiment; no radioactive sources other than salt substitute and the natural background, and no laser into an eye.

**Simulations.** Short Go programs. `decay`: random decay of many nuclei; the checks are that the count halves every half-life on average and that the spread is about √N. `bohr`: energy levels of hydrogen; the check is that the Balmer wavelengths agree with the NIST values within 0.1%. `rutherford`: alpha particles past a nucleus; the check is that the count at each angle follows the Rutherford law against Geiger and Marsden's data. `photon-count`: a double slit with one photon or electron at a time; the check is that the fringes appear after many hits, as in Tonomura's film of 1989.

**Sources.** Krane, *Modern Physics* (3rd edition, 2012), chapters 3 to 6 and 12; Feynman, *QED: The Strange Theory of Light and Matter* (1985); Halliday, Resnick and Walker, *Fundamentals of Physics* (10th edition, 2014), chapters 38 to 43; Styer, *The Strange World of Quantum Mechanics* (2000).

**Lean.** A few "A computer checked this" boxes: the Balmer formula from Bohr's energy levels; the activity after n half-lives as 2⁻ⁿ of the start. Physlib has Planck's constant, Planck's law of black-body radiation and the Rydberg formula for hydrogen; the boxes cite them. Physlib has no nuclear physics, so the half-life boxes use Mathlib alone. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S20 gives math3:S23 with math3:S18 (exponentials and logarithms for half-lives). The volume uses the logarithm to solve "how many half-lives?", which needs math3:S18, and probability for random decay from math3:S21 Counting and Probability (grade 11); see proposed change 7. Opens: S22 and S25.

**Misconceptions.** Many students think that brighter light gives the photoelectrons more energy (Steinberg, Oberem and McDermott 1996; McKagan and others 2009). Many picture an electron as a small planet on a fixed orbit, even after the volume says otherwise (Styer 1996; Kalkanis, Hadzidaki and Stavrou 2003). Many think that matter waves mean that the electron moves along a wavy path. Many think that all radiation is man-made, and that an object exposed to radiation becomes radioactive (Millar and Gill 1996; Prather and Harrington 2001). Many think that half of a sample decays in one half-life and the rest in the next.

**For teachers.** The Vietnamese programme has nuclear physics in Vật lí 12 (Vật lí hạt nhân) and quantum ideas in the elective topic 12.3 (Vật lí lượng tử); AP Physics 2 unit 15 and IB E.1 to E.5 cover the same content. The LED experiment is cheap and reliable; tell students that its value of h has a systematic error from the LED band structure, and ask them to explain it. Use the PhET simulation "Photoelectric Effect" with the volume's data; it is free and in many languages.

### S22 Relativity and the Cosmos

```yaml
code: S22
title: Relativity and the Cosmos
slug: relativity-and-the-cosmos
shelf: S
level: high
grades: [12]
prereqs: [S13, S21]
math3: []
pages: 280
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** Your phone's map works only because its satellites correct their clocks for relativity. Moving clocks run slow, light bends round the Sun, and the universe expands. In this volume you meet the experiments that show these facts, compute time dilation with Pythagoras, and fit Hubble's law to galaxy data. At the end you can read news about black holes and dark energy with understanding.

**Milestone.** You can derive time dilation from a light clock, compute the GPS clock correction, explain E = mc² and gravitational redshift, and estimate the age of the universe from a Hubble plot that you make from real data.

**Chapters.** Part I, Special relativity. 1 The speed of light: why is it the same for everyone? Michelson and Morley, and Einstein's two postulates. 2 Time dilation: why do moving clocks run slow? The light clock, the Lorentz factor by Pythagoras, and muons at sea level. 3 Length contraction and simultaneity: can two events happen at the same time for everyone? Length contraction and the relativity of simultaneity, with spacetime diagrams. 4 Mass and energy: why does the Sun shine? E = mc², energy and momentum at high speed, and particle accelerators. Part II, Gravity and spacetime. 5 The equivalence principle: why does light bend near the Sun? Free fall as weightlessness, gravitational redshift, and Pound and Rebka. 6 Relativity in your pocket: why does GPS need relativity? Satellite clocks, the two corrections and their sum of about 38 µs a day. 7 Curved spacetime: what is a black hole? Light bending, Eddington's eclipse, black holes and the Event Horizon Telescope images. 8 Gravitational waves: what did LIGO hear? Ripples of spacetime, and the first detection in 2015. Part III, The cosmos. 9 The expanding universe: why are galaxies moving away? Redshift, Hubble's law and the age of the universe. 10 The Big Bang: what is the oldest light? The cosmic microwave background, its black-body spectrum and its ripples. 11 Dark matter and dark energy: what is the universe made of? Rotation curves, the accelerating expansion and what remains open, including the DESI results of 2024 and 2025. 12 The first galaxies: how far back can telescopes see? The James Webb Space Telescope and galaxies seen less than 300 million years after the Big Bang.

**Experiments.** Real data takes the place of most bench work in this volume: (1) the muon counts at two heights from the experiment of Frisch and Smith (*American Journal of Physics*, 1963), with the time dilation they show; (2) Hafele and Keating's clock times after flights east and west (*Science*, 1972); (3) a CosmicWatch muon detector, where a school or a club has one, at the ground and on a high floor; (4) Hubble's 1929 table of distances and velocities, and modern supernova distances from the Pantheon+ catalogue, fitted for the Hubble constant; (5) the COBE FIRAS spectrum of the cosmic microwave background (1990 and later), fitted with Planck's law for its temperature of 2.725 K; (6) the strain data of GW150914 from the Gravitational Wave Open Science Center, listened to as sound, with the chirp frequency read off; (7) a phone in a falling bag on a cushion, with the phyphox accelerometer reading zero in free fall. Other real data: Eddington's eclipse plates (1919) and their measured deflections; Pound and Rebka's frequency shift (1960); the Event Horizon Telescope images of M87* (2019) and Sagittarius A* (2022). Safety: a safety box with experiment 7; no other hazards.

**Simulations.** Short Go programs. `light-clock`: a light clock in motion; the check is that the tick time equals the rest time times the Lorentz factor 1/√(1 − v²/c²). `gps`: a satellite clock at the GPS orbit; the checks are about −7 µs a day from speed, about +45 µs a day from height, and a sum of about +38 µs a day. `spacetime`: spacetime diagrams for two observers; the check is that the interval c²t² − x² is the same for both. `hubble`: galaxies in an expanding universe; the check is that every galaxy sees the others recede with v proportional to d, and that 1/H₀ gives an age close to 14 billion years.

**Sources.** Taylor and Wheeler, *Spacetime Physics* (2nd edition, 1992); Hewitt, *Conceptual Physics* (12th edition, 2015), chapters 35 and 36; Ryden, *Introduction to Cosmology* (2nd edition, 2017), chapters 1 to 5, for the teacher; Will, *Was Einstein Right?* (2nd edition, 1993).

**Lean.** A few "A computer checked this" boxes: the Lorentz factor from the light clock by Pythagoras; the sum of the two GPS corrections from the given orbit numbers. Physlib has special relativity with proper time and a twin paradox, and FLRW cosmology with the age of the universe and cosmic distances; the boxes cite these where the statement matches. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S21 gives math3:S23 with math3:S18 and math3:S19. The volume uses Pythagoras, square roots, the binomial approximation for small speeds (shown with numbers) and straight-line fits. Opens: F7.

**Misconceptions.** Many students think that time dilation is an illusion of signal delay, or that each observer's clock "really" runs at one rate (Scherr, Shaffer and Vokos 2001); chapter 3 separates what an observer sees from what an observer measures. Many think that simultaneity is absolute. Many picture the Big Bang as an explosion from a point into empty space, and the expansion as galaxies moving through space (Prather, Slater and Offerdahl 2002; Trouille and others 2013). Many think that black holes suck in everything near them. Many think that E = mc² applies only to nuclear reactions.

**For teachers.** Neither NGSS nor the Vietnamese programme teaches special relativity; IB has it in A.5, AQA in the option 3.12 (Turning points), and AP Physics 2 not at all. The volume is a capstone for grade 12 and needs no calculus. Mark clearly what is settled (time dilation, GPS, gravitational waves, the expansion) and what is open (the nature of dark energy and the DESI hints of its change, which are below the 5 sigma standard of discovery).

### S23 Experiments and Data

```yaml
code: S23
title: Experiments and Data
slug: experiments-and-data
shelf: S
level: high
grades: [9, 10, 11, 12]
prereqs: [S14]
math3: [math3:S14]
pages: 260
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** A measurement without an uncertainty does not tell you much. In this volume you learn how physicists measure, record, plot and fit data, and how they decide whether two results agree. You build your own instruments with a phone and a microcontroller. You read it beside the other high volumes, one part at a time, from grade 9 to grade 12.

**Milestone.** You can plan an experiment, state the uncertainty of each measurement, turn a curved relation into a straight line, fit it by least squares with an uncertainty in the slope, and build and calibrate a sensor with a microcontroller.

**Chapters.** Part I, Measurement (grades 9 and 10, with S14). 1 Units and the SI: what is a kilogram? The seven base units and the 2019 redefinition. 2 Uncertainty: how sure is a reading? Reading, random and systematic uncertainty, significant figures and the absolute and percentage forms. 3 Combining uncertainties: how sure is a calculated result? Simple rules for sums, products and powers. 4 Lab notebooks and reports: what should a record contain? The notebook, the report and the honest record of what went wrong. Part II, Graphs (grades 10 and 11, with S15 to S19). 5 Graphs that tell: what makes a good graph? Axes, units, error bars and scales. 6 Straight lines: how do you test a law? Linearising with squares, reciprocals and logarithms, and the slope with its uncertainty from steepest and shallowest lines. 7 Phones as labs: what can your phone measure? The sensors of a phone, their rates and noise, and phyphox. 8 Video analysis: how do you measure motion from a film? Tracker, scales and frame rates. Part III, Statistics and instruments (grades 11 and 12, with S20 to S22). 9 Spread and the mean: how many repeats do you need? Mean, standard deviation and the uncertainty of the mean. 10 Least squares: what is the best line? The least-squares line and the uncertainty of its slope, and the chi-squared test as a first idea. 11 Microcontrollers: how do you build your own instrument? An Arduino or ESP32 board with temperature, light, distance and acceleration sensors. 12 Calibration and good practice: how do you trust a sensor? Calibration, drift, bias, and the case of Millikan's selection of drops.

**Experiments.** Each chapter has one: (1) the period of a pendulum timed 50 times by hand, with a histogram and the standard deviation; (2) the thickness of a page from the stack and from a micrometer, with the two uncertainties compared; (3) the density of a coin and a stone, with the propagated uncertainty; (4) a bouncing-ball law found by linearising; (5) the phone sensors compared at rest, for their noise; (6) the speed of a toy car from a video in Tracker, with the scale error; (7) a microcontroller thermometer calibrated against ice water and a kitchen thermometer; (8) a microcontroller ultrasonic sensor that records the motion of a cart, compared with the phone accelerometer. Real data: Millikan's notebook data and his published drops (Holton 1978; Franklin 1981), and the question of which drops he kept; the CODATA values of the constants and how their uncertainties fell over time. Safety: a safety box with each experiment; the microcontroller runs from USB at 5 V.

**Simulations.** Short Go programs. `dice-mean`: means of many throws; the check is that the spread of the means falls as 1/√N. `fit`: least squares with the uncertainty of the slope; the check is the textbook example of Taylor (1997) to every digit given. `propagate`: Monte Carlo propagation of uncertainty; the check is the simple rules of chapter 3 for small uncertainties. `chi2`: data with known noise; the check is that the reduced chi-squared is near 1 for the true model and larger for a wrong one.

**Sources.** Taylor, *An Introduction to Error Analysis* (2nd edition, 1997); Hughes and Hase, *Measurements and their Uncertainties* (2010); Joint Committee for Guides in Metrology, *Evaluation of measurement data: Guide to the expression of uncertainty in measurement* (JCGM 100:2008); Staacks, Hütz, Heinke and Stampfer, "Advanced tools for smartphone-based experiments: phyphox" (*Physics Education* 53, 045009, 2018).

**Lean.** A few "A computer checked this" boxes: the least-squares slope and intercept as the solution of the normal equations; the mean minimises the sum of squared differences. These use Mathlib alone; Physlib/Units checks the units of the worked examples, and the chapter on the SI names the base units and dimensions that Physlib/Units encodes.

**Links.** Math 3.0: math3:S22 Statistics (mean, standard deviation, scatter plots and the least-squares line). Parts I and II need only math3:S13 and math3:S14 with math3:S18 for log graphs; part III needs math3:S22; see proposed change 8. Opens: F2.

**Misconceptions.** Many students think that one careful measurement is enough, and that repeating a measurement is only for catching mistakes (Allie, Buffler, Campbell and Lubben 1998). Many think that two results agree only if they are equal, not if their uncertainty ranges overlap (Buffler, Allie and Lubben 2001). Many think that the line of best fit must go through the first and last points or through the origin. Many think that more digits mean more accuracy. Many treat an outlier as an error to delete without a reason.

**For teachers.** Use the volume with the other high volumes: part I with S14, part II with S15 to S19, and part III with S20 to S22. The Vietnamese programme starts Vật lí 10 with a unit on measurement and error (Mở đầu); IB and AQA test the same skills in their practical work. A class set of microcontroller boards and sensors costs less than one data logger; one board per pair of students is enough.

### S24 Olympiad Physics: Mechanics

```yaml
code: S24
title: "Olympiad Physics: Mechanics"
slug: olympiad-physics-mechanics
shelf: S
level: high
grades: [11, 12]
prereqs: [S17]
math3: [math3:S24]
pages: 380
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** An olympiad problem has no formula to look up. You must find the physics, choose the method and check the answer. In this volume you learn the methods that solve hard mechanics problems: estimates, symmetry, conservation laws, frames of reference and small oscillations. You work through problems of the level of the International Physics Olympiad (IPhO), and you learn the calculus you need as you go.

**Milestone.** You can solve a problem from the mechanics part of the IPhO syllabus in about one hour, including problems with rigid bodies, non-inertial frames and small oscillations, and you can design and analyse a mechanics experiment as in the experimental round.

**Chapters.** Part I, Tools. 1 Calculus as physics uses it: what is a derivative and an integral, physically? Derivatives as rates, integrals as sums, small changes, separable equations and the cross product, built from the secants and rectangles of math3:S24. 2 Thinking before calculating: how do you check an answer? Estimates, dimensions, symmetry and limiting cases. Part II, Motion and forces. 3 Kinematics: how does each point of a rolling wheel move? Motion in a plane, relative motion and the instantaneous centre of rotation. 4 Statics: when does a stack of blocks fall? Equilibrium of rigid bodies, friction and stability, and Hooke's law with Young's modulus. 5 Particle dynamics: how does a bead slide on a moving wire? Newton's laws with constraints and drag. 6 Conservation laws: how does a rocket gain speed? Energy, momentum and angular momentum, collisions, and systems of variable mass. 7 Non-inertial frames: which way does a pendulum hang in a braking train? Inertial forces in linear and rotating frames (no Coriolis term, as in the syllabus). Part III, Rigid bodies and oscillations. 8 Rigid bodies: why does a yo-yo climb its string? Moments of inertia, the parallel axis theorem, rolling and slipping. 9 Oscillations: what is the period of a swinging ring? Small oscillations, the physical pendulum, damping and forced oscillations. 10 Gravitation: how long is a trip to Mars? Kepler's laws, conic orbits, energy and angular momentum in orbits, and Hohmann transfers. 11 Fluids: why does water climb a thin tube? Hydrostatics, Bernoulli's equation, and surface tension and capillarity. Part IV, Practice. 12 Experimental problems: how do you get the most from a simple apparatus? Planning, error analysis and the use of graphs in the experimental round. 13 Full problems: what does a real round look like? Past IPhO and national problems, worked in full with marking schemes.

**Experiments.** The experimental round uses simple apparatus, and so does this volume: (1) the coefficient of friction from the angle of a sliding stack and from a tipping box; (2) the moment of inertia of an irregular object from its period as a physical pendulum, with the parallel axis theorem; (3) a yo-yo or a rolling can on a slope, filmed, for rolling with and without slipping; (4) the surface tension of water from the rise in a thin tube or between two glass plates; (5) a damped oscillator on a spring with a phone, for the quality factor; (6) a past IPhO experimental problem rebuilt with household materials, with its full marking scheme. Real data: the positions of Mars from the NASA JPL Horizons system, for its orbit; Kater's reversible pendulum measurements of g (1818). Safety: a safety box with each experiment.

**Simulations.** Short Go programs. `rigid`: rolling and slipping on a slope with friction; the check is the closed-form time to start rolling without slipping. `rotating-frame`: a particle seen from a rotating frame; the check is that the inertial and rotating descriptions give the same path. `hohmann`: a Hohmann transfer from Earth to Mars; the check is the transfer time of about 259 days. `small-osc`: small oscillations of a rigid body about a stable point; the check is the period from the second derivative of the potential.

**Sources.** Gnädig, Honyek and Riley, *200 Puzzling Physics Problems* (2001); Morin, *Introduction to Classical Mechanics* (2008); Kleppner and Kolenkow, *An Introduction to Mechanics* (2nd edition, 2014); Irodov, *Problems in General Physics* (English edition, 1979).

**Lean.** A few "A computer checked this" boxes: the parallel axis theorem for a rod; the period of small oscillations from the curvature of the potential; Kepler's third law for ellipses. Physlib has the harmonic and damped harmonic oscillators, the simple pendulum, rigid bodies with angular momentum and kinetic energy, the moment of inertia of a solid sphere, and the vis-viva equation; the boxes cite these. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: math3:S24 Precalculus (functions, conics and polar form, secant slopes and areas by rectangles). The volume needs derivatives, integrals and simple differential equations beyond math3:S24; chapter 1 builds them from math3:S24, and the reader who wants more reads math3:N1 and math3:A1 next. See proposed change 9. Opens: S25.

**Misconceptions.** Strong students also hold common misconceptions under the pressure of a hard problem: many still treat "centrifugal force" as acting in an inertial frame, many forget that static friction can take any value up to its limit, and many apply conservation of energy where friction or an inelastic step removes energy (Rimoldini and Singh 2005). Many treat the angular momentum about different points as the same. Many trust an answer without checking its dimensions and limits; chapter 2 makes this a habit.

**For teachers.** The chapters map to the mechanics part of the IPhO syllabus (table in Standards). The Vietnamese national olympiad (VPhO) and the selection for IPhO follow a similar range. Let students struggle with a problem for 20 to 40 minutes before showing a method. Each chapter has problems graded from national to IPhO level, with marking schemes in the style of the IPhO.

### S25 Olympiad Physics: Fields, Waves, Heat and Modern Physics

```yaml
code: S25
title: "Olympiad Physics: Fields, Waves, Heat and Modern Physics"
slug: olympiad-physics-fields-waves-heat-and-modern-physics
shelf: S
level: high
grades: [12]
prereqs: [S16, S21, S24]
math3: []
pages: 400
physh: ["General Physics", "Physics Education Research"]
status: planned
```

**Why read it.** This volume finishes the IPhO syllabus. It takes electromagnetism, waves, optics, thermodynamics, relativity and quantum physics to the level of the olympiad, with the methods of S24. You learn to use Gauss's law, image charges, phasors and Carnot cycles as tools, and to read a physical situation that you have never seen before.

**Milestone.** You can solve a full IPhO theoretical problem in any area of the syllabus in about one hour and a half, and you can plan and analyse an electrical or optical experiment as in the experimental round.

**Chapters.** Part I, Electricity and magnetism. 1 Electrostatics: what is the field of a charged sphere? Gauss's law in integral form, symmetry and the method of images. 2 Conductors and dielectrics: why does a capacitor with glass store more charge? Conductors, dielectrics and capacitors, and energy in the field. 3 Magnetostatics and particle motion: how does a magnetic bottle trap particles? Ampère's law, the motion of charged particles, magnetic dipoles and magnetic materials with hysteresis. 4 Induction: why does a magnet float above a superconductor? Faraday's law, self and mutual inductance, and eddy currents. 5 Circuits: how does a radio choose a station? RC, RL and LC circuits, alternating current with phasors, resonance and non-linear elements. Part II, Waves and optics. 6 Oscillations and waves: what is the speed of a wave in a cable? Coupled oscillators, LC oscillations, the Doppler effect and shock waves. 7 Interference and diffraction: how sharp can a telescope image be? Multiple slits, gratings, thin films and resolving power. 8 Optics and light in matter: why is the sky blue and the sunset red? Geometric optics and instruments, photometry, refraction and dispersion, Brewster's angle and Malus's law. Part III, Heat. 9 Thermodynamics: what is the most efficient engine? The laws of thermodynamics, processes of ideal gases, cycles, entropy and equipartition. 10 Heat transfer and phase changes: how fast does a lake freeze? Conduction, radiation with the laws of Wien and Stefan-Boltzmann, and phase transitions. Part IV, Modern physics. 11 Relativity: how much energy does it take to make a particle? Lorentz transformations, energy and momentum, and collisions of fast particles. 12 Quantum physics: how big is an atom? Photons, matter waves, the uncertainty relation as an estimate, the Bohr model and the particle in a box. 13 Nuclei and particles: why does the Sun shine for billions of years? Binding energy, decays and reactions, and conservation laws in particle physics. Part V, Practice. 14 Experimental and full problems: what does an electrical or optical round need? Past IPhO problems with circuits, optics and heat, worked in full with marking schemes.

**Experiments.** Simple apparatus as in the experimental round: (1) the charge and discharge of a capacitor with a microcontroller, and the RC time constant fitted; (2) an RLC circuit from a coil, a capacitor and a resistor with a signal from a phone, for the resonance curve, read by a microcontroller; (3) the diffraction of a class 2 laser by a grating and by a single slit, for the resolving power; (4) Brewster's angle with a laser and a glass block or water, with a polariser; (5) the cooling of a hot can with and without black paint, for conduction and radiation; (6) the rings of Newton between a lens and a glass plate. Real data: the solar spectrum and its black-body fit from the reference ASTM G-173 tables; past IPhO problems and solutions from the official IPhO archive. Safety: a safety box with each experiment; low voltages only, and class 2 lasers.

**Simulations.** Short Go programs. `images`: a charge near a grounded plane and a grounded sphere by the method of images; the check is that the potential on the conductor is zero to rounding. `phasor`: an RLC circuit by phasors and by time steps; the check is that both give the same amplitude and phase. `grating`: N slits added as phasors; the check is the resolving power Nm. `cycle`: any cycle of an ideal gas; the check is that no cycle between two temperatures beats the Carnot efficiency. `box`: the levels of a particle in a box; the check is the ratio 1 : 4 : 9.

**Sources.** Gnädig, Honyek and Vigh, *200 More Puzzling Physics Problems* (2016); Purcell and Morin, *Electricity and Magnetism* (3rd edition, 2013); Schroeder, *An Introduction to Thermal Physics* (2000); Krotov, *Aptitude Test Problems in Physics* (English edition, 1990).

**Lean.** A few "A computer checked this" boxes: the resonance frequency of an LC circuit; the Carnot efficiency; the levels of a particle in a box. Physlib has the electromagnetic field and the magnetic fields of an infinite wire and a coil, electromagnetic plane waves, optics with polarisation, thermodynamics with the ideal gas and temperature, the canonical ensemble, Planck's law, special relativity with proper time and the hydrogen atom; the boxes cite these where the statement matches. The build checks the units of every displayed equation with Physlib/Units.

**Links.** Math 3.0: none in the catalogue; the closure of S24 gives math3:S24, with math3:S23 (complex numbers for phasors). The experimental problems use the error analysis of S23, parts I and II. The volume uses derivatives, integrals and simple differential equations from S24, chapter 1; see proposed change 9. Opens nothing on shelf S; the reader goes on to the university volumes.

**Misconceptions.** Strong students still mix up field and potential, and use Gauss's law where the symmetry does not allow it (Singh 2006). Many think that the voltage across each element of an AC circuit adds up as numbers, not as phasors. Many treat heat and work as functions of state in cycle problems (Meltzer 2004). Many think that the photon of a higher-frequency light is bigger. Many apply E = mc² as if the rest mass of a system were the sum of the rest masses of its parts.

**For teachers.** The chapters map to the IPhO syllabus sections on electromagnetism, oscillations and waves, thermodynamics, relativity and quantum physics (table in Standards). Many national teams train with these topics in the last school year; the volume suits a weekly training group. Each chapter has problems graded from national to IPhO level.

## Standards

The tables map each volume to four school programmes: the US Next Generation Science Standards (NGSS, 2013) by performance expectation; the Vietnamese general education programme of 2018 (Chương trình giáo dục phổ thông 2018, issued with Thông tư 32/2018/TT-BGDĐT), with Tự nhiên và Xã hội in grades 1 to 3, Khoa học in grades 4 and 5, Khoa học tự nhiên (KHTN) in grades 6 to 9 and Vật lí in grades 10 to 12; the College Board AP Physics courses in their revision for 2024-25; the IB Diploma Physics guide for first assessment in 2025; and the AQA A-level Physics specification 7408. A volume may cover more than the listed codes, and a listed code may be met by more than one volume. The order of the shelf differs from the Vietnamese order in two places: heat and gases come in grade 10 (S16), where the Vietnamese programme has them in Vật lí 12, and the gravitational field comes with circular motion in S17, where the Vietnamese programme has it as the elective topic 11.1.

### Elementary and middle

| Volume | Grades | NGSS | Vietnam GDPT 2018 |
| --- | --- | --- | --- |
| S1 Pushes and Pulls | 1, 2 | K-PS2-1, K-PS2-2 | No force topic in Tự nhiên và Xã hội 1 to 2; forces come in KHTN 6 (Lực), so S1 is ahead of the programme |
| S2 Light and Sound | 1, 2 | 1-PS4-1, 1-PS4-2, 1-PS4-3, 1-PS4-4 | Khoa học 4: Ánh sáng, Âm thanh |
| S3 Hot and Cold | 2, 3 | K-PS3-1, K-PS3-2, 2-PS1-1, 2-PS1-4 | Khoa học 4: Nhiệt (nhiệt độ, vật dẫn nhiệt) |
| S4 Magnets and Electricity | 3, 4 | 3-PS2-3, 3-PS2-4, 4-PS3-2 | Khoa học 5: mạch điện đơn giản, vật dẫn điện và vật cách điện; KHTN 7: Từ |
| S5 Earth, Moon and Sky | 3, 4 | 1-ESS1-1, 1-ESS1-2, 5-ESS1-1, 5-ESS1-2 | Tự nhiên và Xã hội 1 to 3: Trái Đất và bầu trời; KHTN 6: Trái Đất và bầu trời |
| S6 Measuring the World | 4, 5 | 5-PS1-2, 5-PS1-3 | KHTN 6: Các phép đo |
| S7 Energy and Machines | 4, 5 | 4-PS3-1, 4-PS3-2, 4-PS3-3, 4-PS3-4, 5-PS3-1 | Khoa học 5: Năng lượng; KHTN 8: Tác dụng làm quay của lực (đòn bẩy) |
| S8 Motion and Forces | 6, 7 | MS-PS2-1, MS-PS2-2, MS-PS2-4, MS-PS3-1 | KHTN 6: Lực; KHTN 7: Tốc độ |
| S9 Matter and Particles | 6, 7 | MS-PS1-1, MS-PS1-4 | KHTN 6: Các thể của chất; KHTN 8: Khối lượng riêng và áp suất |
| S10 Sound and Light Waves | 7, 8 | MS-PS4-1, MS-PS4-2, MS-PS4-3 | KHTN 7: Âm thanh, Ánh sáng; KHTN 9: Ánh sáng (khúc xạ, thấu kính) |
| S11 Electricity and Magnetism at School | 7, 8 | MS-PS2-3, MS-PS2-5 | KHTN 7: Từ; KHTN 8: Điện; KHTN 9: Điện, Điện từ |
| S12 Energy, Resources and Climate | 8 | MS-PS3-3, MS-PS3-4, MS-PS3-5, MS-ESS3-5 | KHTN 6: Năng lượng; KHTN 8: Nhiệt; KHTN 9: Năng lượng với cuộc sống |
| S13 Space and the Universe | 8 | MS-ESS1-1, MS-ESS1-2, MS-ESS1-3 | KHTN 6: Trái Đất và bầu trời; Vật lí elective topic 10.2 (Trái Đất và bầu trời) |

### High

| Volume | NGSS | Vietnam Vật lí 10 to 12 | AP Physics | IB Physics | AQA A-level 7408 |
| --- | --- | --- | --- | --- | --- |
| S14 Motion and Newton's Laws | HS-PS2-1 | Vật lí 10: Mở đầu, Động học, Động lực học, Biến dạng của vật rắn | AP 1 units 1, 2; AP C Mechanics units 1, 2 | A.1, A.2 | 3.4.1.1, 3.4.1.3 to 3.4.1.5, 3.4.2 |
| S15 Energy, Momentum and Rotation | HS-PS2-2, HS-PS2-3, HS-PS3-1, HS-PS3-2 | Vật lí 10: Công, năng lượng, công suất; Động lượng; mômen lực in Động lực học | AP 1 units 3 to 6 and 8; AP C Mechanics units 3 to 6 | A.2, A.3, A.4 | 3.4.1.2, 3.4.1.6 to 3.4.1.8; option 3.11 (rotation) |
| S16 Heat and Gases | HS-PS3-1, HS-PS3-2, HS-PS3-4, HS-ESS2-4 | Vật lí 12: Vật lí nhiệt, Khí lí tưởng | AP 2 unit 9 | B.1, B.2, B.3, B.4 | 3.6.2 |
| S17 Oscillations, Circular Motion and Gravitation | HS-PS2-4, HS-ESS1-4 | Vật lí 10: Chuyển động tròn; Vật lí 11: Dao động; elective topic 11.1 (Trường hấp dẫn) | AP 1 units 2, 6, 7; AP C Mechanics units 2, 6, 7 | A.2 (circular motion), C.1, D.1 | 3.6.1, 3.7.1, 3.7.2 |
| S18 Waves and Optics | HS-PS4-1, HS-PS4-3, HS-PS4-5 | Vật lí 11: Sóng; elective topic 11.2 (Truyền thông tin bằng sóng vô tuyến) | AP 2 units 13, 14 | C.2, C.3, C.4, C.5 | 3.3 |
| S19 Electric Circuits | HS-PS3-1, HS-PS3-3 | Vật lí 11: Dòng điện, mạch điện; elective topic 11.3 (Mở đầu về điện tử học) | AP 2 unit 11; AP C E&M unit 11 | B.5 | 3.5 |
| S20 Electric and Magnetic Fields | HS-PS2-4, HS-PS2-5, HS-PS3-5 | Vật lí 11: Trường điện; Vật lí 12: Trường từ; elective topic 12.1 (Dòng điện xoay chiều) | AP 2 units 10, 12; AP C E&M units 8 to 10, 12, 13 | D.2, D.3, D.4 | 3.7.3, 3.7.4, 3.7.5 |
| S21 Quanta, Atoms and Nuclei | HS-PS1-8, HS-PS4-3, HS-PS4-4 | Vật lí 12: Vật lí hạt nhân và phóng xạ; elective topic 12.3 (Vật lí lượng tử) | AP 2 unit 15 | E.1, E.2, E.3, E.4 | 3.2, 3.8 |
| S22 Relativity and the Cosmos | HS-ESS1-1, HS-ESS1-2, HS-ESS1-3 | Not in the programme | Not in AP | A.5, C.5 (redshift), E.5 | Options 3.9 (Astrophysics) and 3.12.3 (special relativity) |
| S23 Experiments and Data | Science and engineering practices 3, 4 and 5 | Vật lí 10: Mở đầu (sai số); the practical work of every grade | The science practices of all four courses | Tools (experimental techniques, technology, mathematics) and the inquiry process | 3.1 and the 12 required practicals |
| S24 Olympiad Physics: Mechanics | Beyond NGSS | Beyond the programme; the range of the national olympiad (VPhO) | AP C Mechanics units 1 to 7, in more depth | Beyond HL | Beyond the specification |
| S25 Olympiad Physics: Fields, Waves, Heat and Modern Physics | Beyond NGSS | Beyond the programme; the range of the national olympiad (VPhO) | AP C E&M units 8 to 13, in more depth | Beyond HL | Beyond the specification |

The AP courses after the revision for 2024-25: AP Physics 1 has units 1 to 8 (kinematics; force and translational dynamics; work, energy and power; linear momentum; torque and rotational dynamics; energy and momentum of rotating systems; oscillations; fluids), AP Physics 2 has units 9 to 15 (thermodynamics; electric force, field and potential; electric circuits; magnetism and electromagnetism; geometric optics; waves, sound and physical optics; modern physics), AP Physics C Mechanics has units 1 to 7 as in AP Physics 1 without fluids, and AP Physics C Electricity and Magnetism has units 8 to 13. The IB themes are A (space, time and motion), B (the particulate nature of matter), C (wave behaviour), D (fields) and E (nuclear and quantum physics); A.4, A.5, B.4, D.4 and E.2 are HL only, and S15, S20, S21 and S22 teach them to the HL depth without calculus.

### IPhO syllabus

S24 and S25 cover the IPhO syllabus as it stands on the IPhO website (Statutes and syllabus). The syllabus has four parts: general principles, theoretical skills, experimental skills and mathematics. The table maps each section to the chapters of S24 and S25. Where the syllabus sets a limit, the volume keeps it: kinematics without the Coriolis term, torque balance in one and two dimensions, Kepler's first and third laws without derivation, hydrogen-like atoms with circular orbits only, Planck's law qualitative, and no partial derivatives.

| IPhO syllabus section | S24 chapters | S25 chapters |
| --- | --- | --- |
| General: estimates, dimensions, symmetry, limiting cases | 2 | used in all |
| Mechanics: kinematics | 3 | none |
| Mechanics: statics | 4 | none |
| Mechanics: dynamics (energy, momentum, angular momentum, non-inertial frames, moments of inertia) | 5, 6, 7, 8 | none |
| Mechanics: celestial mechanics | 10 | none |
| Mechanics: hydrodynamics, with surface tension | 11 | none |
| Electromagnetic fields: basic concepts | none | 1, 3 |
| Electromagnetic fields: integral forms of Maxwell's equations, image charges | none | 1, 3, 4 |
| Electromagnetic fields: interaction of matter with fields (permittivity, ferromagnetism, hysteresis, eddy currents, particle motion) | none | 2, 3, 4 |
| Electromagnetic fields: circuits (RC, RL, AC, phasors, non-linear elements) | none | 5 |
| Oscillations and waves: single oscillator | 9 | 6 |
| Oscillations and waves: waves, Doppler effect, shock waves | none | 6 |
| Oscillations and waves: interference and diffraction | none | 7 |
| Oscillations and waves: electromagnetic waves in matter, geometrical optics and photometry, optical devices | none | 8 |
| Relativity | none | 11 |
| Quantum physics: probability waves | none | 12 |
| Quantum physics: structure of matter | none | 12, 13 |
| Thermodynamics: classical thermodynamics | none | 9 |
| Thermodynamics: heat transfer and phase transitions | none | 10 |
| Thermodynamics: statistical physics (equipartition, Boltzmann factor, Wien and Stefan-Boltzmann) | none | 9, 10 |
| Experimental skills (safety, measurement, accuracy, uncertainty, data analysis) | 12 | 14; with S23 |
| Mathematics: algebra, functions, geometry, vectors, complex numbers | 1, with math3:S23 and math3:S24 | used in all |
| Mathematics: statistics | with S23 and math3:S22 | with S23 |
| Mathematics: calculus, approximations and numerical methods | 1 | used in all |

## Concept homes

Many concepts on this shelf have their home on a university shelf: kinematics, Newton's laws, momentum, energy, gravitation and Kepler's laws in M1; oscillations, waves, standing waves and the Doppler effect in M2; hydrostatics, buoyancy and Bernoulli's equation in M5; the decibel in M6; Coulomb's law, Gauss's law, capacitance, the Lorentz force, Faraday's and Lenz's laws and Millikan's experiment in E1; Snell's law, polarisation, interference and diffraction in E3; the photoelectric effect, black-body radiation, Rutherford scattering, the Bohr model, Franck and Hertz and de Broglie in Q1. The school volumes teach these at school depth and link to the home. The table lists the concepts whose home is on this shelf: the first school treatment, the home activity or the school method that no university volume repeats.

| Concept | Home |
| --- | --- |
| Pushes and pulls as the start of forces | S1 |
| Shadows and light that travels in straight lines | S2 |
| Heat that flows from warm to cold; reading a thermometer | S3 |
| The simple circuit; conductors and insulators | S4 |
| Day and night, the phases of the Moon | S5 |
| Standard units; measuring many to find one | S6 |
| Simple machines; energy that changes form | S7 |
| Distance-time graphs | S8 |
| The particle model and the states of matter; density | S9 |
| The pinhole camera and the image in a plane mirror | S10 |
| Series and parallel rules at school level; the electromagnet; electrical safety at home | S11 |
| The home energy budget in kWh; efficiency; the greenhouse effect at school level; the Keeling curve | S12 |
| The seasons; Eratosthenes; parallax and the light-year at school level | S13 |
| Free-body diagrams as the school method for any force problem | S14 |
| Hooke's law and Young's modulus measured at home | S14 |
| Energy bar charts | S15 |
| Specific and latent heat measured with a kettle; the school gas laws | S16 |
| g from a pendulum; the mass of Jupiter from its moons | S17 |
| The wavelength of light from a CD and a hair | S18 |
| Internal resistance and the voltage divider with a sensor | S19 |
| The transformer and the national grid | S20 |
| Planck's constant from LEDs | S21 |
| The GPS clock correction | S22 |
| Significant figures, school uncertainty rules, and the microcontroller lab | S23 |
| Olympiad problem methods: estimates, limiting cases, the instantaneous centre | S24 |
| Olympiad problem methods in electromagnetism and heat: images, phasors, cycles | S25 |

## Proposed changes

Applied to the catalogue on 2026-12-17: items 1 to 8 (item 8 with math3:S14 in the catalogue, and math3:S22 named in the text of part III) and item 10 (S16 needs S12 and S15). Item 9 needs no change to the catalogue; the plan of S24 keeps the note.

These are proposals for the catalogue. The catalogue is not changed; the blocks above copy it exactly. Changes 1 to 8 add or move a `math3` entry so that the field names the Math 3.0 volume whose tools the volume uses; each one stays within the grades of the volume and keeps the rule that levels never go down.

1. **S6: math3:S4 to math3:S6.** S6 reads decimals of a centimetre and a kilogram, and divides by 10, 100 and 1000; math3:S6 Decimals and Percent teaches these in grades 4 and 5.
2. **S9: add math3:S9.** Density is a rate, mass per volume; math3:S9 Ratio and Rate is in grades 6 and 7, the grades of S9.
3. **S11: add math3:S11.** S11 rearranges V = IR and adds reciprocals for parallel resistors; math3:S11 Expressions and Equations is in grades 6 to 8.
4. **S12: add math3:S14.** S12 fits trend lines to energy and climate data, such as the Keeling curve; math3:S14 Linear Functions is in grade 8, the grade of S12.
5. **S14: math3:S14 to math3:S15.** S14 uses the quadratic x = v₀t + at²/2 and scientific notation with negative exponents; math3:S15 Polynomials and Quadratic Equations is in grade 9, and its closure includes math3:S14.
6. **S18: add math3:S18.** The decibel scale needs logarithms; math3:S18 Exponentials and Logarithms is in grades 10 and 11. Without it, S18 would teach the decibel by the rule "10 dB is 10 times the intensity" only.
7. **S21: add math3:S21.** Random decay needs probability and the square-root rule for counts; math3:S21 Counting and Probability is in grades 11 and 12.
8. **S23: math3:S22 to math3:S14, and name math3:S22 for part III.** S23 is read from grade 9, but math3:S22 Statistics is in grades 11 and 12. Parts I and II need only math3:S13 and math3:S14. Either the catalogue lists math3:S14 and part III names math3:S22 in its text, or the catalogue keeps math3:S22 and the grades of S23 note that part III is for grades 11 and 12.
9. **S24 and S25: the calculus exception.** The IPhO syllabus needs derivatives, integrals and simple differential equations, but math3:S24 Precalculus stops at secant slopes and areas by rectangles, and math3:N1 cannot be a prerequisite of a high volume because levels never go down. The proposal keeps math3:S24 and adds a note to the catalogue that chapter 1 of S24 is a self-contained course in the calculus physics uses, built on math3:S24, with math3:N1 and math3:A1 as the next reading. S25 then uses the calculus of S24, chapter 1.
10. **S12 opens no volume.** No school volume names S12 as a prerequisite, so a reader who skips it loses no access. Consider S12 as a prerequisite of S16, whose chapter on the Earth's energy balance builds on the greenhouse effect of S12; S12 is in grade 8 and S16 in grade 10, so the order holds.
