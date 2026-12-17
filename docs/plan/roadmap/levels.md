# Levels and the reader

This file defines the six levels of Physics 3.0. A level says who the reader is at the start of a volume, what the volume promises at the end, how the volume speaks and looks, how large it is, what the reader does with their hands, and what a computer checks. It is an attribute of the volume, separate from its code. The levels are ordered: elementary, middle, high, undergraduate, graduate, research. They are the levels of Math 3.0, so that a reader can read the two series side by side.

## The reader

The reader is a self-learner who learns in company. They study alone from the page, with no teacher to explain a hard step, and they want to share what they learn: with a study group, a parent or a child, a forum, a friend who reads the same volume. Every design choice serves that reader:

- Every step is on the page. Nothing needs a lecture to be understood.
- Every claim can be checked: by a derivation the reader can follow, by an experiment the reader can do or whose data the reader can download, or by a program the reader can run.
- Every chapter gives the reader something to show and something to talk about: a measurement they made, a plot they drew, a puzzle to give a friend, a question that the chapter leaves open.

## Summary

| Level | Usual age or stage | Reader at the start | Pages | Chapters | Hands-on | Lean target |
| --- | --- | --- | --- | --- | --- | --- |
| elementary | 5 to 11, school years 1 to 5 | Can speak and listen; reads with an adult at first | 120 to 200 | 8 to 12 short | An activity on most page spreads, with things from the kitchen and the garden | Not shown; the arithmetic of the numbers in the text is checked by the build |
| middle | 11 to 14, school years 6 to 8 | The elementary volumes and Math 3.0 to the same grade | 200 to 280 | 8 to 12 | One experiment in each section, with a phone or simple materials | Not shown; the formulas and the numbers are checked by the build |
| high | 14 to 18, school years 9 to 12 | The middle volumes; Math 3.0 to the same grade | 250 to 400 | 8 to 12 | One experiment in each chapter, with a data analysis; phone sensors and a microcontroller from S23 | A few "a computer checked this" boxes: units, and the algebra of key derivations |
| undergraduate | University years 1 to 4 (field `year`) | The high volumes or the prerequisites named, and the Math 3.0 volumes named | 300 to 500 | 8 to 14 | A lab in most chapters: home labs with a phone, a microcontroller and cheap parts, plus analyses of real published data | Lean boxes for the mathematical steps of the main derivations and for the units of every displayed equation |
| graduate | Master's and the first years of a PhD | The undergraduate volumes of the area | 350 to 550 | 8 to 14 | Analyses of real data from the experiments of the field, and simulations that reproduce published results | Lean boxes where Mathlib or Physlib has the tools; units of every displayed equation |
| research | A PhD student entering a field, or a researcher from another field | The graduate volumes of the area | 300 to 500 | 8 to 12 | Reproductions of published results from open data and open code | What Mathlib and Physlib can state; the rest with a written reason |

The year field of an undergraduate volume says when a student usually reads it:

- Year 1, the core of every physics degree: M1 Mechanics, M2 Oscillations and Waves, E1 Electricity and Magnetism, Q1 Modern Physics, F1 Estimation, Scaling and Dimensional Analysis, F2 Measurement and Uncertainty, F3 Mathematical Methods I, with A1 Astronomy and B1 Physics of Everyday Things as the first electives.
- Year 2: M3 Analytical Mechanics, E2 Electronics, E3 Optics, T1 Thermal Physics, Q2 Quantum Mechanics, R1 Special Relativity, F4 Mathematical Methods II, F5 Computational Physics, F6 Data Analysis, with F7 History of Physics and B2 Energy and Environmental Physics.
- Year 3: E4 Electrodynamics, T2 Statistical Mechanics, Q3 Advanced Quantum Mechanics, H1 Nuclear and Particle Physics, M4 Nonlinear Dynamics, M5 Fluid Mechanics, F8 Experimental Methods, A2 Stars, B3 Biological Physics.
- Year 4: C1 Solid State Physics, C5 Semiconductors, Q4 Atomic and Molecular Physics, Q5 Quantum Information, R2 Gravitation, A3 Galaxies and Cosmology, M6 Acoustics, B4 Geophysics.

Inside the undergraduate level, a prerequisite may not have a larger year than the volume.

## Design for each level

The chapter standard (../40-the-chapter.md) holds for every level. This table adds what changes.

