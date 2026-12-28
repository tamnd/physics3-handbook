---
title: "Lab: a rainbow at home"
---

Around 1304 Theodoric of Freiberg filled a round glass flask with water and followed the light through it [@boyer1959]. He wanted to learn how a single raindrop works. A round glass of water from the kitchen does the same. In a plane across the glass it bends and reflects light as a drop does, so it throws a small rainbow on a card. With a ruler you can measure the rainbow angle of @sec:col-rainbow. A garden hose then makes a real bow outdoors, and a glass of milky water makes a sunset in the hand.

::: lab lab:col-rainbow (A rainbow at home) {kind=home kit=phone}
*Goal.* Throw the bow of a round glass of water on a card, and measure where its red edge falls at five distances. Find the rainbow angle from the slope of a line. Measure the bow of a garden hose against the height of the Sun. See the colours and the polarisation of light scattered by milky water.

*Kit.* A round, straight-sided glass about $\qty{7}{cm}$ across, filled with water. A white card of size A3 with a slot $\qty{8}{cm}$ wide and $\qty{2}{cm}$ high cut in its middle. A bright torch at least $\qty{2}{m}$ away, at the height of the glass. Sunlight through a window also works when the Sun is within a few degrees of the horizon. A ruler, a tape measure and a book to stand the card on. For the second part, a garden hose with a spray nozzle, a stick $\qty{1}{m}$ long and a phone with the free app phyphox. Its Inclination tool reads angles. For the third part, a clear glass of water with a few drops of milk, and polarising film or polarised sunglasses.

::: safety
Never look at the Sun, directly or through the glass of water. In the hose part the Sun is behind you, so keep it there. Never look into a bright torch from close by. Keep water away from sockets, leads and the torch charger, and wipe up spills at once.
:::

@fig:col-lab-setup shows the setup for the first part.

::: figure fig:col-lab-setup {fig=b1-10-lab-setup width=1}
The first part seen from above, to scale. Light comes up the page through a slot in a white card and falls on a round glass of water $\qty{7}{cm}$ across. The card stands at the distance $d$ from the centre of the glass. The rainbow ray of red light leaves the glass near its edge, at $\qty{42.4}{°}$ from the direction back toward the light. It meets the card at the distance $s$ from the middle of the slot, here for $d = \qty{12}{cm}$. A matching ray from the other half of the glass meets the card on the other side of the slot.
:::

*Method.*

1. Darken the room, apart from the beam of sunlight or the torch. Stand the glass in the beam, and the card between the light and the glass, with the beam through the slot. The beam must be level. A beam that slants down crosses the glass at a slant, and the bow on the card comes out smaller. When the Sun is $\qty{10}{°}$ high, it is smaller by more than $\qty{1}{°}$.
2. Look on the card beside the slot, on the side facing the glass. A band of colours appears on each side, red on the outside. Move the card a little until the bands are sharpest.
3. Measure $d$ from the card to the centre of the glass. Measure $s$ from the middle of the slot to the red edge of the band on one side. Repeat for the other side, and take the mean.
4. Repeat for $d$ from $\qty{8}{cm}$ to $\qty{16}{cm}$, in steps of $\qty{2}{cm}$.
5. Outdoors, in the late afternoon, stand with the Sun behind you. Stand the stick upright and measure its shadow. Spray a fine mist ahead of you, and find the bow. Lay the phone along your line of sight to the top of the bow and read the angle above the horizontal.
6. Indoors again, shine the torch through the milky water from the side. Look at the glass across the beam, then at the spot on a card behind the glass. Look at the side of the glass through the polarising film, and turn the film.

*Analysis.* The ray that makes the red edge leaves the glass at the angle $\varphi$ from the direction back toward the light. It does not leave from the centre of the glass but from a point near its edge. So $s = d\tan\varphi + s_0$, a straight line with the slope $\tan\varphi$. The constant $s_0$ depends on the size of the glass, and the slope does not. Fit a straight line to $s$ against $d$, and $\varphi = \arctan(\text{slope})$. Do not take $\arctan(s/d)$ for one reading: it ignores $s_0$ and gives far too large an angle.

