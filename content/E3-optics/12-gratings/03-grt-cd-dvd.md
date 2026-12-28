---
title: Tracks as gratings
---

Tilt a CD under a lamp, and bands of colour run across it. A pressed CD holds no dye that could make them, and the colours change as the disc turns. Its data lie along a spiral track, and the turns of the spiral repeat across the disc like the lines of a grating. This section reads a CD and a DVD as reflection gratings. It measures the spacing of their tracks with a laser pointer and a sheet of card, and explains their colours.

## The tracks of a disc

A CD stores its data as short pits pressed into plastic, along a spiral that winds out from the centre. The plastic is coated with metal, and a laser reads the pits through it. The turns of the spiral lie \qty{1.6}{\micro m} apart, within \qty{0.1}{\micro m} [@ecma130]. On a DVD the turns are $\qty{0.74}{\micro m} \pm \qty{0.03}{\micro m}$ apart [@ecma267], and on a Blu-ray disc about \qty{0.32}{\micro m}. A CD is read with infrared light near \qty{780}{nm}, a DVD with red light near \qty{650}{nm}, and a Blu-ray disc with violet light near \qty{405}{nm}. A smaller spot of light fits closer tracks (@fig:grt-tracks).

::: figure fig:grt-tracks {fig=e3-12-tracks width=1}
The tracks of three discs, drawn to the same scale from their standard spacings. (a) A CD, \qty{1.6}{\micro m}. (b) A DVD, \qty{0.74}{\micro m}. (c) A Blu-ray disc, \qty{0.32}{\micro m}. The pits along each track carry the data. The circles show the size of the spot that reads each disc.
:::

The pits along a track differ in length, but the tracks themselves repeat across the disc with the period $d$. Over a small patch the circles are nearly straight. So a patch of a disc is a reflection grating whose lines run along the track. A CD has $1/\qty{1.6}{\micro m} = 625$ lines per millimetre, and a DVD 1351. The orders spread across the tracks, along a radius of the disc.

The data layer lies inside the plastic, about \qty{1.2}{mm} from the face of a CD and \qty{0.6}{mm} from the face of a DVD. Does the plastic bend the orders? It bends each one inside, but on the way out it bends it back. The flat face of the plastic does not change the component of the wave vector along the surface. So by @sec:grt-equation the orders leave the disc at the angles of @eq:grt-equation in air, with the wavelength in air. The plastic only shifts each beam sideways, by less than a millimetre.

## The spacing from a laser

The angles of the orders give the spacing $d$ when the wavelength is known. A laser pointer gives one wavelength, and a sheet of card catches the orders (@fig:grt-disc-laser). Make a small hole near the middle of a sheet of A4 card, which is \qty{210}{mm} by \qty{297}{mm}. Shine the pointer through the hole, square onto the shiny face of the disc. Use only a pointer of class 2, below \qty{1}{mW}. Do not use a cheap green pointer without an infrared filter, since it can leak invisible light of \qty{1064}{nm}. Hold the disc parallel to the card at the distance $L$. Turn the long side of the card along a radius of the disc. The first orders come back to the card as two spots, one on each side of the hole, a distance $2X$ apart.

::: figure fig:grt-disc-laser {fig=e3-12-disc-laser width=1}
Measuring the track spacing of a DVD, seen from the side, to scale. A red pointer shines through a hole in a sheet of A4 card onto the disc, \qty{75}{mm} away. The orders 1 and $-1$ leave at $61.3^\circ$ and come back to the card as two spots \qty{274}{mm} apart, near its ends. The order 0 goes back into the hole.
:::

