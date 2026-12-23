---
title: "Lab: a phone spectrometer"
---

You can see the lines of @fig:cri-spectra yourself, with a phone and an old DVD. They are the evidence of @sec:cri-atoms. You build the instrument from a box, a slit of black card and a piece of a DVD in front of the camera. You calibrate it on the lines of mercury in a fluorescent lamp, whose wavelengths NIST gives to $\qty{0.0001}{nm}$. Then you measure the light of a white LED and of a hot filament. Chapters 3, 4, 8 and 13 use the same spectrometer.

## A DVD as a grating

The data side of a DVD carries a spiral track of pits. The turns of the spiral are $d = \qty{0.74}{\micro m}$ apart, so a piece of a DVD has $1/d = 1351$ lines per millimetre. Over a piece of $\qty{2}{cm}$ the turns are almost straight and parallel, and the piece acts as a grating. Light that falls at right angles on a grating leaves in certain directions only. In those directions the waves of neighbouring lines differ in path by a whole number of wavelengths (@sec:itf-many-sources, @eq:itf-far-angles):

$$ d\sin\theta = n\lambda, \qquad n = 0, 1, 2, \ldots $$ {#eq:cri-grating}

Here $\theta$ is the angle from the normal of the grating and $n$ is the order. In the first order of the DVD, the violet line of mercury at $\qty{404.66}{nm}$ leaves at $\theta = \qty{33.15}{°}$. The green line at $\qty{546.08}{nm}$ leaves at $\qty{47.56}{°}$, and dark red light at $\qty{700}{nm}$ at $\qty{71.08}{°}$. The second order needs $2\lambda < d$, that is $\lambda < \qty{370}{nm}$. So no visible light has a second order, and the orders cannot overlap. This equation, @eq:cri-grating, holds when the light meets the grating at right angles and the lines are equally spaced. The slit and the box give the first condition.

The camera turns each direction $\theta$ into a position $X$ on the photo, counted in pixels. The relation of $X$ to $\lambda$ depends on the lens, on the angle of the phone and on the size of the pixels. You do not know these well, so you do not compute the relation. You measure it on lines whose wavelengths you know. This step is the calibration of the spectrometer. Over the range of the mercury lines a quadratic is enough:

$$ \lambda = b_0 + b_1(X - X_\mathrm{c}) + b_2(X - X_\mathrm{c})^2 . $$ {#eq:cri-calibration}

The centre $X_\mathrm{c}$ is a round number near the middle of the lines, which makes the arithmetic easier. A fit of @eq:cri-calibration to five lines has $5 - 3 = 2$ degrees of freedom, and its residuals tell you how well it works. It is valid only between the first and the last line of the calibration. Outside them it extrapolates, and the error grows fast.

::: example ex:cri-three-lines (The calibration from three lines)
The three strongest lines of mercury are at $\qty{404.66}{nm}$, $\qty{435.83}{nm}$ and $\qty{546.08}{nm}$. In the simulated photo of the sample record below, they lie at $X = 1120$, $1282$ and $1876\ \mathrm{px}$. Find the quadratic @eq:cri-calibration through them, with $X_\mathrm{c} = 1600\ \mathrm{px}$, and use it to predict the yellow lines at $X = 2063$ and $2074\ \mathrm{px}$. Their true wavelengths are $\qty{576.96}{nm}$ and $\qty{579.07}{nm}$.

*Solution.* With $x = X - X_\mathrm{c}$ the three lines give $x = -480$, $-318$ and $276\ \mathrm{px}$, and three linear equations for $b_0$, $b_1$ and $b_2$. Their solution is $b_0 = \qty{495.648}{nm}$, $b_1 = 0.185211\ \mathrm{nm/px}$ and $b_2 = -9.073 \times 10^{-6}\ \mathrm{nm/px^2}$. At $x = 463$ and $474\ \mathrm{px}$ the quadratic gives $\qty{579.46}{nm}$ and $\qty{581.40}{nm}$, $\qty{2.49}{nm}$ and $\qty{2.33}{nm}$ too long. A quadratic through three points fits them exactly, so the three lines give no check of the calibration. Of this error, about $\qty{1.8}{nm}$ comes from the shape: a quadratic is not the exact curve of @eq:cri-grating and the camera. The rest comes from the reading errors of the three lines. With all five lines in a least-squares fit, the residuals in the lab below are less than $\qty{0.6}{nm}$.
:::

## The lab

::: lab lab:cri-phone-spectrometer (A phone spectrometer) {kind=home kit=phone}
*Goal.* Build a spectrometer from a phone and a piece of a DVD. Calibrate it on five lines of mercury. Then measure the peak of a white LED and the range of a filament bulb.

*Kit.* A phone. A recordable DVD (DVD-R) that you no longer need. A box about $\qty{15}{cm}$ to $\qty{20}{cm}$ long, such as a shoe box or a box of tea. Black card, a craft knife, scissors and tape. A compact fluorescent lamp or a fluorescent tube in its fitting. A white LED lamp and, if you can find one, a filament bulb. A free spectrum app, or any program that shows the position of a pixel on a photo.

*Set-up.* @fig:cri-lab-box shows the box.

1. Cut a square of about $\qty{2}{cm}$ from the DVD-R, near its outer edge. Push the blade of the knife into the cut edge and split the two layers of plastic. On one layer there is a thin film of dye or metal: lift it off with tape. The clear plastic that remains is the grating.
2. Cut a hole of about $\qty{1}{cm}$ at one end of the box. Tape two pieces of black card over it, with straight cut edges about $\qty{0.3}{mm}$ apart, three sheets of paper thick. This is the slit.
3. At the other end, cut a hole for the camera and tape the grating over it, with the tracks parallel to the slit. The tracks run along the circles of the disc.
4. Fold a wedge of card that holds the phone with its camera on the grating. Turn the camera by about $\qty{50}{°}$ from the line of the box. Then the first order of the slit falls across the middle of the photo. Close the box so that only the light of the slit enters.
5. In the camera app, turn off the flash and the high dynamic range mode. Lock the focus and the exposure if the app allows it.

::: figure fig:cri-lab-box {fig=q1-01-lab-box width=0.8 alt="A view from above into an open rectangular box. Light enters through a narrow slit in the left end and goes to the right along the box. At the right end it passes through a small piece of DVD and spreads into a fan of rays from violet to red, at angles from about 33 to 71 degrees to the line of the box. A phone beyond the grating rests on a wedge, with its camera turned by 50 degrees towards the fan."}
The spectrometer seen from above, with the lid open. Light from the lamp enters through the slit (left) and meets the piece of DVD at right angles (right). The first order leaves at $\theta$ from $\qty{33}{°}$ for violet to $\qty{71}{°}$ for red, @eq:cri-grating. The phone rests on a wedge with its camera turned by $\qty{50}{°}$, so that the whole fan falls on the photo.
:::

*Steps.*

1. Hold the slit about $\qty{0.5}{m}$ from the fluorescent lamp and take a photo. You see a band of colour with bright lines: a faint violet line, a blue line and a bright green line. Beyond the green there are two yellow lines close together, @fig:cri-lab-lamp. These are the mercury lines at $\qty{404.66}{nm}$, $\qty{435.83}{nm}$, $\qty{546.08}{nm}$, $\qty{576.96}{nm}$ and $\qty{579.07}{nm}$ in air [@kramida2026]. The broad colours between them come from the phosphor on the glass.
2. Read the position $X$ of the centre of each line, in pixels along a row of the photo through the middle of the band.
3. Without moving the phone in the box, take photos of the white LED and of the filament bulb.
4. Read the position of the blue peak of the LED and of the peak of its broad yellow band. For the bulb, read the two ends of the band, where it falls to about a tenth of its brightest.

::: figure fig:cri-lab-lamp {fig=q1-01-lab-lamp width=1 alt="A plot of brightness against the pixel position from 1000 to 3000 px. Five narrow peaks are marked with their wavelengths: 404.7 nm at 1120 px, 435.8 nm at 1282 px, 546.1 nm at 1876 px, the highest, and the pair 577.0 and 579.1 nm at 2063 and 2074 px. Unmarked peaks of the phosphor stand at about 1549, 1861, 2126 and 2291 px, the last one tall, with a low broad band near 1355 px."}
A simulated photo of a fluorescent lamp through the spectrometer, not a measurement: the brightness along one row against the pixel position $X$, from the model of the sample record. The five mercury lines used for the calibration are marked with their NIST wavelengths. The unmarked peaks come from the phosphor; the tall red peak near $2290\ \mathrm{px}$ is europium at about $\qty{612}{nm}$, and the green peak of terbium near $\qty{543}{nm}$ stands $15\ \mathrm{px}$ to the left of the green mercury line.
:::

*Analysis.*

1. Fit @eq:cri-calibration to the five pairs $(X, \lambda)$ by least squares, with a spreadsheet or with phyphox [@staacks2018]. Plot the residuals, $\lambda$ minus the fit, against $X$. They should look random and be less than about $\qty{1}{nm}$.
2. Find the standard deviation of the residuals, $s^2 = \sum r_i^2/(5 - 3)$. Then find the covariance matrix of the coefficients, $\mathbf{C} = s^2(\mathbf{A}^\mathsf{T}\mathbf{A})^{-1}$. Here the rows of $\mathbf{A}$ are $(1, x_i, x_i^2)$ with $x_i = X_i - X_\mathrm{c}$. A spreadsheet gives both.
3. For a new reading $X$, compute $\lambda$ from @eq:cri-calibration. Its uncertainty has two parts. The fit gives $\sigma_\mathrm{fit}^2 = \mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ with $\mathbf{J} = (1, x, x^2)$. The coefficients are correlated, so the terms of $\mathbf{C}$ off the diagonal must stay in the sum. The reading error $\sigma_X$ of the new line adds $(\mathrm{d}\lambda/\mathrm{d}X)\,\sigma_X$, with $\mathrm{d}\lambda/\mathrm{d}X = b_1 + 2b_2x$. The two parts are independent, so they add in quadrature.
4. Find the resolution: the width of a line at half its height, in pixels, times $\mathrm{d}\lambda/\mathrm{d}X$. Check whether the two yellow lines, $\qty{2.11}{nm}$ apart, are separate.

*A sample record.* The readings in the table are simulated, not measured. They come from a model of a DVD grating of $\qty{740}{nm}$ in front of a camera turned by $\qty{50}{°}$. A reading error of $1.5\ \mathrm{px}$ was added at random to each line. Take your own photos and use your own numbers; yours will differ, because your phone and your box differ.

| Light | Line | $X$ (px) |
| --- | --- | --- |
| mercury | $\qty{404.66}{nm}$ | 1120 |
| mercury | $\qty{435.83}{nm}$ | 1282 |
| mercury | $\qty{546.08}{nm}$ | 1876 |
| mercury | $\qty{576.96}{nm}$ | 2063 |
| mercury | $\qty{579.07}{nm}$ | 2074 |
| white LED | blue peak | 1364 |
| white LED | peak of the yellow band | 1957 |
| filament bulb | blue end, a tenth of the brightest | 1214 |
| filament bulb | red end, a tenth of the brightest | 2846 |

The fit with $X_\mathrm{c} = 1600\ \mathrm{px}$ gives $b_0 = \qty{496.48(74)}{nm}$, $b_1 = (0.18308 \pm 0.00068)\ \mathrm{nm/px}$ and $b_2 = (-1.86 \pm 0.41) \times 10^{-5}\ \mathrm{nm/px^2}$, @fig:cri-lab-calibration. The residuals are $+0.35$, $-0.54$, $+0.48$, $-0.29$ and $\qty{-0.01}{nm}$, so $s = \qty{0.61}{nm}$. A reading error of $1.5\ \mathrm{px}$ by itself gives about $\qty{0.3}{nm}$; the rest of $s$ comes from the shape of the quadratic. The correlation of $b_0$ and $b_2$ is $-0.93$: a fit with a larger curvature needs a smaller value at the centre.

For the blue peak of the LED, $x = -236\ \mathrm{px}$, and @eq:cri-calibration gives $\lambda = \qty{452.23}{nm}$. The sum $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ has three terms on the diagonal, $0.549 + 0.025 + \qty{0.052}{nm^2}$, and three terms off it, $-0.005 - 0.314 + \qty{0.007}{nm^2}$, so $\sigma_\mathrm{fit}^2 = \qty{0.316}{nm^2}$ and $\sigma_\mathrm{fit} = \qty{0.56}{nm}$. Without the terms off the diagonal the result would be $\qty{0.79}{nm}$, too large by 40 percent. The slope is $\mathrm{d}\lambda/\mathrm{d}X = 0.1919\ \mathrm{nm/px}$. The top of the blue peak is sharp enough to read to $1.5\ \mathrm{px}$, as for the lines. So the reading error adds $\qty{0.29}{nm}$, and
$$ \lambda_\mathrm{LED} = \qty{452.23}{nm} \pm \sqrt{\qty{0.316}{nm^2} + (\qty{0.29}{nm})^2} = \qty{452.2(6)}{nm} . $$
The yellow band of the LED is broad, and its peak is uncertain by about $10\ \mathrm{px}$. It gives $\qty{559.5(17)}{nm}$. The blue end of the bulb, read to $15\ \mathrm{px}$, is at $\qty{423(3)}{nm}$. @fig:cri-lab-spectra shows both spectra.

The red end of the bulb is at $X = 2846\ \mathrm{px}$, $772\ \mathrm{px}$ beyond the last line of the calibration. The fit gives $\qty{695.7}{nm}$ there, but this is an extrapolation. The shape error of the quadratic grows fast outside the lines. @eq:cri-grating with the angles of the camera gives $\qty{677.5}{nm}$ (@exr:cri-lab-extrapolate). Report the red end as "beyond $\qty{600}{nm}$" until you have a calibration line in the red.

The green line is about $6\ \mathrm{px}$ wide at half its height. At $\qty{546}{nm}$ the slope is $0.172\ \mathrm{nm/px}$, so the resolution is about $\qty{1.0}{nm}$. The yellow lines stand $11\ \mathrm{px}$ apart in the record, $13\ \mathrm{px}$ in the model, and they are separate.

::: figure fig:cri-lab-calibration {fig=q1-01-lab-calibration width=1 alt="Two panels. Panel a: the wavelength from 380 to 720 nm against the pixel position from 1000 to 3000 px. Five points of the mercury lines lie on a gently bending fitted curve between 1120 and 2074 px. Beyond the last point the fitted curve, drawn dashed, rises above a second, thin curve of the grating equation, and at 2846 px the two differ by about 18 nm. Panel b: the residuals of the five points, between minus 0.6 and plus 0.5 nm, around a zero line, inside a shaded band of plus and minus 0.61 nm."}
The calibration of the sample record, from simulated readings, not a measurement. (a) The five mercury lines (dots) and the quadratic fit @eq:cri-calibration (solid between the lines, dashed beyond them), with the grating equation @eq:cri-grating for the camera of the model (thin). Between the lines the two curves agree to better than $\qty{0.6}{nm}$; at the red end of the bulb, $X = 2846\ \mathrm{px}$, the quadratic is $\qty{18}{nm}$ too long. (b) The residuals, with the band $\pm s = \pm\qty{0.61}{nm}$.
:::

::: figure fig:cri-lab-spectra {fig=q1-01-lab-spectra width=0.8 alt="Two curves of relative brightness against the wavelength from 400 to 700 nm. The white LED curve has a narrow tall peak at 452 nm and a broad lower hump with its top near 560 nm. The filament bulb curve rises from near zero at about 420 nm to a broad maximum near 628 nm and falls steeply near 680 nm. The region beyond 579 nm is shaded as outside the calibration."}
Simulated spectra, not measurements: a white LED (accent) and a filament bulb at $\qty{2800}{K}$ (ink), as a model of a phone camera sees them, each scaled to its own maximum. The blue chip of the LED gives the narrow peak at $\qty{452}{nm}$, and the phosphor the broad band. The fall of the bulb above $\qty{650}{nm}$ comes from the filter of the camera, not from the bulb. The region beyond the last mercury line, $\qty{579}{nm}$, is outside the calibration (shaded).
:::

*Doubts.* The reading of a line depends on the row of the photo that you choose, because the image of the slit may tilt. Use the same row for all the lines and lights. The camera also adds its own response to every spectrum. The peak of a narrow line does not move. But the peak of a broad band moves towards the colours that the camera sees best. And the red end of the bulb is the end of the camera, not of the bulb. Chapter 3 needs the true shape and corrects for this. On a lamp with three phosphors, the green mercury line stands on the side of a terbium line near $\qty{543}{nm}$. So take the sharp top of the green peak, not the middle of the green band. If the phone moves in the box between two photos, the calibration no longer holds. To check, take a second photo of the lamp at the end.

*Your record.* Make the same table with your readings and the same fit. Try sunlight from a sheet of white paper. Dark lines of the Sun appear in the spectrum, such as the hydrogen line at $\qty{486}{nm}$ and the magnesium lines near $\qty{517}{nm}$. Find their wavelengths with your calibration, and compare the hydrogen line with the value that Chapter 8 gives. The sodium lines near $\qty{589}{nm}$ lie beyond the last line of the calibration, so their wavelengths from the fit are only an estimate.

::: safety
Never look at the Sun, through the box or without it, and never point the camera at the Sun. For sunlight use only the light from white paper in the sun. Cut the DVD and the card on a board, away from your hand. Take care with the sharp edges of the pieces of the disc. Use the fluorescent lamp only in its fitting. If a lamp breaks, open a window and leave the room for 15 minutes. Then collect the pieces with stiff card and tape, not with a vacuum cleaner. The lamp contains a small amount of mercury. A filament bulb gets hot: do not touch it while it is on.
:::
:::

The spectrometer of this lab is not a precise instrument. But it does what the spectrometers of 1900 did. A hot solid gives a continuous band in it, and a gas of atoms gives lines. Kirchhoff and Bunsen found the elements caesium, in 1860, and rubidium, in 1861, with an instrument of a prism and a few lenses. With your calibration you can measure the wavelength of a line to about one nanometre.