For the hose, the Sun stands at the height $h$ with $\tan h$ equal to the length of the stick over the length of its shadow. The antisolar point lies $h$ below the horizon. So the height of the top of the bow plus $h$ is the rainbow angle.

*Sample readings.* The readings below are simulated, not measured. They take the red edge at $\qty{700}{nm}$, for which @sec:col-rainbow gives $\varphi = \qty{42.4}{°}$, and a glass $\qty{7}{cm}$ across, which makes $s_0 = \qty{4.09}{cm}$. A random error of about $\qty{2}{mm}$ is added to each $s$, which is then rounded to $\qty{1}{mm}$.

| $d$ (cm) | $s$, simulated (cm) | Model (cm) |
| --- | --- | --- |
| 8 | 11.4 | 11.40 |
| 10 | 13.2 | 13.23 |
| 12 | 15.0 | 15.06 |
| 14 | 17.0 | 16.89 |
| 16 | 18.7 | 18.72 |

The best straight line has the slope $0.920(12)$ and the constant $s_0 = \qty{4.0}{cm}$. So
$$ \varphi = \arctan 0.920 = 42.6^\circ , $$
with an uncertainty of $\qty{0.4}{°}$ from the fit. The model value is $\qty{42.4}{°}$, within the uncertainty. @fig:col-lab-fit shows the readings and the line.

::: figure fig:col-lab-fit {fig=b1-10-lab-fit width=0.85}
The distance $s$ of the red edge of the bow from the middle of the slot, against the distance $d$ from card to glass. The dots are five simulated readings. The line is the best straight line, with the slope 0.920, which gives a rainbow angle of $\qty{42.6}{°}$. It meets $d = 0$ at $\qty{4.0}{cm}$, not at zero, since the ray leaves the glass near its edge. The readings are simulated, not measured.
:::

A simulated reading of the hose bow: the stick of $\qty{1.00}{m}$ casts a shadow $\qty{2.14}{m}$ long, so $\tan h = 1.00/2.14 = 0.467$ and $h = 25.0^\circ$. The phone reads the top of the bow at $\qty{17.2}{°}$ above the horizontal. Then $\qty{17.2}{°} + \qty{25.0}{°} = \qty{42.2}{°}$, close to the rainbow angle. @fig:col-lab-hose draws the two angles.

::: figure fig:col-lab-hose {fig=b1-10-lab-hose width=1}
The hose bow seen from the side. The Sun is behind the observer at the height $h$, and the stick casts a shadow on the ground. The line from the Sun through the eye goes on below the horizon to the antisolar point. The mist ahead holds the drops that send the bow to the eye. The angle from the antisolar point to the top of the bow is $\qty{42.2}{°}$. It is the sum of $h = \qty{25.0}{°}$ and the height of the bow above the horizontal, $\qty{17.2}{°}$. The readings are simulated, not measured.
:::

*Model and limits.* The simulated readings cannot test the theory, because they were made from it. They show that a ruler read to $\qty{2}{mm}$ fixes the angle to about $\qty{0.4}{°}$. A real glass adds its own errors. Its wall is glass, not water, though a thin wall moves the angle little. Its sides may not be perfectly round. The torch beam spreads, so its rays are not exactly parallel; a distant torch or sunlight is better. The red edge is fuzzy, because the Sun or the torch has a finite size. In the hose part the top of the bow is hard to fix, so the phone reading is uncertain by a degree or so.

*Questions.* Is there a second, fainter bow on the card, farther out, with its colours the other way? Why does the beam seen across the milky water look blue, and the spot behind the glass orange?
:::

The answers come from @sec:col-rainbow and @sec:col-scattering. A second bow forms in the glass too, from light reflected twice inside. It falls at about $\qty{50}{°}$, with red on the inside. It is faint, and a dark room is needed to see it. The tiny grains of fat in the milk scatter blue light more than red, as the molecules of the air do. So the light seen from the side of the beam is bluish. The light that goes straight through has lost blue and looks orange, like the setting Sun. Seen through the film at a right angle to the beam, the bluish light grows dimmer and brighter as the film turns. It is polarised, like the sky at $\qty{90}{°}$ from the Sun.
