---
title: "Lab: close one slit, then the other"
---

The experiment of 2013 needs an electron microscope and a beam of ions to cut the slits. With light you can do the same at home in an evening. You scratch two fine lines into black paint, close one of them, and watch a dark place become bright.

::: lab lab:wfn-two-slits (Close one slit, then the other) {kind=home kit=optics}
*Goal.* Compare three patterns on a wall: slit 1 open, slit 2 open, both open. Show that a place that is dark with both slits open gets light when you close one. Find the distance between the slits from the pattern.

*Kit.* A red laser pointer of class 2, with less than $\qty{1}{mW}$, that you can fix and leave on. Its wavelength is printed on the label. A microscope slide, $\qty{75}{mm}$ long and $\qty{25}{mm}$ high. Black spray paint, or black ink that dries hard. Two new razor blades, a steel ruler, adhesive tape, books, a sheet of white paper, a pencil and a tape measure. A wall about $\qty{3}{m}$ away in a room that you can make dark. For the last part, a phone with a light sensor and an app that shows its reading in lux.

The trick is in the slide, @fig:wfn-lab-slide. You make two scratches at once, with two blades held flat against each other. One blade is shifted along the other by $\qty{8}{mm}$. So the lines run side by side in the middle, and at each end there is a stretch with one line only. Slide the glass along, and the laser passes from slit 1 to both slits and on to slit 2. Nothing else changes.

::: figure fig:wfn-lab-slide {fig=q2-01-lab-slide width=1}
The slide of the lab. (a) The two blades, one shifted along the other, seen from the side. (b) The scratches in the black paint, with their distance drawn much too large. The three circles show where the laser spot hits: slit 1 only, both slits, slit 2 only.
:::

*Make the slide.*

1. Paint one side of the slide with a thin, even coat, and let it dry overnight. Hold it against a lamp: you must not see the lamp through it.
2. An adult puts the two blades flat together, shifts one by $\qty{8}{mm}$ along the other, and tapes them together above the edges. Both edges must touch a flat table at the same time.
3. Lay the slide on the table, paint up, and the ruler on it along the long side. Draw the pair of blades once along the ruler, for about $\qty{10}{mm}$, with light pressure. The edge of a blade is about $\qty{37}{mm}$ long, so the lines become about $\qty{47}{mm}$ long.
4. Turn your back to the Sun and look through the slide at a bright part of the sky. You should see one thin line at each end, and a double line between them.

*Set up.* @fig:wfn-lab-setup shows it from the side.

5. Fix the laser on a thin book, level, so that its beam runs along the table and hits the wall. Let it warm up for five minutes, and do not touch it again.
6. Tape the ruler to the table, straight across the beam. Stand the slide on its long edge against the ruler, close to the edge of the table that faces the wall. The scratches are now horizontal. Raise the laser or the ruler until the beam hits the double line.
7. Darken the room and tape the paper to the wall. The light from horizontal slits spreads up and down, so the pattern is a column of short bright stripes.

::: figure fig:wfn-lab-setup {fig=q2-01-lab-setup width=1}
The set-up from the side, not to scale. The laser stays fixed. The slide moves along a ruler, at a right angle to the page, and the pattern stays at its place on the wall.
:::

*Measure.*

8. With both slits in the beam, mark the middle of the central bright stripe with a pencil line. Mark the middles of two bright stripes above and two below. Mark the first dark place below the centre with a cross.
9. Push the slide along the ruler until only slit 1 is in the beam. Look at the cross. Then push it back past the double part, until only slit 2 is in the beam, and look at the cross again.
10. Measure the distance from the outer mark at the top to the outer mark at the bottom, and the distance from the slide to the wall.
11. Read the light sensor of the phone at the centre and at the cross, for each of the three positions of the slide. Put a piece of black card with a $\qty{4}{mm}$ hole over the sensor first, so that it sees only a part of one stripe. Take one reading with the laser covered.

::: safety
A laser of class 2 is safe only because you blink. Never look into the beam or into its reflection from a mirror, a blade or the glass. Keep the beam at the height of the table, far below the eyes of everybody in the room, and let it end on the wall. Do not use a stronger laser. Pointers without a label are often much stronger than allowed. New razor blades cut at a touch: an adult handles them, with the tape on, and puts them into a closed tin afterwards. Spray paint outdoors.
:::
:::

