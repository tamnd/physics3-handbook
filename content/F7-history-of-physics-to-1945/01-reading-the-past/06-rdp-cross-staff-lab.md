---
title: "Lab: measuring the sky with a ruler"
---

Ptolemy's longitudes are written to $10'$, a sixth of a degree, and @sec:rdp-dating found that they scatter by about $0.18°$. How hard is it to measure an angle between two stars that well? In this lab you build a cross-staff from a stick, a tape measure and two cards. You measure two angles in the sky and work out how good your numbers are. The cross-staff is not Ptolemy's instrument; he used rings (@sec:rdp-old-table). It is a plain tool for the angle between two stars. It shows what a precision of a sixth of a degree asks of an observer.

## The cross-staff

A stick about 1 m long carries a scale, a tape measure or a metre rule. At the eye end stands a sight: a card with a hole about 3 mm wide. A second card of width $w$ stands across the stick at the reading $x$ and can slide along it. Its two edges cover two stars when the angle between the stars equals the angle that the card fills at the hole, @fig:rdp-cross-staff. The hole sits a distance $x_0$ behind the zero of the scale. The card is then at the distance $x + x_0$ from the hole, and the angle between the stars is
$$
\theta = 2\arctan\frac{w}{2\,(x + x_0)}.
$$ {#eq:rdp-cross-staff}
The formula holds when the card stands square to the stick and the stick points at the middle of the gap between the two stars. A card tilted by $2°$ changes $\theta$ by less than a thousandth of itself. A stick held off to one side makes the card look narrower.

::: figure fig:rdp-cross-staff {fig=f7-01-cross-staff width=0.9 alt="A side view. An eye at the left looks through a small hole in an upright sight card at the end of a horizontal stick. The zero of the scale on the stick is a short distance in front of the hole, marked x zero. A second card stands upright across the stick at a distance marked x from the zero. Its height is marked w. Two straight lines from the hole pass the top and the bottom edges of the card and go on to two stars at the right. The angle between the lines at the hole is marked theta."}
The cross-staff. A card of width $w$ at the reading $x$ fills the angle $\theta$ at the hole of the sight. The hole sits $x_0$ behind the zero of the scale. When the edges of the card cover the two stars, @eq:rdp-cross-staff gives the angle between them.
:::

The lab uses two pairs of stars: Castor and Pollux, the twins of Gemini, and Mintaka and Alnitak, the ends of the belt of Orion. From the Bright Star Catalogue they are $\qty{4.505}{°}$ and $\qty{2.736}{°}$ apart [@hoffleit1991]. Both pairs are in the evening sky from January to March. With a card of $w = \qty{30.0}{mm}$, Castor and Pollux fill the card at $x + x_0 = \qty{381}{mm}$, and Mintaka and Alnitak at $\qty{628}{mm}$. Both are within reach of an arm.

## Why the sight has a hole

At night the pupil of the eye is about 6 mm wide. The light of a star arrives as a beam of parallel rays. The eye takes in a part of it as wide as the pupil. An edge in front of the eye cuts this beam a little at a time, so the star fades slowly while the edge crosses it. Without a sight, the star would fade over many millimetres of the scale. The eye also cannot focus on a near card and on the stars at once.

The hole fixes both problems. It is narrower than the pupil, so the hole, not the pupil, sets the point that you look from, by day and by night. The beam that reaches the eye is now 3 mm wide, so the edge of the card crosses it quickly. The hole passes $(3/6)^2 = 1/4$ of the light that a 6 mm pupil takes in, which is $2.5\log_{10}4 = 1.5$ magnitudes. Mintaka, of magnitude 2.23 [@hoffleit1991], then looks like a star of magnitude 3.7. That is still easy to see under a dark sky, away from street lights.

The hole still leaves an effect of its own. A star goes out only when the edge covers most of the 3 mm beam. So each edge must pass the line to its star by a part of a millimetre. The card acts as if it were narrower than it is. Where exactly a star "goes out" is a judgement, so this effective width is uncertain by about a millimetre. Use one rule for every setting, such as "stop where both stars first go out". Then the error is the same in all of them.

## A test on a known angle

Before the night, test the instrument by day on an angle that you know. Mark two vertical lines $b = \qty{120}{mm}$ apart on a wall, and set the hole $\ell = \qty{2000}{mm}$ from the wall. The two lines are then
$$
\theta_\mathrm{wall} = 2\arctan\frac{b}{2\ell} = \qty{3.437}{°}
$$ {#eq:rdp-wall}
apart, an angle between those of the two pairs. The card covers them near $x + x_0 = \qty{500}{mm}$, in the same range of the scale as the stars.

## The lab

::: lab lab:rdp-cross-staff (Measuring the sky with a ruler) {kind=home kit=kitchen}
*Goal.* Measure the angles between Castor and Pollux and between Mintaka and Alnitak, with an uncertainty. Compare them with the catalogue and with Ptolemy's step of $10'$.

*Kit.* A straight stick or batten about 1 m long. A tape measure or a metre rule, fixed along the stick. Stiff card, scissors, tape and a drawing pin. A pencil, a notebook and a red torch. A fence, a chair back or a tripod to rest the stick on. A clear night away from street lights, and a wall by day.

*Set-up.* Tape a piece of card upright across one end of the stick. Make a hole about 3 mm wide in it with the drawing pin and the pencil: this is the sight. Cut a strip of card $\qty{30.0}{mm}$ wide and about 6 cm long, and measure its width at three places. Fold its lower end so that it stands upright across the stick and slides along it. Its middle should be at the height of the hole. Measure $x_0$, the distance from the hole to the zero of the scale, to the millimetre.

*Steps.*

1. By day, mark two vertical lines 120 mm apart at the height of the hole on a wall. Rest the stick so that the hole is 2000 mm from the wall, measured with the tape. Look through the hole with the sight card a few centimetres in front of your eye. Slide the card and stop where both lines first disappear behind its edges. Read $x$ to the millimetre. Move the card away and back between readings. Make ten readings.
2. At night, let your eyes get used to the dark for at least ten minutes. Rest the stick on the fence or the tripod, and point it at the middle of the gap between Castor and Pollux. Turn the stick about its length until the card lies across the line between the two stars. Slide the card and stop where both stars first go out. Read $x$ by the red torch. Make ten readings, and move the card away between them.
3. Do the same for Mintaka and Alnitak, the two outer stars of the belt of Orion.

*Analysis.*

1. For each set of ten readings, find the mean $\bar x$, the standard deviation $s$ and the standard error $s/\sqrt{10}$.
2. Find the angle of the wall with @eq:rdp-cross-staff from $\bar x$, $x_0$ and $w$, and compare it with @eq:rdp-wall.
3. Find each angle between the stars in the same way.
4. Find the uncertainty of each angle from three inputs: the standard error of $\bar x$, the uncertainty of $x_0$ and that of the effective width $w$.
5. Find the ratio of the two angles between the stars, with $x_0$ and $w$ as inputs of their own, and compare it with the catalogue.

*Simulated record.* @tbl:rdp-lab gives three sets of ten readings. They are simulated, not measured. The model has $x_0 = \qty{25}{mm}$, an effective width of $\qty{29.4}{mm}$ and a random error of $0.1°$ in the angle of each setting, rounded to the millimetre. For Castor and Pollux an error of $0.1°$ is about 8 mm on the scale. For Mintaka and Alnitak it is about 23 mm, because the card stands further out for the smaller angle. Make your own readings and use your own numbers.

| Set | Readings $x$ (mm) | $\bar x$ (mm) | $s$ (mm) |
| --- | --- | --- | --- |
| wall | 476, 489, 453, 472, 470, 473, 451, 476, 449, 450 | 465.9 | 14.02 |
| Castor and Pollux | 354, 349, 346, 348, 360, 358, 354, 347, 355, 343 | 351.4 | 5.58 |
| Mintaka and Alnitak | 600, 593, 564, 577, 610, 576, 599, 594, 580, 558 | 585.1 | 16.77 |

: Simulated readings of the cross-staff, with a card of 30.0 mm, $x_0 = \qty{25}{mm}$, $b = \qty{120}{mm}$ and $\ell = \qty{2000}{mm}$. They are not measurements. {#tbl:rdp-lab}

::: safety
Work on the ground, in a yard, a field or a park that you know by daylight. Keep away from roads and from the edge of water. Go with another person. Do not climb onto a roof or a wall for a better view. Never point the stick or your eye at the Sun: the steps by day use lines on a wall, not the sky. Rest the stick on a fence or a tripod. Keep the sight card a few centimetres in front of the eye socket, so that nobody pushes it into an eye in the dark. Carry the stick pointing down.
:::
:::

## Working the record

The card is 30.0 mm wide. Each edge must pass its star by about half a millimetre before the star goes out. So take the effective width as $w = \qty{29.0}{mm}$, with an uncertainty of $\qty{1.0}{mm}$. The offset is $x_0 = \qty{25}{mm}$, read with the tape to $\qty{1}{mm}$.

The wall comes first. With $x + x_0 = 465.9 + 25 = \qty{490.9}{mm}$, @eq:rdp-cross-staff gives
$$
\theta = 2\arctan\frac{29.0}{2 × 490.9} = \qty{3.384}{°},
$$
with an uncertainty of $\qty{0.121}{°}$, almost all of it from $w$. The wall is $\qty{3.437}{°}$, so the test passes: the difference is less than half the uncertainty.

For Castor and Pollux, $x + x_0 = 351.4 + 25 = \qty{376.4}{mm}$, and
$$
\theta = 2\arctan\frac{29.0}{2 × 376.4} = \qty{4.412}{°}.
$$
For Mintaka and Alnitak, $x + x_0 = \qty{610.1}{mm}$ and $\theta = \qty{2.723}{°}$.

How good are these angles? Near these sizes, 1 mm more in $x + x_0$ makes the angle of Castor and Pollux smaller by $0.0117°$. 1 mm more in $w$ makes it larger by $0.152°$. The three inputs give:

| Input | Uncertainty | Castor and Pollux | Mintaka and Alnitak |
| --- | --- | --- | --- |
| mean reading $\bar x$ | $s/\sqrt{10}$ | $0.021°$ | $0.024°$ |
| offset of the hole $x_0$ | $\qty{1}{mm}$ | $0.012°$ | $0.004°$ |
| effective width $w$ | $\qty{1.0}{mm}$ | $0.152°$ | $0.094°$ |
| all three | | $0.154°$ | $0.097°$ |

: The uncertainty budget of the two angles, from the simulated record of @tbl:rdp-lab. The three inputs are independent, so their parts add in squares. {#tbl:rdp-lab-budget}

So the simulated angles are $\qty{4.412}{°} ± \qty{0.154}{°}$ against $\qty{4.505}{°}$, and $\qty{2.723}{°} ± \qty{0.097}{°}$ against $\qty{2.736}{°}$. Both differ from the catalogue by less than their uncertainty. @fig:rdp-lab-results shows them beside Ptolemy's step.

::: figure fig:rdp-lab-results {fig=f7-01-lab-results width=0.9 alt="Two panels. Each shows ten small accent dots for single readings converted to angles, an accent mark with an error bar for the mean, and a filled mark for the catalogue value. The left panel, Castor and Pollux, has the catalogue at 4.505 degrees and the mean at 4.412 with a bar of 0.154. The right panel, Mintaka and Alnitak, has the catalogue at 2.736 degrees and the mean at 2.723 with a bar of 0.097. A grey band in each panel, centred on the catalogue value, is labelled Ptolemy's step, 10 minutes."}
Simulated cross-staff readings, not measurements. Small dots: each reading of @tbl:rdp-lab turned into an angle with @eq:rdp-cross-staff. Large marks: the mean with its uncertainty, and the catalogue value [@hoffleit1991]. Band: one step of Ptolemy's longitudes, $10'$.
:::

## Errors that ten readings do not shrink

Ten readings make the first line of @tbl:rdp-lab-budget smaller by $\sqrt{10}$. They do nothing to the other two. The offset of the hole and the effective width of the card are the same in every reading. Their errors are shared: in the words of F2, the readings are correlated (@sec:cov-shared-error). If each reading has a random error $\sigma_\mathrm{r}$ and all share an error $\sigma_\mathrm{c}$, the mean of $n$ readings has the variance
$$
\sigma_{\bar x}^2 = \frac{\sigma_\mathrm{r}^2}{n} + \sigma_\mathrm{c}^2,
$$ {#eq:rdp-shared}
because the shared error has the covariance $\sigma_\mathrm{c}^2$ between any two readings. This holds when the random errors are independent of each other and of the shared one. A hundred readings would leave the card and the hole where they are. The same was true of the 15 stars of @sec:rdp-dating, whose common error of $1.2°$ no mean could remove.

Shared errors can also help. Both angles use the same card with the same rule for "going out". For small angles $\theta \approx w/(x + x_0)$, so the ratio of the two angles hardly depends on $w$. Treat $w$ as one input of the ratio, not as two independent errors of two angles (@sec:cov-ratio). The simulated ratio is $4.412/2.723 = 1.620$. With $w$ as a shared input, its uncertainty is $0.016$, almost all from the readings; the width adds less than $0.0001$. Treated as two independent errors, the width would add $0.079$ by itself. The catalogue gives $4.505/2.736 = 1.647$, within $1.6$ uncertainties of the simulated ratio. The ratio is good to 1 %, and each angle only to about 3.5 %.

## You and Ptolemy

In the simulated record, one setting on Castor and Pollux scatters by $0.065°$, and one on Mintaka and Alnitak by $0.075°$. The model put in $0.1°$. A single setting is then better than one step of Ptolemy's longitudes, $10' = 0.167°$, and than their scatter of $0.18°$. The mean of ten settings is better again. But the width of the card sets a floor of about $0.1°$ to $0.15°$, close to Ptolemy's step. Measuring the gap between two near stars is easier than measuring a longitude. A longitude has to be carried to the stars from the Sun or the Moon (@sec:rdp-old-table). Within that limit, with a stick and an evening of work, you reach the precision of the catalogue. What you cannot reach this way is its date. The error of Ptolemy's longitudes was a shared error of $1.2°$. A shift shared by both stars leaves the angle between them as it was.
