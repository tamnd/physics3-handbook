---
title: "Lab: the rings of a glass plate"
---

A plate of window glass is an etalon of low finesse, with two faces that reflect 4 percent each. Light that spreads from a point shows rings in the light that the plate sends back. This lab measures their radii and finds the index of the glass from them. It needs a laser pointer, a short lens and a piece of window glass. The tables of this section show simulated readings, not a measurement, and @fig:fpi-lab-setup shows the set-up.

::: figure fig:fpi-lab-setup {fig=e3-09-lab-setup width=1}
The set-up seen from the side, not to scale. A short lens brings the beam of a laser pointer to a focus in a small hole in a white card. From there the light spreads to a glass plate a distance $L$ from the card. The light reflected by the two faces seems to come from the image of the focus, a distance $L$ behind the plate. It makes dark rings on the card, at the distance $D = 2L$ from this image.
:::

## The model

The plate has the thickness $d$ and the index $n$. Light that meets it at the angle $\theta$ crosses the glass at the smaller angle $\theta'$, with $\sin\theta = n\sin\theta'$. The two faces each send back a beam of about 4 percent, almost equal in strength. The beam from the back face has the extra optical path $2nd\cos\theta'$ of a film, as in @eq:ifr-film-path. The reflection at the front face turns over, and the reflection at the back face does not. So the two beams cancel, and leave a dark ring, where
$$ 2nd\cos\theta' = m\lambda . $$
This is the condition for a peak in @eq:fpi-peaks. The light that is not sent back passes through the plate. So the dark rings of the reflected light lie where the transmitted light has its peaks.

::: derivation der:fpi-plate-rings (The radii of the rings of a plate)
Follow the steps of @der:fpi-rings. At the centre the order is $m_0 = 2nd/\lambda = m_1 + q$, with $m_1$ the largest whole number below $m_0$ and the excess $q$. The $p$-th dark ring has the order $m_1 - (p - 1)$.