## What you should see

With one slit in the beam there is one tall soft patch on the wall, brightest in the middle. With both, the same patch is cut into stripes. The cross is dark. Now close slit 2 by pushing the slide. The stripes vanish, and there is light on the cross. Close slit 1 instead, and there is light on the cross as well. @fig:wfn-lab-patterns shows a computed picture of the three patterns.

::: figure fig:wfn-lab-patterns {fig=q2-01-lab-patterns width=1}
The light on the wall, computed for the simulated slide: (a) slit 1, (b) both slits, (c) slit 2. The height is measured from the centre of the pattern. The dots mark the centre and the cross at the first dark place.
:::

This is the opening of the chapter, on your own wall. Each slit by itself lights the cross. Together they leave it dark.

## The analysis

*Simulated readings.* The numbers here come from a computer model of the lab, not from a measurement. The model has $\lambda = \qty{650}{nm}$, a wall at $\qty{3.05}{m}$, and scratches $\qty{0.040}{mm}$ and $\qty{0.044}{mm}$ wide. Use your own readings in the same way.

*The distance of the slits.* The outer marks belong to the second bright stripe above and the second one below. They are $\qty{76}{mm}$ apart, which is four stripes, so one stripe takes $\qty{19.0}{mm}$. By @eq:wfn-two-slit two bright stripes lie an angle $\lambda/d$ apart. On a wall at the distance $L$ this is the length $\lambda L/d$, so
$$ d = \frac{\lambda L}{\qty{19.0}{mm}} = \frac{\qty{650}{nm} \times \qty{3.05}{m}}{\qty{19.0}{mm}} = \qty{0.104}{mm} . $$
The label of a red pointer gives its wavelength only as 630 to $\qty{680}{nm}$. That makes $d$ uncertain by about 4 percent, more than the ruler does. A razor blade is $\qty{0.10}{mm}$ thick. The distance of the two edges should be the same, and it is.

*Do the counts add?* The sensor shows the light in lux, which is proportional to the number of photons that arrive each second. @tbl:wfn-lab-light has the readings. With the laser covered the sensor showed 0.3 lux, and this has to be subtracted from each of them.

| Place | Slit 1 | Slit 2 | Both slits | Sum of the two | Amplitudes added |
|---|---|---|---|---|---|
| centre | 11.1 | 14.0 | 47.7 | 25.1 | 50.0 |
| cross | 9.6 | 11.3 | 1.2 | 20.9 | 0.1 |

: Simulated readings of the light in lux, with the dark reading of 0.3 lux already subtracted. The last column is $(\sqrt{P_1} + \sqrt{P_2})^2$ for the centre, and $(\sqrt{P_1} - \sqrt{P_2})^2$ for the cross. {#tbl:wfn-lab-light}

The sum fails at both places. At the centre it gives half of the measured light, and at the cross 17 times too much. The amplitudes do far better. They still miss a little: the cross is not as dark as they say, and the centre not as bright. The hole in the card is $\qty{4}{mm}$ wide, and a stripe is $\qty{19}{mm}$ from the next. So the sensor averages over a part of the stripe. With this average the amplitudes give 48.7 and 1.2 lux.

What did you test? The laser sends about $10^{15}$ photons a second, so this is not an experiment with one particle at a time. But the rule for the pattern is the one of @sec:wfn-two-slits. With the light turned down until single photons arrive, the same stripes build up dot by dot. The test with three slits in @sec:wfn-three-slits did that.

*If it fails.* No stripes in the patch: the beam hits only one line, so move the laser up or down by a millimetre. A bright spot in the middle that never changes: light passes through the paint, so paint again. Stripes that fade to one side: the lines are not parallel, or one is much wider, so draw a new pair on the free part of the slide.

::: check chk:wfn-lab
1. You draw a second pair with a piece of paper between the blades, so the slits are twice as far apart. What happens to the stripes, and what to the wide patch?
2. You close slit 2 by pushing the slide, and the cross becomes bright. A friend says: "The slide moved, so the whole pattern moved too." Which mark on the paper shows that this is not so?
3. The two slits are not equally wide. Why is the cross then not fully dark, even for a tiny sensor?
:::