The light falls square on, so @eq:grt-equation gives $d\sin\theta_1 = \lambda$. Each spot lies at $\tan\theta_1 = X/L$, so $\sin\theta_1 = X/\sqrt{X^2 + L^2}$. Then
$$ d = \frac{\lambda\sqrt{X^2 + L^2}}{X} . $$ {#eq:grt-pitch}
Reading both spots, and taking half the distance between them, makes the result less sensitive to a small tilt of the disc. Keep your eyes above the plane of the beams. Look only at the spots on the card, never into the pointer or along a beam that leaves the disc.

How well must $X$ and $L$ be known? Take the logarithm of $\sin\theta_1 = X/\sqrt{X^2 + L^2}$ and differentiate. A small change gives
$$ \frac{\delta d}{d} = \frac{\delta\lambda}{\lambda} + \cos^2\theta_1\left(\frac{\delta L}{L} - \frac{\delta X}{X}\right) . $$ {#eq:grt-pitch-error}
At a steep angle $\cos^2\theta_1$ is small. So the errors of the ruler count for little, and the error of the wavelength counts in full.

::: example ex:grt-dvd-pitch (The track spacing of a DVD)
A red pointer labelled \qty{650}{nm} shines through the card onto a DVD at $L = \qty{75}{mm}$, read to \qty{1}{mm}. The two first spots lie \qty{274}{mm} apart, and each spot is read to \qty{1}{mm}. The wavelength of the pointer may differ from its label by up to \qty{10}{nm}. Find the track spacing and its uncertainty, and compare it with the standard.

*Estimate.* The spots lie nearly twice as far from the hole as the card from the disc. So $\tan\theta_1 \approx 2$, $\theta_1 \approx 60^\circ$, and $d \approx \lambda/\sin 60^\circ \approx \qty{750}{nm}$.

*Solution.* Half the distance between the spots is $X = \qty{137}{mm}$. Each spot is read to \qty{1}{mm}, so $X$ is good to about \qty{0.7}{mm}. Take \qty{1}{mm} to allow for the size of the hole. Then $\sqrt{X^2 + L^2} = \qty{156.2}{mm}$, $\sin\theta_1 = 0.8772$ and $\theta_1 = 61.30^\circ$. By @eq:grt-pitch,
$$ d = \frac{\qty{650}{nm}}{0.8772} = \qty{741}{nm} . $$
For the uncertainty, $\cos^2\theta_1 = 0.231$. By @eq:grt-pitch-error the three sources give
$$ \frac{\qty{10}{nm}}{\qty{650}{nm}} = 1.54\,\% , \qquad 0.231 \times \frac{\qty{1}{mm}}{\qty{75}{mm}} = 0.31\,\% , \qquad 0.231 \times \frac{\qty{1}{mm}}{\qty{137}{mm}} = 0.17\,\% . $$
They are independent, so they add in quadrature to 1.58 percent, and $d = \qty{741}{nm} \pm \qty{12}{nm}$.

*Check.* The standard gives $\qty{740}{nm} \pm \qty{30}{nm}$ [@ecma267], and the result agrees with it. The uncertainty comes almost all from the wavelength of the pointer.
:::

A green pointer is better for this measurement. Its light comes from a crystal that doubles the frequency of an infrared laser at \qty{1064}{nm}. So its wavelength is \qty{532}{nm}, and it does not drift like that of a red diode. On the DVD its first spots leave at $46.0^\circ$, and at $L = \qty{75}{mm}$ they lie \qty{155}{mm} apart. A CD in red light gives two orders on each side: the first spots \qty{67}{mm} apart and the second \qty{209}{mm} apart, both on the card. The third order would need $\sin\theta = 1.22$, so it does not exist.

## The colours of a disc

Now light a disc with a white lamp. Each order sends each wavelength into its own direction, so the eye sees one colour from each order in each direction. Let the lamp stand straight above the disc, so that $\theta_\mathrm{i} = 0$, and let the eye look at the angle $\theta$ from the normal. By @eq:grt-equation it sees the wavelength
$$ \lambda = \frac{d\sin\theta}{m} $$
in each order $m$, and the colour it sees is the mixture of these.

A CD has $d = \qty{1.6}{\micro m}$. The first order spreads the colours from \qty{400}{nm} to \qty{700}{nm} over the angles from $14.5^\circ$ to $25.9^\circ$. The second order spreads them from $30.0^\circ$ to $61.0^\circ$. The third starts at $48.6^\circ$ and reaches \qty{533}{nm} at grazing angles. Between $48.6^\circ$ and $61.0^\circ$ the eye sees red or orange of the second order together with violet or blue of the third. So the colours there look washed out. A DVD, with $d = \qty{0.74}{\micro m}$, has only a first order of visible light, from $32.7^\circ$ to $71.1^\circ$. The second order would need $\lambda \le d/2 = \qty{370}{nm}$, in the ultraviolet. So a CD shows several bands of colour as it tilts, and a DVD shows one broad band at steep angles (@fig:grt-disc-colours).

::: figure fig:grt-disc-colours {fig=e3-12-disc-colours width=1}
The wavelength that reaches the eye at the angle $\theta$ from the normal, with a white lamp straight above the disc. (a) A CD, with the orders 1, 2 and 3. The second and the third orders overlap above $48.6^\circ$. (b) A DVD, with the first order only. The strips above the axes show the colour seen in each direction.
:::

So the colours of a disc are the orders of its tracks, sorted by @eq:grt-equation. The dye of a recordable disc gives it a fixed tint, such as blue or gold, that stays the same at every angle. The rainbow on top of the tint moves as the disc tilts, which a dye cannot do.

::: check chk:grt-cd-dvd
1. A CD is lit square on by a green pointer of \qty{532}{nm}. Find the angles of all its orders.
2. Why does the plastic over the data layer not change the angles of the orders that leave a disc?
3. In @ex:grt-dvd-pitch, the card stands \qty{80}{mm} from the DVD instead. How far apart are the first spots now?
4. A lamp stands straight above a DVD. At which angle from the normal does the eye see green light of \qty{530}{nm}?
:::
