---
title: "Lab: measuring the sky with a ruler"
---

Ptolemy's longitudes are written to $10'$, a sixth of a degree, and @sec:rdp-dating found that they scatter by about $\qty{0.18}{°}$. How hard is it to measure an angle between two stars that well? In this lab you build a cross-staff from a stick, a tape measure and two cards. You measure two angles in the sky and work out how good your numbers are. The cross-staff is not Ptolemy's instrument; he used rings (@sec:rdp-old-table). It is a plain tool for the angle between two stars. It shows what a precision of a sixth of a degree asks of an observer.

## The cross-staff

A stick about 1 m long carries a scale, a tape measure or a metre rule. At the eye end stands a sight: a card with a hole about 3 mm wide. A second card of width $w$ stands across the stick at the reading $x$ and can slide along it. Its two edges cover two stars when the angle between the stars equals the angle that the card fills at the hole, @fig:rdp-cross-staff. The hole sits a distance $x_0$ behind the zero of the scale. The card is then at the distance $x + x_0$ from the hole, and the angle between the stars is
$$
\theta = 2\arctan\frac{w}{2\,(x + x_0)}.
$$ {#eq:rdp-cross-staff}
The formula holds when the card stands square to the stick and the stick points at the middle of the gap between the two stars. A card tilted by $\qty{2}{°}$ changes $\theta$ by less than a thousandth of itself. A stick held off to one side makes the card look narrower.

::: figure fig:rdp-cross-staff {fig=f7-01-cross-staff width=0.9 alt="A view from above. An eye at the left looks through a small hole in a sight card that stands across the end of a stick. The zero of the scale on the stick is a short distance in front of the hole, marked x zero. A second card stands across the stick at a distance marked x from the zero. Its width across the stick is marked w. Two straight lines from the hole pass the two edges of the card and go on to two stars at the right. The angle between the lines at the hole is marked theta."}
The cross-staff seen from above, not to scale. A card of width $w$ across the stick at the reading $x$ fills the angle $\theta$ at the hole of the sight. The hole sits $x_0$ behind the zero of the scale. When the edges of the card cover the two stars, @eq:rdp-cross-staff gives the angle between them.
:::

The lab uses two pairs of stars: Castor and Pollux, the twins of Gemini, and Mintaka and Alnitak, the ends of the belt of Orion. From the Bright Star Catalogue they are $\qty{4.505}{°}$ and $\qty{2.736}{°}$ apart [@hoffleit1991]. Both pairs are in the evening sky from January to March. A card 30.0 mm wide covers Castor and Pollux near $x + x_0 = \qty{350}{mm}$, and Mintaka and Alnitak near $\qty{584}{mm}$. The next section explains why these distances are shorter than a width of 30.0 mm would give. Both are within reach of an arm.

## Why the sight has a hole

At night the pupil of the eye is about 6 mm wide. The light of a star arrives as a beam of parallel rays. The eye takes in a part of it as wide as the pupil. An edge in front of the eye cuts this beam a little at a time, so the star fades slowly while the edge crosses it. Without a sight, the star would fade over many millimetres of the scale. The eye also cannot focus on a near card and on the stars at once.

The hole fixes both problems. At night the pupil is wider than the hole, so the hole sets the point that you look from. The beam that reaches the eye is now 3 mm wide, so the edge of the card crosses it quickly. The hole passes $(3/6)^2 = 1/4$ of the light that a 6 mm pupil takes in, which is $2.5\log_{10}4 = 1.5$ magnitudes. Mintaka, of magnitude 2.23 [@hoffleit1991], then looks like a star of magnitude 3.7. That is still easy to see under a dark sky, away from street lights.

By day the pupil is only about 2 to 4 mm wide. It can then be narrower than the hole. The pupil, a few centimetres behind the hole, then sets the point that you look from. With the card some 450 mm away, that moves the point by 2 to 3 cm, which is 4 to 7 % of the distance. So the test on the wall below is made in a dim room or at dusk, after the eyes have adapted.

The hole still leaves an effect of its own. A star goes out only when the edge has covered most of the round beam. The light that is left passes through a segment of the hole. When the edge lies a distance $e$ past the middle of a beam of radius $r$, the segment holds the fraction
$$
f = \frac{1}{\pi}\left(\arccos\frac{e}{r} - \frac{e}{r}\sqrt{1 - \frac{e^2}{r^2}}\right)
$$ {#eq:rdp-segment}
of the light. A star of magnitude $m$ looks through the hole like one of magnitude $m + 1.5$. Let $L$ be the magnitude of the faintest star that you can see. The star then goes out when $f$ falls to $10^{-0.4\,(L - m - 1.5)}$.

Under a dark sky, take $L = 6.2$. Mintaka goes out at $f = 0.103$, which @eq:rdp-segment reaches at $e = \qty{1.02}{mm}$ for $r = \qty{1.5}{mm}$. Alnitak, of magnitude 2.05, goes out at $e = \qty{1.07}{mm}$. Castor counts as one star of magnitude 1.59, since its two parts of 1.98 and 2.88 are too close to split by eye. It goes out at $e = \qty{1.18}{mm}$, and Pollux, of magnitude 1.14, at $\qty{1.26}{mm}$ [@hoffleit1991]. A brighter star needs a smaller remnant of its beam before it goes out.

So each edge passes the line to its star by about a millimetre, and the card acts as if it were narrower. Its effective width for Castor and Pollux is $30.0 - 1.18 - 1.26 = \qty{27.56}{mm}$. For Mintaka and Alnitak it is $30.0 - 1.02 - 1.07 = \qty{27.91}{mm}$. These numbers rest on a model and on a judgement. $L$ may be off by half a magnitude, which moves each width by 0.15 to 0.35 mm. The moment a star "goes out" is not sharp either. The remnant of the beam is then only 0.24 to 0.48 mm wide. Light through a gap of about 0.3 mm spreads by diffraction by about $\lambda/\qty{0.3}{mm} = \qty{0.1}{°}$, some 6 arcminutes, for $\lambda = \qty{550}{nm}$. So the star turns into a faint streak before it goes out. So take each effective width as uncertain by $\qty{0.7}{mm}$. Use one rule for every setting, such as "stop where both stars first go out". Then this error is the same in all of them.

## A test on a known angle

Before the night, test the instrument on an angle that you know. Make the test in a dim room or at dusk, for the reason above. Mark two vertical lines $b = \qty{120}{mm}$ apart on a wall, and set the hole $\ell = \qty{2000}{mm}$ from the wall. The two lines are then
$$
\theta_\mathrm{wall} = 2\arctan\frac{b}{2\ell} = \qty{3.437}{°}
$$ {#eq:rdp-wall}
apart, an angle between those of the two pairs. The card covers them near $x + x_0 = \qty{460}{mm}$, in the same range of the scale as the stars.

The test has a limit. A dark line on a pale wall does not go out by the rule of a star. It fades by its contrast against the wall, and the light of the room sets the moment. So the test checks the scale, $x_0$ and the point that you look from, but not the effective width for stars. For the wall, take $w = \qty{27.7}{mm}$, the mean of the two widths for stars, with a larger uncertainty, $\qty{1.5}{mm}$.

## The lab

::: lab lab:rdp-cross-staff (Measuring the sky with a ruler) {kind=home kit=kitchen}
*Goal.* Measure the angles between Castor and Pollux and between Mintaka and Alnitak, with an uncertainty. Compare them with the catalogue and with Ptolemy's step of $10'$.

*Kit.* A straight stick or batten about 1 m long. A tape measure or a metre rule, fixed along the stick. Stiff card, scissors, tape and a drawing pin. A pencil, a notebook and a red torch. A fence, a chair back or a tripod to rest the stick on. A clear night away from street lights, and a wall in a room that you can make dim.

*Set-up.* Tape a piece of card upright across one end of the stick. Make a hole about 3 mm wide in it with the drawing pin and the pencil: this is the sight. Cut a strip of card $\qty{30.0}{mm}$ wide and about 6 cm tall, and measure its width at three places. Fold its lower end so that it stands upright across the stick and slides along it. Its middle should be at the height of the hole. Measure $x_0$, the distance from the hole to the zero of the scale, to the millimetre.

*Steps.*

1. In a dim room or at dusk, wait ten minutes for your eyes to adapt. Mark two vertical lines 120 mm apart at the height of the hole on a wall. Rest the stick so that the hole is 2000 mm from the wall, measured with the tape. Look through the hole with the sight card a few centimetres in front of your eye. Slide the card and stop where both lines first disappear behind its edges. Read $x$ to the millimetre. Move the card away and back between readings. Make ten readings.
2. At night, let your eyes get used to the dark for at least ten minutes. Note the faintest star that you can see near Orion, and find its magnitude $L$ in a star map or in the Bright Star Catalogue. Rest the stick on the fence or the tripod, and point it at the middle of the gap between Castor and Pollux. Turn the stick about its length until the line between the two stars runs straight across the width of the card. Slide the card and stop where both stars first go out. Read $x$ by the red torch. Make ten readings, and move the card away between them.
3. Do the same for Mintaka and Alnitak, the two outer stars of the belt of Orion.

*Analysis.*

1. For each set of ten readings, find the mean $\bar x$, the standard deviation $s$ and the standard error $s/\sqrt{10}$.
2. Find the effective width for each pair of stars with @eq:rdp-segment and your value of $L$.
3. Find the angle of the wall with @eq:rdp-cross-staff from $\bar x$, $x_0$ and $w$, and compare it with @eq:rdp-wall.
4. Find each angle between the stars in the same way.
5. Find the uncertainty of each angle from three inputs: the standard error of $\bar x$, the uncertainty of $x_0$ and that of the effective width $w$.
6. Find the ratio of the two angles between the stars. Take as its inputs the readings, $x_0$, the part of $w$ shared by both pairs and the difference between their widths. Compare the ratio with the catalogue.

*Simulated record.* @tbl:rdp-lab gives three sets of ten readings. They are simulated, not measured. The model has $x_0 = \qty{25}{mm}$ and a faintest magnitude of 6.0. That gives effective widths of 27.64 mm for Castor and Pollux and 28.03 mm for Mintaka and Alnitak. The lines on the wall go out at a width of 27.2 mm. Each setting has a random error of $\qty{0.1}{°}$ in the angle, and each reading is rounded to the millimetre. For Castor and Pollux an error of $\qty{0.1}{°}$ is about 8 mm on the scale. For Mintaka and Alnitak it is about 21 mm, because the card stands further out for the smaller angle. Make your own readings and use your own numbers.

| Set | Readings $x$ (mm) | $\bar x$ (mm) | $s$ (mm) |
| --- | --- | --- | --- |
| wall | 439, 451, 418, 434, 433, 436, 415, 439, 414, 414 | 429.3 | 13.08 |
| Castor and Pollux | 331, 327, 323, 325, 337, 335, 331, 325, 332, 321 | 328.7 | 5.29 |
| Mintaka and Alnitak | 571, 564, 537, 549, 581, 548, 570, 565, 552, 531 | 556.8 | 15.99 |

: Simulated readings of the cross-staff, with a card of 30.0 mm, $x_0 = \qty{25}{mm}$, $b = \qty{120}{mm}$ and $\ell = \qty{2000}{mm}$. They are not measurements. {#tbl:rdp-lab}

::: safety
Work on the ground, in a yard, a field or a park that you know by daylight. Keep away from roads and from the edge of water. Go with another person. Do not climb onto a roof or a wall for a better view. Never point the stick or your eye at the Sun: the test uses lines on a wall, not the sky. Rest the stick on a fence or a tripod. Keep the sight card a few centimetres in front of the eye socket, so that nobody pushes it into an eye in the dark. Carry the stick pointing down.
:::
:::

## Working the record

Suppose that the faintest star you saw had the magnitude $L = 6.2$. The effective widths are then those found above: $\qty{27.56}{mm}$ for Castor and Pollux and $\qty{27.91}{mm}$ for Mintaka and Alnitak, each uncertain by $\qty{0.7}{mm}$. For the wall, $w = \qty{27.7}{mm}$ with an uncertainty of $\qty{1.5}{mm}$. The offset is $x_0 = \qty{25}{mm}$, read with the tape to $\qty{1}{mm}$.

The wall comes first. With $x + x_0 = 429.3 + 25 = \qty{454.3}{mm}$, @eq:rdp-cross-staff gives
$$
\theta = 2\arctan\frac{27.7}{2 \times 454.3} = \qty{3.492}{°},
$$
with an uncertainty of $\qty{0.192}{°}$, almost all of it from $w$. The wall is $\qty{3.437}{°}$, so the difference is less than a third of the uncertainty. The test passes, but only to about 5.5 %. It would not see a point of view moved by 2 cm.

For Castor and Pollux, $x + x_0 = 328.7 + 25 = \qty{353.7}{mm}$, and
$$
\theta = 2\arctan\frac{27.56}{2 \times 353.7} = \qty{4.462}{°}.
$$
For Mintaka and Alnitak, $x + x_0 = \qty{581.8}{mm}$ and $w = \qty{27.91}{mm}$, so $\theta = \qty{2.748}{°}$.

How good are these angles? Near these sizes, 1 mm more in $x + x_0$ makes the angle of Castor and Pollux smaller by $\qty{0.0126}{°}$. 1 mm more in $w$ makes it larger by $\qty{0.162}{°}$. The three inputs give:

| Input | Uncertainty | Castor and Pollux | Mintaka and Alnitak |
| --- | --- | --- | --- |
| mean reading $\bar x$ | $s/\sqrt{10}$ | $\qty{0.021}{°}$ | $\qty{0.024}{°}$ |
| offset of the hole $x_0$ | $\qty{1}{mm}$ | $\qty{0.013}{°}$ | $\qty{0.005}{°}$ |
| effective width $w$ | $\qty{0.7}{mm}$ | $\qty{0.113}{°}$ | $\qty{0.069}{°}$ |
| all three | | $\qty{0.116}{°}$ | $\qty{0.073}{°}$ |

: The uncertainty budget of the two angles, from the simulated record of @tbl:rdp-lab. The three inputs are independent, so their parts add in squares. {#tbl:rdp-lab-budget}

So the simulated angles are $\qty{4.462}{°} ± \qty{0.116}{°}$ against $\qty{4.505}{°}$, and $\qty{2.748}{°} ± \qty{0.073}{°}$ against $\qty{2.736}{°}$. Both differ from the catalogue by less than their uncertainty. @fig:rdp-lab-results shows them beside Ptolemy's step.

::: figure fig:rdp-lab-results {fig=f7-01-lab-results width=0.9 alt="Two panels. Each shows ten small accent dots for single readings converted to angles, an accent mark with an error bar for the mean, and a filled mark for the catalogue value. The left panel, Castor and Pollux, has the catalogue at 4.505 degrees and the mean at 4.462 with a bar of 0.116. The right panel, Mintaka and Alnitak, has the catalogue at 2.736 degrees and the mean at 2.748 with a bar of 0.073. A grey band in each panel, centred on the catalogue value, is labelled Ptolemy's step, 10 minutes."}
Simulated cross-staff readings, not measurements. Small dots: each reading of @tbl:rdp-lab turned into an angle with @eq:rdp-cross-staff and the effective width of its pair. Large marks: the mean with its uncertainty, and the catalogue value [@hoffleit1991]. Band: one step of Ptolemy's longitudes, $10'$.
:::

## Errors that ten readings do not shrink

Ten readings make the first line of @tbl:rdp-lab-budget smaller by $\sqrt{10}$. They do nothing to the other two. The offset of the hole and the effective width of the card are the same in every reading. Their errors are shared: in the words of F2, the readings are correlated (@sec:cov-shared-error). If each reading has a random error $\sigma_\mathrm{r}$ and all share an error $\sigma_\mathrm{c}$, the mean of $n$ readings has the variance
$$
\sigma_{\bar x}^2 = \frac{\sigma_\mathrm{r}^2}{n} + \sigma_\mathrm{c}^2,
$$ {#eq:rdp-shared}
because the shared error has the covariance $\sigma_\mathrm{c}^2$ between any two readings. This holds when the random errors are independent of each other and of the shared one. A hundred readings would leave the card and the hole where they are. The same was true of the 15 stars of @sec:rdp-dating, whose common error of $\qty{1.2}{°}$ no mean could remove.

Shared errors can also help. Both angles use the same card with the same rule for "going out". For small angles $\theta \approx w/(x + x_0)$, so a change shared by both widths almost cancels in the ratio of the two angles (@sec:cov-ratio). But the ratio is not free of $w$. Castor and Pollux are brighter, so their width is $\qty{0.35}{mm}$ smaller, which changes the ratio by 1.3 %. That difference rests on the same model, so take it as uncertain by $\qty{0.15}{mm}$.

The simulated ratio is $4.462/2.748 = 1.624$. Its uncertainty is $0.018$. The readings give $0.016$ of it, the difference of the widths $0.009$, and the shared part of the width $0.0005$. Treated as two independent errors, the width would add $0.058$ by itself. The catalogue gives $4.505/2.736 = 1.647$, within $1.3$ uncertainties of the simulated ratio. The ratio is good to about 1 %, and each angle only to about 2.6 to 2.7 %.

## You and Ptolemy

In the simulated record, one setting on Castor and Pollux scatters by $\qty{0.067}{°}$, and one on Mintaka and Alnitak by $\qty{0.076}{°}$. The model put in $\qty{0.1}{°}$. A single setting is then better than one step of Ptolemy's longitudes, $10' = \qty{0.167}{°}$, and than their scatter of $\qty{0.18}{°}$. The mean of ten settings is better again. But the width of the card sets a floor of about $\qty{0.07}{°}$ to $\qty{0.11}{°}$, between two fifths and two thirds of Ptolemy's step. Measuring the gap between two near stars is easier than measuring a longitude. A longitude has to be carried to the stars from the Sun or the Moon (@sec:rdp-old-table). Within that limit, with a stick and an evening of work, you reach the precision of the catalogue. What you cannot reach this way is its date. The error of Ptolemy's longitudes was a shared error of $\qty{1.2}{°}$. A shift shared by both stars leaves the angle between them as it was.
