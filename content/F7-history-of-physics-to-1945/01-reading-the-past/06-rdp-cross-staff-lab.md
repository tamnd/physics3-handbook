---
title: "Lab: measuring the sky with a ruler"
---

Ptolemy's longitudes are written to $10'$, a sixth of a degree, and @sec:rdp-dating found that they scatter by about $0.18°$. How hard is it to measure an angle between two stars that well? In this lab you build a cross-staff from a ruler and a card, measure two angles in the sky, and work out how good your numbers are. The cross-staff is not Ptolemy's instrument; he used rings (@sec:rdp-old-table). It is the simplest tool that measures an angle between two stars, and it shows what a precision of a sixth of a degree asks of an observer.

## The cross-staff

Hold a ruler at your eye and look along it. A card of width $w$ stands across the ruler at the reading $x$. Its two edges cover two stars when the angle between the stars equals the angle that the card fills at the eye, @fig:rdp-cross-staff. The eye does not sit at the zero of the ruler: its centre is a small distance $x_0$ behind the end that rests on your cheekbone. The card is then at the distance $x + x_0$ from the eye, and the angle between the stars is
$$
\theta = 2\arctan\frac{w}{2\,(x + x_0)}.
$$ {#eq:rdp-cross-staff}
The formula holds when the card stands square to the ruler and the ruler points at the middle of the gap between the two stars. A card tilted by $2°$ changes $\theta$ by less than a thousandth of itself, but a ruler held off to one side makes the card look narrower.

::: figure fig:rdp-cross-staff {fig=f7-01-cross-staff width=0.9 alt="A side view. An eye at the left looks along a horizontal ruler. The end of the ruler is a short distance in front of the eye, marked x zero. A card stands upright across the ruler at a distance marked x from the end of the ruler. Its height is marked w. Two straight lines from the eye pass the top and the bottom edges of the card and go on to two stars at the right. The angle between the lines at the eye is marked theta."}
The cross-staff. A card of width $w$ at the reading $x$ on the ruler fills the angle $\theta$ at the eye, which sits $x_0$ behind the end of the ruler. When the edges of the card cover the two stars, @eq:rdp-cross-staff gives the angle between them.
:::

The two pairs of this lab are Castor and Pollux, the twins of Gemini, and Mintaka and Alnitak, the two ends of the belt of Orion. From the Bright Star Catalogue they are $\qty{4.505}{°}$ and $\qty{2.736}{°}$ apart [@hoffleit1991]. Both pairs are in the evening sky from January to March. With a card of $w = \qty{12.0}{mm}$, Castor and Pollux fill the card at $x + x_0 = \qty{152.5}{mm}$, and Mintaka and Alnitak at $\qty{251.3}{mm}$. Both fit on a ruler of 30 cm.

## Finding the eye

The offset $x_0$ is the same in every reading, so it must be measured. Do it by day, with an angle that you know. Mark two points $b = \qty{100}{mm}$ apart on a wall, and stand with the end of the ruler $\ell = \qty{2000}{mm}$ from the wall. The marks fill the card when $(x + x_0)/w = (\ell + x_0)/b$, by similar triangles. Solved for the offset, with the mean reading $\bar x_\mathrm{c}$ on the marks,
$$
x_0 = \frac{w\ell/b - \bar x_\mathrm{c}}{1 - w/b}.
$$ {#eq:rdp-eye}
The denominator, $1 - w/b = 0.88$, takes into account that the eye is also $x_0$ further from the wall than the end of the ruler.

## The lab

::: lab lab:rdp-cross-staff (Measuring the sky with a ruler) {kind=home kit=kitchen}
*Goal.* Measure the angles between Castor and Pollux and between Mintaka and Alnitak, with an uncertainty, and compare them with the catalogue and with Ptolemy's step of $10'$.

*Kit.* A ruler of 30 cm with millimetre marks. A stiff card, scissors and tape. A pencil, a notebook and a red torch. A clear night away from street lights, and a wall by day.

*Set-up.* Cut a strip of card $\qty{12.0}{mm}$ wide and about 4 cm long. Measure its width with the ruler at three places along the strip, and write down the mean. Fold the strip at one end so that it stands upright on the ruler and can slide along it. The width across the ruler is $w$. Hold the zero end of the ruler against your cheekbone, just below one eye, and close the other eye.

*Steps.*

1. By day, mark two points 100 mm apart at eye height on a wall. Stand with the end of the ruler 2000 mm from the wall, measured with a tape. Slide the card until its edges cover the two marks, and read $x$ to the millimetre. Move the card away and back between readings. Make ten readings.
2. At night, let your eyes get used to the dark for ten minutes. Find Castor and Pollux. Point the ruler at the middle of the gap between them, and slide the card until its edges cover the two stars. Read $x$ by the red torch. Make ten readings, and move the card away between them.
3. Do the same for Mintaka and Alnitak, the two outer stars of the belt of Orion.

*Analysis.*

1. For each set of ten readings, find the mean $\bar x$, the standard deviation $s$ and the standard error $s/\sqrt{10}$.
2. Find $x_0$ from the readings on the wall with @eq:rdp-eye.
3. Find each angle with @eq:rdp-cross-staff from $\bar x$, $x_0$ and $w$.
4. Find the uncertainty of each angle from three inputs: the standard error of $\bar x$, the uncertainty of $x_0$, and the uncertainty of $w$.
5. Find the ratio of the two angles, with $x_0$ and $w$ as inputs of their own, and compare it with the catalogue.

*Simulated record.* @tbl:rdp-lab gives three sets of ten readings. They are simulated, not measured: they come from a model with $x_0 = \qty{8}{mm}$ and a random error of $\qty{5}{mm}$ in each reading, rounded to the millimetre. Make your own readings and use your own numbers.

| Set | Readings $x$ (mm) | $\bar x$ (mm) | $s$ (mm) |
| --- | --- | --- | --- |
| wall | 229, 225, 237, 231, 231, 230, 238, 229, 239, 238 | 232.7 | 4.88 |
| Castor and Pollux | 141, 144, 146, 145, 138, 139, 141, 145, 141, 148 | 142.8 | 3.26 |
| Mintaka and Alnitak | 241, 243, 249, 246, 239, 247, 241, 243, 246, 251 | 244.6 | 3.84 |

: Simulated readings of the cross-staff, with $w = \qty{12.0}{mm}$, $b = \qty{100}{mm}$ and $\ell = \qty{2000}{mm}$. They are not measurements. {#tbl:rdp-lab}

::: safety
Work on the ground, in a yard, a field or a park that you know by daylight, away from roads and from the edge of water. Go with another person. Do not climb onto a roof or a wall for a better view. Never point the ruler or your eye at the Sun: the steps by day use marks on a wall, not the sky. Hold the end of the ruler against the cheekbone, not against the eye.
:::
:::

## Working the record

The wall gives the eye. With $w\ell/b = 12 × 2000/100 = 240$ mm, @eq:rdp-eye gives
$$
x_0 = \frac{240 - 232.7}{0.88}\ \text{mm} = \qty{8.30}{mm},
$$
with the uncertainty $4.877/\sqrt{10}/0.88 = \qty{1.75}{mm}$. For Castor and Pollux, $x + x_0 = 142.8 + 8.295 = \qty{151.10}{mm}$, and @eq:rdp-cross-staff gives
$$
\theta = 2\arctan\frac{12.0}{2 × 151.095} = \qty{4.548}{°}.
$$
For Mintaka and Alnitak, $x + x_0 = \qty{252.90}{mm}$ and $\theta = \qty{2.718}{°}$.

How good are these angles? Near these sizes, a change of 1 mm in $x + x_0$ changes the angle of Castor and Pollux by $0.0301°$, and a change of 1 mm in $w$ changes it by $0.379°$. The three inputs give:

| Input | Uncertainty | Castor and Pollux | Mintaka and Alnitak |
| --- | --- | --- | --- |
| mean reading $\bar x$ | $s/\sqrt{10}$ | $0.031°$ | $0.013°$ |
| eye offset $x_0$ | $\qty{1.75}{mm}$ | $0.053°$ | $0.019°$ |
| card width $w$ | $\qty{0.2}{mm}$ | $0.076°$ | $0.045°$ |
| all three | | $0.097°$ | $0.051°$ |

: The uncertainty budget of the two angles, from the simulated record of @tbl:rdp-lab. The three inputs are independent, so their parts add in squares. {#tbl:rdp-lab-budget}

So the simulated angles are $\qty{4.548}{°} ± \qty{0.097}{°}$ against $\qty{4.505}{°}$, and $\qty{2.718}{°} ± \qty{0.051}{°}$ against $\qty{2.736}{°}$. Both differ from the catalogue by less than their uncertainty. @fig:rdp-lab-results shows them beside Ptolemy's step and scatter.

::: figure fig:rdp-lab-results {fig=f7-01-lab-results width=0.9 alt="Two panels. Each shows ten small accent dots for single readings converted to angles, an accent mark with an error bar for the mean, and a filled mark for the catalogue value. The left panel, Castor and Pollux, has the catalogue at 4.505 degrees and the mean at 4.548 with a bar of 0.097. The right panel, Mintaka and Alnitak, has the catalogue at 2.736 degrees and the mean at 2.718 with a bar of 0.051. A grey band in each panel, centred on the catalogue value, is labelled Ptolemy's step, 10 minutes."}
Simulated cross-staff readings, not measurements. Small dots: each reading of @tbl:rdp-lab turned into an angle with @eq:rdp-cross-staff. Large marks: the mean with its uncertainty, and the catalogue value [@hoffleit1991]. Band: one step of Ptolemy's longitudes, $10'$.
:::

## Errors that ten readings do not shrink

Ten readings make the first line of @tbl:rdp-lab-budget smaller by $\sqrt{10}$. They do nothing to the other two. The offset of the eye and the width of the card are the same in every reading, so their errors are shared: in the words of F2, the readings are correlated (@sec:cov-shared-error). If each reading has a random error $\sigma_\mathrm{r}$ and all share an error $\sigma_\mathrm{c}$, the mean of $n$ readings has the variance
$$
\sigma_{\bar x}^2 = \frac{\sigma_\mathrm{r}^2}{n} + \sigma_\mathrm{c}^2,
$$ {#eq:rdp-shared}
because the shared error has the covariance $\sigma_\mathrm{c}^2$ between any two readings. This holds when the random errors are independent of each other and of the shared one. A hundred readings would leave the card and the eye where they are. The same was true of the 15 stars of @sec:rdp-dating, whose common error of $1.2°$ no mean could remove.

Shared errors can also help. Both angles use the same card, and for small angles $\theta \approx w/(x + x_0)$, so the ratio of the two angles hardly depends on $w$. Treat $w$ as one input of the ratio, not as two independent errors of two angles (@sec:cov-ratio). The simulated ratio is $4.548/2.718 = 1.673$. With $w$ as a shared input, its uncertainty is $0.016$, almost all from the readings and the eye. Treated as two independent errors, the card alone would add $0.039$. The catalogue gives $4.505/2.736 = 1.647$, within $1.7$ uncertainties of the simulated ratio.

## You and Ptolemy

One reading of Castor and Pollux scatters by $3.26$ mm, or $0.098°$, and one reading of Mintaka and Alnitak by $0.041°$. A single setting of a card is then about as good as one step of Ptolemy's longitudes, $10' = 0.167°$, and a little better than their scatter of $0.18°$. The mean of ten readings is better again, but the card and the eye set a floor of about $0.05°$ to $0.1°$. With a few minutes of work and a ruler, you reach the precision of the catalogue. What you cannot reach this way is its date: the error of Ptolemy's longitudes was a shared error of $1.2°$, and no care with the instrument shows it.
