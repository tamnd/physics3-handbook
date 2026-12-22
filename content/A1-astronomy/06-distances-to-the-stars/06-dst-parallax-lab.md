---
title: "Lab: parallax with a phone"
---

This lab measures the distance of a far tower with a phone, a tape and a few metres of ground. You photograph the tower from the two ends of a measured baseline, and between the two photos the tower moves against a far hill behind it. This is the parallax of @sec:dst-parallax on the scale of a park. From the shift in pixels and the angular scale of the camera you find the distance with its uncertainty, and a map checks it.

## The distance from a shift

Stand at one end A of a baseline of length $b$, and then at the other end B, @fig:dst-lab-setup. The lines of sight from A and from B meet at the tower at a small angle $\varpi$. If the tower is far compared with $b$, and the baseline is square on to the line of sight, the arc of radius $d$ that this angle cuts is nearly $b$, so
$$ d = \frac{b}{\varpi} , $$ {#eq:dst-lab-distance}
with $\varpi$ in radians. The parallax of a star is this angle for $b = \qty{1}{au}$, @eq:dst-parallax. At $\varpi = \qty{1.2}{°}$ the small angle puts the tower too far by only 0.004 percent.

::: figure fig:dst-lab-setup {fig=a1-06-lab-setup width=0.9}
The set-up. (a) Seen from above, north up: the phone on its tripod at the two ends A and B of the baseline $b$. The lines of sight meet at the tower at the angle $\varpi$ and go on to the far hill, which they reach at two places. (b) The two photos: from A the tower stands $n_\mathrm{A}$ pixels to the right of a notch of the hill, from B only $n_\mathrm{B}$. Not to scale.
:::

The tower does not move against fixed directions, but against the hill, and the hill moves too, by the angle $b/d_\mathrm{H}$ for a hill at the distance $d_\mathrm{H}$. The shift that you measure is $\varpi - b/d_\mathrm{H}$. Call $d_0$ the distance that this shift gives by @eq:dst-lab-distance, and add the hill back:
$$ \frac{1}{d} = \frac{1}{d_0} + \frac{1}{d_\mathrm{H}} . $$ {#eq:dst-lab-hill}
Without the correction the result is too far by the fraction $d_0/d_\mathrm{H}$ of $d$. A hill 100 times farther than the tower moves it by 1 percent, and a hill 10 times farther by 10 percent. Correct for the hill when this fraction is not small against your uncertainty.

::: example ex:dst-lab-tower (A tower from a baseline of 5 m)
From the two ends of a baseline $b = \qty{5.0}{m}$ a tower shifts by $\qty{1.2}{°}$ against a hill far behind it. The shift is read to $\qty{0.05}{°}$ and the baseline to $\qty{0.02}{m}$. How far is the tower? What changes if the hill is only $\qty{3.0}{km}$ away?

In radians the shift is $\varpi = 1.2 \times \pi/180 = \qty{0.02094}{rad}$, so by @eq:dst-lab-distance
$$ d = \frac{b}{\varpi} = \frac{\qty{5.0}{m}}{\qty{0.02094}{rad}} = \qty{239}{m} . $$
The relative uncertainties of the shift and the baseline are $0.05/1.2 = 0.042$ and $0.02/5.0 = 0.004$. They add in quadrature to $\sqrt{0.042^2 + 0.004^2} = 0.042$, or 4.2 percent, so $d = \qty{239}{m} \pm \qty{10}{m}$.

A hill at $d_\mathrm{H} = \qty{3.0}{km}$ moves by $b/d_\mathrm{H} = \qty{0.00167}{rad} = \qty{0.095}{°}$, and the tower moves by $\qty{1.2}{°} + \qty{0.095}{°} = \qty{1.295}{°}$ against fixed directions. By @eq:dst-lab-hill
$$ \frac{1}{d} = \frac{1}{\qty{239}{m}} + \frac{1}{\qty{3000}{m}} , \qquad d = \qty{221}{m} . $$
Without the correction the result is too far by the fraction $\qty{239}{m}/\qty{3000}{m} = 0.080$ of $d$, twice its uncertainty.
:::

## From pixels to an angle

A phone measures the shift in pixels. Pick a sharp point of the hill, a notch or the corner of a far building. In each photo, count the pixels from it to the edge of the tower: $n_\mathrm{A}$ in the photo from A and $n_\mathrm{B}$ in the photo from B, @fig:dst-lab-shift. The shift is
$$ \Delta n = n_\mathrm{A} - n_\mathrm{B} . $$ {#eq:dst-lab-shift}
A photo editor that shows the position of the pointer reads the pixels. A small turn of the phone between the photos moves the hill and the tower together, so $\Delta n$ hardly changes if the phone does not point the same way twice.

::: figure fig:dst-lab-shift {fig=a1-06-lab-shift width=0.9}
Simulated photos, not real ones: a strip of each photo of the first pair of the sample record, with the pixel from the left edge. The phone pointed differently for the two photos, so the notch of the hill lies at different pixels, but the shift of the tower against it is $\Delta n = 155 - 108 = 47$ pixels.
:::

If one pixel near the middle of the photo covers the angle $\theta_\mathrm{px}$, the angular scale of the camera, the shift is $\theta_\mathrm{px}\Delta n$ and
$$ d_0 = \frac{b}{\theta_\mathrm{px}\,\Delta n} . $$ {#eq:dst-lab-pixels}
If the errors of $b$, $\theta_\mathrm{px}$ and $\Delta n$ are independent, their relative uncertainties add in quadrature to that of $d_0$.

## The angular scale of the camera

Photograph an object of known length $\ell$ from a known distance $d_\mathrm{c}$, square on and in the middle of the photo: two marks on a wall, a door, or the posts of a goal. If the object spans $n_\mathrm{c}$ pixels,
$$ \theta_\mathrm{px} = \frac{\ell}{d_\mathrm{c}\,n_\mathrm{c}} , $$ {#eq:dst-lab-scale}
@fig:dst-lab-scale. Use the same camera and the same zoom as for the tower. Many phones change to another lens when you zoom, and each lens has its own scale.

::: figure fig:dst-lab-scale {fig=a1-06-lab-scale width=0.9}
The angular scale from a known object. (a) Seen from above: two marks $\ell = \qty{2.000}{m}$ apart on a wall, $d_\mathrm{c} = \qty{15.00}{m}$ from the phone. (b) A strip of the simulated photo, not a real one: the marks at pixels 1801 and 2200, so $n_\mathrm{c} = 399$. Not to scale.
:::

The maker of the phone may give the field of view $\theta_\mathrm{w}$ across the width of $n_\mathrm{w}$ pixels. The mean scale $\theta_\mathrm{w}/n_\mathrm{w}$ is not the scale near the middle, where you measure. A camera puts a direction at the angle $a$ from its axis at a distance from the middle of the photo that grows as $\tan a$, so a pixel near the edge covers a smaller angle. Near the middle
$$ \theta_\mathrm{px} = \frac{2\tan(\theta_\mathrm{w}/2)}{n_\mathrm{w}} , $$ {#eq:dst-lab-fov}
in radians, 13 percent more than the mean scale for $\theta_\mathrm{w} = \qty{67}{°}$. Some makers give a focal length "equivalent to 35 mm film" instead, such as $\qty{26}{mm}$. A photo of 4:3 then has $2\tan(\theta_\mathrm{w}/2) = \qty{34.6}{mm}/\qty{26}{mm}$, so $\theta_\mathrm{w} = \qty{67}{°}$. The maker rounds these numbers, so the field of view checks the calibration to a few percent but does not replace it.

## The lab

::: lab lab:dst-phone-parallax (Parallax with a phone) {kind=home kit=phone}
*Goal.* Find the distance of a tower a few hundred metres away from its shift against a far hill between two photos, with its uncertainty, and check it with a map.

*Kit.* A phone with a camera, a tripod or a clamp that holds the phone steady, a tape measure of at least $\qty{10}{m}$, chalk to mark the ground, a notebook and a second person. A photo editor that shows the position of the pointer in pixels, on the phone or on a computer. A map with a scale, or a web map that measures distances.

*Set-up.* Choose a tower, a mast or a tall chimney 200 m to 1 km away, with a hill or a far building behind it, if you can at least 10 times farther. Find a level place where you can stay for an hour, such as a park, a school ground or an open square. Mark the two ends of a baseline of 4 m to 10 m with chalk, square on to the direction of the tower. Use the main camera at 1×, and turn off the portrait mode.

*Calibration.*

1. Mark two points $\qty{2}{m}$ apart on a wall, or take a door or a goal, and measure the length $\ell$ to the millimetre.
2. Stand square on to it, 10 m to 20 m away, and measure the distance $d_\mathrm{c}$ from the phone to the wall with the tape.
3. Take three photos with the object in the middle, and read the pixels of its two ends.

*Photos of the tower.*

1. Set the phone on the tripod at A, with the tower near the middle of the photo, and take a photo. Move the tripod to B, point at the tower again and take a photo. This is one pair.
2. Take five pairs, and set up the tripod again for each photo.
3. Measure the baseline between the marks to the centimetre. Check with the tape that it is square on: a baseline turned by the angle $\alpha$ acts as $b\cos\alpha$, 1.5 percent shorter at $\qty{10}{°}$.

*Analysis.*

1. Find $\theta_\mathrm{px}$ from @eq:dst-lab-scale, and its relative uncertainty from those of $\ell$, $d_\mathrm{c}$ and $n_\mathrm{c}$. Compare it with @eq:dst-lab-fov.
2. Read $n_\mathrm{A}$ and $n_\mathrm{B}$ in each pair and find $\Delta n$. Take the mean of the pairs, and its uncertainty, the standard deviation over the square root of the number of pairs.
3. Find $d_0$ from @eq:dst-lab-pixels with the mean $\Delta n$, and $d$ from @eq:dst-lab-hill with the distance of the hill from the map.
4. The scale and the baseline are the same in every pair of one phone, so their errors are common to all the pairs, not independent. Add their relative uncertainties once to that of the mean $\Delta n$, and do not divide them by the square root of the number of pairs.
5. On the map, find the distance from the middle of the baseline to the tower, with its uncertainty, and compare.

*A sample record.* The record below is simulated, not a measurement. A model phone takes photos 4000 pixels wide through a pinhole with a focal length of 3000 pixels, and its maker gives a field of view of $\qty{67}{°}$. The tower is $\qty{352}{m}$ away by the map, and the notch of the hill $\qty{3.0}{km}$. Each photo has a random error of $\qty{1}{°}$ in its pointing and of 1 pixel in each position.

The calibration uses two marks $\qty{2.000}{m}$ apart, to 3 mm, at $d_\mathrm{c} = \qty{15.00}{m}$, to 5 cm. They lie at pixels 1801 and 2200, so $n_\mathrm{c} = 399$, read to $\sqrt{2}$ pixels. By @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{2.000}{m}}{\qty{15.00}{m} \times 399} = \qty{3.342e-4}{rad} = \qty{0.01915}{°} $$
a pixel, with the relative uncertainty $\sqrt{0.150^2 + 0.333^2 + 0.354^2} = 0.509$ percent. The field of view gives $2\tan\qty{33.5}{°}/4000 = \qty{3.309e-4}{rad}$ by @eq:dst-lab-fov, 1.0 percent less. The mean scale, $\qty{67}{°}/4000 = \qty{0.01675}{°}$, is 12.5 percent less, and would put the tower 14 percent too far.

The five pairs, on a baseline $b = \qty{6.00}{m}$ measured to 2 cm, with the hill on the left of the tower:

| pair | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $n_\mathrm{A}$ | 155 | 152 | 152 | 154 | 153 |
| $n_\mathrm{B}$ | 108 | 111 | 106 | 110 | 109 |
| $\Delta n$ | 47 | 41 | 46 | 44 | 44 |

The mean shift is 44.4 pixels, with the standard deviation 2.30, so its uncertainty is $2.30/\sqrt{5} = 1.03$ pixels, 2.32 percent. By @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{6.00}{m}}{\qty{3.342e-4}{rad} \times 44.4} = \qty{404}{m} . $$
The baseline, the scale and the mean shift add 0.333, 0.509 and 2.32 percent. The first two enter all five pairs, so they count once, and the total is $\sqrt{0.333^2 + 0.509^2 + 2.32^2} = 2.40$ percent, $\qty{9.7}{m}$.

The map puts the hill at $\qty{3.0}{km}$, to $\qty{0.2}{km}$. By @eq:dst-lab-hill
$$ \frac{1}{d} = \frac{1}{\qty{404}{m}} + \frac{1}{\qty{3000}{m}} , \qquad d = \qty{356}{m} . $$
The uncertainty of $1/d$ is that of $1/d_0$, 2.40 percent of it, and that of $1/d_\mathrm{H}$, $\qty{0.2}{km}/(\qty{3.0}{km})^2$, in quadrature. So $d = \qty{356}{m} \pm \qty{8}{m}$. The map puts the tower $\qty{352}{m}$ from the middle of the baseline, to about $\qty{5}{m}$, and the two agree. Without the correction, $d_0$ is 13 percent beyond $d$, six times the uncertainty of $d$.

Had the scale and the baseline been divided by $\sqrt{5}$, as if their errors were independent, the uncertainty would be 2.33 percent instead of 2.40. With five pairs the scatter of the shift rules. With 100 pairs of the same scatter the shift adds 0.52 percent, and the total is 0.80 percent, not 0.52. The scale and the baseline set a floor of 0.61 percent that more pairs cannot lower. @fig:dst-lab-readers sets the result beside nine other readers.

::: figure fig:dst-lab-readers {fig=a1-06-lab-readers width=0.9}
Simulated results, not measurements: the distance $d$ of a tower that ten readers find, divided by the distance $d_\mathrm{map}$ on the map, with the bar of its uncertainty. Each reader has their own phone, tower and hill. The hollow circles are the same readings without the correction for the hill, @eq:dst-lab-hill. On the dashed line the result equals the map.
:::

*Your record.* Make the same tables with your own photos. Give the scale from the calibration and from the field of view, the shifts of the pairs, the distance with its uncertainty, and the distance on the map.

*What the method cannot do.* The shift falls as $1/d$. At $\qty{5}{km}$ a baseline of $\qty{6}{m}$ shifts the tower by 3.6 pixels of the sample phone, and an error of 1 pixel is 28 percent of it. The method needs the distance of the hill from a map, unless the hill is 100 times farther than the tower. A star has the same trouble, since the far stars that it shifts against have small parallaxes of their own. A lens bends the photo near its edges, so keep the tower and the hill near the middle. Hot air over roofs and roads makes the edge of the tower shimmer by a pixel or more. Nor can a phone reach the stars. A star at 1 pc shifts by $\qty{1}{″}$ over a baseline of 1 au, @eq:dst-parallax, which is 0.015 pixel of this phone. That needs a telescope, or a satellite such as Gaia, @sec:dst-gaia.

::: safety
Stay on public paths and open ground, off roads and private land, and ask before you set up in a school ground or a yard. Do not stand in traffic or in the road for a photo: choose a baseline where both ends are safe. Work with another person, who watches for cars and bicycles while you look at the screen. Do not climb onto a wall or a roof for a better view, and keep the tripod and the tape out of the way of people who walk past.
:::
:::
