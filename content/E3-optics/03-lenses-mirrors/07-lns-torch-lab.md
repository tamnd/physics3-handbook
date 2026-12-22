---
title: "Lab: focal lengths with a phone torch"
---

This lab tests the thin lens equation with the lenses of the kit, the torch of a phone and a white card. You put a lit shape at eight distances in front of the weaker lens and find the sharp image on the card each time. A straight line through the reciprocals of the distances gives the focal length. Then you check it with a far object, and you measure the focal length of the two lenses in contact. @fig:lns-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:lns-lab-setup {fig=e3-03-lab-setup width=1}
The set-up seen from the side. The phone stands on its edge on a stack of books, with its torch facing the lens. A piece of foil with a cut-out arrow covers the torch and is the object. The lens stands upright in a clip, and a white card on a second stand catches the image. A ruler along the table gives the object distance $s_\mathrm{o}$, from the arrow to the middle of the lens. It also gives the image distance $s_\mathrm{i}$, from the middle of the lens to the card. The drawing is not to scale.
:::

## A straight line from the thin lens equation

Write @eq:lns-thin-lens as
$$ \frac{1}{s_\mathrm{i}} = \frac{1}{f} - \frac{1}{s_\mathrm{o}} . $$ {#eq:lns-lab-line}
A plot of $1/s_\mathrm{i}$ against $1/s_\mathrm{o}$ is a straight line with the slope $-1$. It cuts both axes at $1/f$. A plot of $s_\mathrm{i}$ against $s_\mathrm{o}$ would be a hyperbola, whose shape is hard to test by eye. The line also tests the equation, which fails for this lens if the slope differs from $-1$.

::: lab lab:lns-torch-focal-length (Focal lengths with a phone torch) {kind=home kit=optics}
*Goal.* Find the image of a lit arrow at eight object distances from \qty{150}{mm} to \qty{700}{mm}. Find the focal length of the weaker lens from the line of $1/s_\mathrm{i}$ against $1/s_\mathrm{o}$, and again from a far object. Measure the focal length of the two lenses in contact and compare it with @eq:lns-contact.

*Kit.* The two lenses of the kit, of about \qty{100}{mm} and \qty{25}{mm}. A phone with a torch, a piece of kitchen foil and a pin. Two clips or lumps of modelling clay to hold the lens and the card upright. A white card, a ruler or tape measure of \qty{1}{m}, and a stack of books.

*Steps.*

1. Cut an arrow about \qty{10}{mm} tall out of the foil with the pin and the tip of a knife. Tape the foil over the torch so that the arrow is the only light.
2. Lay the ruler along the table. Stand the phone on its edge on the books. Put the arrow at the zero of the ruler and at the height of the middle of the lens.
3. Stand the weaker lens at $s_\mathrm{o} = \qty{150}{mm}$, measured to the middle of the glass. Make the room dim.
4. Move the card along the ruler until the image of the arrow is sharpest. Move it past the sharp point both ways and take the middle. Read $s_\mathrm{i}$ to \qty{1}{mm}.
5. Do the same at $s_\mathrm{o} = 175$, 200, 250, 300, 400, 500 and \qty{700}{mm}. Note at each step whether the image is upright or upside down, and larger or smaller.
6. For a far object, take the lens to a window. Catch the image of a house or a tree at least \qty{5}{m} away on the card, and read $s_\mathrm{i}$. Note the distance to the object.
7. Repeat step 6 with the stronger lens, and then with the two lenses held together. Read the short distances to \qty{0.5}{mm}.

::: safety
A lens focuses sunlight into a hot spot that can burn skin and set paper on fire. Never look at the Sun through a lens, and never point a lens at the Sun. Do step 6 with the Sun behind you or with the sky overcast. Keep the lenses in their box and out of sunlight when you are not using them, and never leave a lens on a windowsill. The torch of a phone is bright at close range. Do not look into it from close up, and keep the foil on it during the lab. Keep the books and the cable of the phone clear of the edge of the table.
:::
:::

## The analysis

*Simulated readings.* The readings in the tables of this section are simulated readings, not a measurement. They were computed from @eq:lns-thin-lens with $f = \qty{101.5}{mm}$, with a random error of 1.2 per cent in each image distance, and rounded to \qty{1}{mm}. Make your own runs and use your own numbers.

| $s_\mathrm{o}$ (mm) | 150 | 175 | 200 | 250 | 300 | 400 | 500 | 700 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s_\mathrm{i}$ (mm) | 314 | 245 | 204 | 173 | 153 | 136 | 130 | 119 |
| $1/s_\mathrm{o}$ ($\mathrm{m}^{-1}$) | 6.667 | 5.714 | 5.000 | 4.000 | 3.333 | 2.500 | 2.000 | 1.429 |
| $1/s_\mathrm{i}$ ($\mathrm{m}^{-1}$) | 3.185 | 4.082 | 4.902 | 5.780 | 6.536 | 7.353 | 7.692 | 8.403 |
| sum ($\mathrm{m}^{-1}$) | 9.851 | 9.796 | 9.902 | 9.780 | 9.869 | 9.853 | 9.692 | 9.832 |

All the images were real and upside down. They were larger than the arrow for $s_\mathrm{o}$ below \qty{200}{mm}, about the same size at \qty{200}{mm} and smaller beyond, as @fig:lns-image-distance predicts.

A straight line with a free slope fits the eight points with the slope $-0.989 \pm 0.014$ and the intercept $9.78 \pm 0.06\ \mathrm{m}^{-1}$. The slope agrees with $-1$ within its error, so the thin lens equation holds over this range. The intercept gives $f = 1/(9.78\ \mathrm{m}^{-1}) = \qty{102.3}{mm}$, with an error of \qty{0.6}{mm}. @fig:lns-lab-record shows the points and the line.

::: figure fig:lns-lab-record {fig=e3-03-lab-record width=1}
Simulated readings of the lab, not a measurement. (a) $1/s_\mathrm{i}$ against $1/s_\mathrm{o}$ for the eight object distances, with the straight line that fits best. Its slope is $-0.989$, and it cuts the vertical axis at $1/f$. (b) The residuals, the distance of each point from the line, against $1/s_\mathrm{o}$. They scatter about zero, with no trend.
:::

With the slope fixed at $-1$, each column gives its own value of $1/f$, the sum in the last row of the table. The mean of the eight sums is $9.822\ \mathrm{m}^{-1}$, with a standard error of $0.023\ \mathrm{m}^{-1}$. So
$$ f = \qty{101.8}{mm} \pm \qty{0.2}{mm} . $$
The far object gives a third value. A tree \qty{6.0}{m} away made its image at $s_\mathrm{i} = \qty{103}{mm}$. Then $1/f = 1/103 + 1/6000$, and $f = \qty{101.3}{mm}$. A reading error of \qty{1}{mm} makes this value uncertain by \qty{1}{mm}, so it agrees with the fit. Taking the far object as infinitely far would give \qty{103}{mm}, which is \qty{1.7}{mm} too long.

The stronger lens made the image of the same tree at \qty{26.0}{mm}, so its focal length is \qty{25.9}{mm}. By @eq:lns-contact the pair should have $1/f = 1/101.8 + 1/25.9$, so $f = \qty{20.6}{mm}$. The two lenses together made the image at \qty{20.5}{mm}, which gives $f = \qty{20.4}{mm}$, the same within the reading error of \qty{0.5}{mm}.

## The uncertainty

The largest error is the sharp point of the image. The image stays nearly sharp over a few millimetres, more so when the image is far from the lens. That is why the method of step 4 reads both edges of the sharp region and takes the middle. A second error comes from the thickness of the lens. Strictly, the distances run from the principal planes of @sec:lns-matrices, not from the middle of the glass. For a magnifying glass \qty{4}{mm} thick the planes lie within about \qty{1}{mm} of the middle. For the stronger lens, which is thicker for its focal length, this error is a larger part of $f$. The object is not a point but an arrow of \qty{10}{mm}. A simple lens brings off-axis points to a focus on a curved surface, so set the card for the middle of the arrow.

## Your own camera

Every phone photo stores its focal length and f-number in its EXIF data, which most gallery apps show under "details". A phone may list a focal length of \qty{4.25}{mm} and also a "35 mm equivalent" of \qty{26}{mm}. The equivalent is the focal length that gives the same field of view on a film frame with a diagonal of \qty{43.3}{mm}. So the diagonal of the sensor is $43.3 \times 4.25/26 = \qty{7.1}{mm}$. Read the data of your own photos, find the diagonal of your sensor, and compare it with the size that the maker states.

::: check chk:lns-torch-lab
1. Why does the lab plot $1/s_\mathrm{i}$ against $1/s_\mathrm{o}$, and not $s_\mathrm{i}$ against $s_\mathrm{o}$?
2. Where does the fitted line cut the horizontal axis, and what does that point mean?
3. Which reading of the table gives an image of the same size as the arrow?
4. Why is the image of a tree \qty{6}{m} away not exactly in the focal plane?
5. Find the diagonal of the sensor of a phone whose photos list $f = \qty{6.9}{mm}$ and a 35 mm equivalent of \qty{24}{mm}.
:::