| Part | elementary | middle | high | undergraduate | graduate | research |
| --- | --- | --- | --- | --- | --- | --- |
| Voice | Very short sentences, about 10 words; "you" and "we"; one new word on a page | Short sentences; the reason for each rule | Plain English (ASD-STE100); derivations in words and symbols | Plain English | Plain English, with the terms of the field | Plain English, with the terms of the field and the literature |
| Opening of a chapter | Something to see or do in daily life, with a large picture | A puzzle from daily life that a measurement answers | A question about the world that the chapter answers | A phenomenon or a measurement that the chapter explains | The question of the field that the chapter serves | The open question and why it matters now |
| Figures | A picture on every page, and most pages are more picture than text; a picture for each step of each activity | At least one figure on every page, and two on most pages | At least one figure on every page, about one for each 300 words | At least one figure on every page, about one for each 350 words | At least one figure for each 450 words, and one for each main result | At least one figure for each 600 words, and one for each main result and each data set |
| Experiments | An activity on most spreads: a safe kitchen experiment with a "with an adult" mark where needed | One in each section, with a phone sensor app or simple materials; record, draw, explain | One in each chapter with a full analysis: uncertainty, a graph, a fit | A home lab in most chapters, and one real-data analysis in each chapter | Real data in most chapters: published data sets, open data of large experiments | Reproduction of a published result in most chapters |
| Numbers | Counting and comparing; "about" and "more than" | Units, simple ratios, order of magnitude | Significant figures, uncertainties, scientific notation | Error propagation, fits, dimensional checks on every result | As undergraduate, plus the comparison with the world value and its uncertainty | As graduate, plus the state of the measurement and its tensions |
| Worked examples | Many, step by step, with pictures | Many, with each step named | Several in each section | Several in each section | One or two in each section | Model calculations |
| Check yourself | After each page spread: two or three questions, answers upside down on the same page | After each section, answers at the end of the chapter | After each section | Short questions after each section, answers at the end of the chapter | At the end of a section | None; problems only |
| Problems | 10 to 20 for each chapter, all with answers; games and hands-on tasks | 15 to 25, all answers | 15 to 25, solutions to ★ and ★★, hints to ★★★ | At least 15, on a ladder ★ to ★★★, with estimation, derivation, computation and data problems | At least 12, with hints | Problems and projects from the literature, with sources |
| Derivation | No formula; "why it happens" with pictures | First formulas from a pattern in measured data | Derivations from Newton's laws, conservation and fields, with algebra and trigonometry | Full derivations with calculus and the methods of F3 and F4 | Full derivations, or exact citations | Derivations, or the structure of an argument with its sources |
| Simulation | Not shown; an animation on the site | A slider on the site; a picture of what it shows | Short Go programs the reader can run and change, on the site and in the book | Go programs in most chapters; the reader changes them in the problems | Go programs that reproduce published results | Research codes cited; Go programs for the model calculations |
| Notes | "Did you know?" boxes with history and the world | The same | History, careers, where the subject goes | History, where it goes, other books | The literature | The literature, open problems, running experiments, and the state date |
| Lean | Not shown | Not shown | "A computer checked this" boxes, rare | Lean boxes (../43-lean.md) | Lean boxes where they help | Lean statements of the main results where they exist |
| Safety | Every activity marked; no heat, mains, lasers or chemicals without an adult | The same, with the reason for each rule | A safety box for each experiment | A safety box for each home lab | Lab safety by reference | Not needed |
| For adults | A note for parents and teachers at the start of each chapter: the goal, the common ideas children bring, how to help | A note for teachers | A note for teachers | None | None | None |

### Figures at every level

The figure targets of the table are minimums. The author asked for many figures in every volume. These rules hold at every level:

1. Each chapter opens with a large figure.
2. When a picture can explain an idea, the picture comes first.
3. Each main idea, each worked example and each derivation has a picture.
4. Each problem with forces has a free-body diagram.
5. Each experimental set-up has a drawing.
6. Each data set has a plot with error bars.
7. At least one problem in three has a figure.
8. From the high level up, each chapter has at least three moving figures on the site.
9. When in doubt, add a figure.

## What makes a volume good for self-study

These hold at every level and are checked by the second reading (../48-quality.md).

1. **A reason to read.** Each volume starts with "Why read it", and each chapter with a question about the world that the reader wants answered. The answer comes in the chapter.
2. **Clear goals and a clear end.** Goals at the start of each chapter, a summary at the end, and a milestone for the volume.
3. **Small steps.** One new idea at a time, each with an example or a measurement first.
4. **Physics is measured.** Every law comes with the evidence for it: an experiment the reader does, or real data the reader analyses. The reader learns how we know, not only what we know.
5. **Active learning.** Predict before you look: many sections ask the reader to predict the outcome of an experiment or a calculation before the text gives it. Check-yourself questions, worked examples to redo, problems on a ladder, solutions to check the work.
6. **Common misconceptions named.** Each chapter names the wrong ideas that readers often bring (heavier things fall faster, current is used up, cold flows in) and shows the experiment that settles them. The list draws on physics education research.
7. **Spaced review.** Each chapter reviews the earlier ideas it uses; each part ends with mixed problems.
8. **Pictures that teach.** Each figure shows an idea, is computed from the same numbers as the text, and reads in grey.
9. **The human side.** Short notes on the people who found the ideas, the experiments that failed first, and where the ideas are used today.
10. **Something to share.** Each chapter ends with "Talk about it": two or three questions with no single answer, for a study group or a forum, and one thing to show a friend.
11. **A path forward.** Each volume ends with "Where to go next": the volumes that it opens, with one sentence on each.
12. **Honest difficulty.** Hard parts are marked as hard, with a suggestion for a first reading.