The angles are small, so $\theta' \approx \theta/n$ and $\cos\theta' \approx 1 - \theta^2/(2n^2)$. The condition becomes $m_0[1 - \theta_p^2/(2n^2)] = m_1 - (p - 1)$. So $\theta_p^2 = 2n^2(p - 1 + q)/m_0$. With $m_0 = 2nd/\lambda$, the factor $2n^2/m_0$ is $n\lambda/d$. The ring of angle $\theta_p$ falls on the card at the radius $r_p = D\theta_p$, so
$$ r_p^2 = \frac{D^2 n\lambda}{d}\,(p - 1 + q) . $$ {#eq:fpi-plate-rings}
:::

As in @eq:fpi-rings, the squares of the radii grow by equal steps. The step is $S = D^2n\lambda/d$. It contains the ratio $n/d$, so the rings give the index if a caliper gives the thickness:
$$ n = \frac{Sd}{D^2\lambda} . $$ {#eq:fpi-plate-index}
If instead the index is known, the same step gives the thickness.

Take window glass \qty{4.00}{mm} thick with $n = 1.52$, red light of \qty{650}{nm}, and $D = \qty{2.00}{m}$. The step is $S = (\qty{2.00}{m})^2 \times 1.52 \times \qty{650e-9}{m}/\qty{4.00e-3}{m} = \qty{988}{mm^2}$. The eighth ring then has a radius of about \qty{85}{mm}, at the angle $\theta = 0.043$. The cone of light from the focus must be at least this wide, so the lens must be short. These rings come from two beams of the same strength, so they are dark at their centres but wide and soft. The plate has $F = 0.17$, the gentle curve of @fig:fpi-airy.

::: lab lab:fpi-glass-plate (The rings of a glass plate) {kind=home kit=optics}
*Goal.* Measure the radii of the dark rings that a glass plate sends back from a point of laser light. Plot $r_p^2$ against the ring number $p$. Find the index of the glass from the slope, with @eq:fpi-plate-index.

*Kit.* A red laser pointer of class 2, with a power below 1 mW and the wavelength \qty{650}{nm} on its label. A lens of focal length 10 to \qty{20}{mm} from the optics kit, with a clamp or a lump of putty to hold it. A piece of window glass about \qty{15}{cm} square and \qty{4}{mm} thick, with its edges taped. A white card about \qty{30}{cm} square with a hole about \qty{5}{mm} across at its centre. A caliper that reads to \qty{0.01}{mm}, a tape measure, a ruler, a pencil and some books as stands. A dark room.

*Steps.*

1. Stand the card upright on a table. Put the laser behind it, so that its beam passes through the hole.
2. Put the lens in the beam, between the laser and the card. Move it until the beam comes to its narrowest point in the hole. Beyond the hole the light spreads as a cone.
3. Stand the glass upright, $L = \qty{1.00}{m}$ from the card, facing the hole. Turn it until the bright spot that it sends back falls on the hole. Rings centred on the hole appear on the card.
4. Darken the room. Mark the dark rings with the pencil along a line across the hole, on both sides. The first dark ring that goes all the way round is $p = 1$. Mark at least eight rings.
5. Measure each diameter with the ruler, and halve it for the radius. A diameter does not depend on where the hole sits. Repeat along a second line at right angles, and take the mean.
6. Measure $L$ from the card to the front face of the glass with the tape. Then $D = 2L$.
7. Measure the thickness of the glass with the caliper at five places near the spot where the light met it. Take the mean.

::: safety
The laser is a red pointer of class 2, below 1 mW. Never look into the beam, into the hole, or into the spot on the glass. Look only at the card, and keep the beam below the height of the eyes. The glass sends a bright spot back towards the laser and the card. Glass edges cut, so tape them, and hold the plate in a stand of books, not in the hand.
:::
:::

## The analysis

*Simulated readings.* The radii of @tbl:fpi-lab-rings are simulated, not a measurement. They come from @eq:fpi-plate-rings with $n = 1.52$, $d = \qty{4.00}{mm}$, $\lambda = \qty{650}{nm}$, $D = \qty{2.00}{m}$ and $q = 0.37$. Errors of about \qty{0.6}{mm} were added, and the radii rounded to whole millimetres. Make your own run and use your own numbers.

| $p$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_p$ (mm) | 19 | 37 | 49 | 59 | 66 | 73 | 80 | 85 |
| $r_p^2$ (mm²) | 361 | 1369 | 2401 | 3481 | 4356 | 5329 | 6400 | 7225 |

: Simulated radii of the dark rings of a glass plate \qty{4.00}{mm} thick, seen on a card at $D = \qty{2.00}{m}$ from the image of the focus. {#tbl:fpi-lab-rings}

The radii grow more slowly as $p$ grows, but their squares grow by nearly equal steps of about \qty{1000}{mm^2}. A straight line fitted to the eight points has the slope $S = \qty{986}{mm^2}$, with an error of \qty{11}{mm^2} (@fig:fpi-lab-rings (b)). The caliper gave $d = \qty{4.00}{mm}$, so @eq:fpi-plate-index gives
$$ n = \frac{\qty{986e-6}{m^2} \times \qty{4.00e-3}{m}}{(\qty{2.00}{m})^2 \times \qty{650e-9}{m}} = 1.52 , $$
the index of common soda-lime glass. The line meets $p = 1$ at \qty{413}{mm^2}, so the excess is $q = 413/986 = 0.42$. This differs from the 0.37 put into the simulation, since a small error in the slope moves the line a lot at $p = 1$.

::: figure fig:fpi-lab-rings {fig=e3-09-lab-rings width=1}
The rings of the glass plate, from the simulated readings of @tbl:fpi-lab-rings, not a measurement. (a) The dark rings on the card, computed from the model with the same numbers. (b) The square of the radius against the ring number $p$, with the fitted line of slope \qty{986}{mm^2}.
:::

*Uncertainty.* The fit gives the slope to 1.1 percent. The label of the pointer gives \qty{650}{nm}, but the true wavelength may differ by about \qty{5}{nm}, which is 0.8 percent. An error of \qty{1}{cm} in $L$ is 0.5 percent of $L$ and 1 percent of $D^2$. The caliper adds 0.25 percent. Together these give $n = 1.52 \pm 0.03$. A plate whose thickness varies across the spot makes the rings oval, and the second line of step 5 shows this.

*Going further.* Repeat with a microscope slide, about \qty{1}{mm} thick. At the same distance the step grows four times, so the rings are wider and fewer. The slide is only \qty{25}{mm} wide, so stand it closer to the card (@exr:fpi-lab-slide). Slide the window glass slowly sideways in its own plane, and watch the centre. Where the glass is thicker or thinner, rings grow out of the centre or shrink into it (@exr:fpi-lab-wedge).
