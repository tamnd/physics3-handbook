---
title: "Lab: the Sun turns"
---

How do we know that the Sun turns, when its disk looks the same every day? In 1612 Galileo watched the spots cross the disk and found that the Sun turns about once a month [@fraknoi2022, Section 15.2]. This lab repeats his measurement on five images of SDO from May 2024, @fig:str-lab-images. You mark one group of spots on each image, read its longitude on the Sun, and fit a line to the longitudes against the time. The slope gives the period of rotation as seen from the Earth, and the motion of the Earth turns it into the true period.

::: figure fig:str-lab-images {fig=a1-07-lab-images width=1}
The five images of the lab, north up and west to the right [@sdo2026]. They show the Sun in visible light by the HMI of SDO at 0 h UT on 4, 6, 8, 10 and 12 May 2024 (on 4 May at 0 h 30). The ring marks the group 13664 as the Sun carries it across the disk. Each disk is drawn in one grey, with three darker levels for the spots. Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.
:::

## From the disk to the Sun

An image shows the spot on a flat disk, but the spot sits on a sphere. Measure its place from the centre in radii of the disk: $X$ to the west, at the right of the image, and $Y$ to the north. Find the centre and the radius $R$ in pixels from the edges of the disk. If the spot lies at the pixel $(x, y)$, with $y$ counted downwards as in most photo editors, and the centre at $(x_0, y_0)$, then
$$ X = \frac{x - x_0}{R} , \qquad Y = \frac{y_0 - y}{R} . $$ {#eq:str-lab-xy}

Take the axis of the Sun to lie in the plane of the sky, with its north pole at the top of the image. SDO turns its images so that the north of the Sun is up. A circle of latitude then appears as a straight line across the disk, @fig:str-lab-coords. A spot at the latitude $\phi$ lies at the height $\sin\phi$ of the radius, so
$$ \phi = \arcsin Y . $$ {#eq:str-lab-lat}
The spot turns on a circle of radius $\cos\phi$. The central meridian runs from the pole through the middle of the disk. At the longitude $\psi$ from it, the spot lies $X = \cos\phi\,\sin\psi$ from the axis, and
$$ \psi = \arcsin \frac{X}{\cos\phi} . $$ {#eq:str-lab-lon}
The angle $\psi$ is negative on the east half of the disk, at the left, and positive on the west half.

::: figure fig:str-lab-coords {fig=a1-07-lab-coords width=1}
How the lab reads the place of a spot. (a) The disk as SDO shows it, north up and west to the right, with the axis of the Sun in the plane of the sky. The circles of latitude every $\qty{30}{°}$ appear as straight lines, the meridians as half ellipses. A spot at $X$, $Y$, in units of the radius, has the latitude $\phi = \arcsin Y$. (b) The Sun seen from above its north pole. The spot turns on a circle of radius $\cos\phi$, and seen from the Earth it lies $X = \cos\phi\,\sin\psi$ from the axis. The spot is 13664 on 8 May 2024; $\psi$ is drawn at $\qty{40}{°}$ so that the angle shows.
:::

## The period from a line

The Sun turns at a steady rate, so the longitude of a spot grows in step with the time $t$:
$$ \psi = \psi_0 + \omega t . $$ {#eq:str-lab-line}
The slope $\omega$ is the rate of turning in degrees a day. Fit the line through the points by least squares, the method of S22 Statistics of Math 3.0. One turn of $\qty{360}{°}$ takes the synodic period, the time of a turn seen from the Earth:
$$ T_\mathrm{syn} = \frac{\qty{360}{°}}{\omega} . $$ {#eq:str-lab-tsyn}
The Earth moves along its orbit in the same sense as the Sun turns. A spot must then turn a little more than once to face the Earth again, as for an inner planet, @eq:kep-synodic-inner. With $T_\mathrm{yr} = \qty{365.25}{d}$, the sidereal period, the turn against the stars, follows from
$$ \frac{1}{T_\mathrm{sid}} = \frac{1}{T_\mathrm{syn}} + \frac{1}{T_\mathrm{yr}} . $$ {#eq:str-lab-tsid}

## The lab

::: lab lab:str-sun-rotation (The Sun turns) {kind=home kit=phone}
*Goal.* Find the period of rotation of the Sun from one group of spots on five images, as seen from the Earth and against the stars, with uncertainties.

*Kit.* A phone or a computer with a photo editor that shows the position of the pointer in pixels. The five images of HMI of 4 to 12 May 2024 from the data set `sdo-hmi`, or the same images on the website of SDO [@sdo2026]. A calculator or a spreadsheet that fits a straight line. For the live option, a long box or tube, a piece of foil, a pin, tape and a white card.

*Set-up.* Open the first image at full size. Note its time, and check that north is up: on these images the spots of 13664 lie south of the equator, below the middle of the disk.

*Steps.*

1. On each image, read the pixels of the left and right edges of the disk along a row through the middle. Read the top and bottom edges along a column. The centre $(x_0, y_0)$ lies halfway between them, and $R$ is half the width.
2. Choose the group 13664, the ringed one in @fig:str-lab-images, and read the pixel $(x, y)$ of the middle of its largest dark core on each image.
3. Find $X$ and $Y$ from @eq:str-lab-xy, the latitude from @eq:str-lab-lat and the longitude from @eq:str-lab-lon.
4. Find the time $t$ of each image in days from 4 May 2024 at 0 h UT.

*Analysis.*

1. Plot $\psi$ against $t$, and fit a straight line, @eq:str-lab-line. Take its slope $\omega$ and the uncertainty of the slope from the fit.
2. Find the synodic period from @eq:str-lab-tsyn. The relative uncertainty of $T_\mathrm{syn}$ is that of $\omega$.
3. Find the sidereal period from @eq:str-lab-tsid. An error $\delta T_\mathrm{syn}$ changes it by $(T_\mathrm{sid}/T_\mathrm{syn})^2\,\delta T_\mathrm{syn}$.
4. Compare your latitudes with the five readings. They should agree to a degree or so.

*A sample record.* The spot of 13664 on the five images, by @eq:str-lab-lat and @eq:str-lab-lon:

| date (May 2024) | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- |
| $t$ (d) | 0.02 | 2.00 | 4.00 | 6.00 | 8.00 |
| $X$ | $-0.617$ | $-0.243$ | 0.156 | 0.555 | 0.824 |
| $Y$ | $-0.306$ | $-0.298$ | $-0.306$ | $-0.314$ | $-0.312$ |
| $\phi$ (°) | $-17.8$ | $-17.4$ | $-17.8$ | $-18.3$ | $-18.2$ |
| $\psi$ (°) | $-40.4$ | $-14.8$ | 9.4 | 35.8 | 60.2 |

The fit, @fig:str-lab-fit, gives $\psi_0 = \qty{-40.4}{°}$ and $\omega = \qty{12.61}{°/d} \pm \qty{0.09}{°/d}$, and every point lies within $\qty{0.6}{°}$ of the line. By @eq:str-lab-tsyn
$$ T_\mathrm{syn} = \frac{\qty{360}{°}}{\qty{12.61}{°/d}} = \qty{28.55}{d} , $$
with the relative uncertainty $0.09/12.61 = 0.70$ percent, or $\qty{0.20}{d}$. By @eq:str-lab-tsid
$$ \frac{1}{T_\mathrm{sid}} = \frac{1}{\qty{28.55}{d}} + \frac{1}{\qty{365.25}{d}} , \qquad T_\mathrm{sid} = \qty{26.48}{d} , $$
with the uncertainty $(26.48/28.55)^2 \times \qty{0.20}{d} = \qty{0.17}{d}$. The Sun turns in about 25 days at its equator and 28 days at the latitude $\qty{40}{°}$ [@fraknoi2022, Section 15.2]. A spot near $\qty{20}{°}$ should take a time between the two, and it does.

::: figure fig:str-lab-fit {fig=a1-07-lab-fit width=0.8}
The sample record: the longitude $\psi$ of the group 13664 from the central meridian against the time $t$ from 4 May 2024 at 0 h UT, by @eq:str-lab-lat and @eq:str-lab-lon, with the fitted line @eq:str-lab-line. Its slope is $\omega = \qty{12.61}{°/d} \pm \qty{0.09}{°/d}$, and the points lie within $\qty{0.6}{°}$ of the line.
:::

*Your record.* Make the same table with your own readings, and give $\omega$, $T_\mathrm{syn}$ and $T_\mathrm{sid}$ with their uncertainties. Then do the same for a second group, 13667, which lies north of the equator on the images of 6 to 12 May.

*The live option.* A pinhole shows the Sun itself, @fig:str-lab-pinhole. Cover one end of a long box or tube with foil, and make a hole of about 1 mm in it with a pin. Tape a white card inside the other end, and cut a window in the side near the card. Stand with your back to the Sun and rest the box on your shoulder. Turn it until the image of the Sun falls on the card. The Sun spans $\qty{0.533}{°}$, so a box of 1 m makes an image $1000 \times 2\tan\qty{0.2665}{°} = \qty{9.3}{mm}$ across, and a box of 2 m one of $\qty{18.6}{mm}$. The hole blurs the image by its own width, so only the largest groups show as dark marks, near the maximum of the cycle. The image is too small and too soft for the measurement, which uses the images of SDO.

::: figure fig:str-lab-pinhole {fig=a1-07-lab-pinhole width=0.8}
The live option. A pinhole in foil at one end of a box 1 m long makes an image of the Sun $\qty{9.3}{mm}$ across on a card at the other end. Stand with your back to the Sun and look only at the card, through a window in the side of the box. The inset enlarges the image. Not to scale.
:::

*What the method cannot do.* The formulas take the axis of the Sun in the plane of the sky, but in May it leans away from us by about $\qty{3.4}{°}$. The middle of the disk then lies at the latitude $B_0 = \qty{-3.4}{°}$ on the Sun. A spot near the middle seems $\qty{3.4}{°}$ too far north. That is why the sample latitudes are near $\qty{-18}{°}$, while the true latitude of 13664 is near $\qty{-21}{°}$. The longitudes of the data set, computed with $B_0$, give $T_\mathrm{sid} = \qty{26.2}{d} \pm \qty{0.2}{d}$, so the simple formulas make the Sun turn $\qty{0.3}{d}$ too slowly. Near the limb $X$ changes little as the spot moves, and a small error in $X$ gives a large error in $\psi$. A group also grows and changes shape over a week, so its middle drifts a little on the Sun. Five images over eight days cover less than a third of a turn. Spots at other latitudes turn at other rates, and one group gives the period at one latitude only.

::: safety
Never look at the Sun, with your eyes or through binoculars, a telescope or a phone, not even at sunrise or sunset. Damage to the eye has no pain, and it does not heal. Never point binoculars, a telescope or a phone camera at the Sun. For the live option, stand with your back to the Sun and look only at the image on the card, never through the pinhole. A filter from a shop is safe only if it is made to the standard ISO 12312-2 and is not damaged; this lab needs none. The measurement itself uses only the images of SDO.
:::
:::

Galileo drew the spots by hand, day after day. Five images and a straight line now give the period to under one percent. The largest error that remains is the tilt of the axis.
