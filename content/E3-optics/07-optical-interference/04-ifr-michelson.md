---
title: The Michelson interferometer
---

A film splits a wave into two beams, but both beams stay inside the film, and nobody can move one of its faces. To measure a length with light, we need the two beams far apart, so that one of them can be made longer at will. Albert Michelson built such an instrument in 1881 [@michelson1887]. A half-silvered mirror sends the two beams along two arms at a right angle, and two mirrors send them back. This section finds the fringes that the two beams make, and shows how a count of fringes measures a length.

## Two arms

Light from the source S meets the beam splitter BS at $45^\circ$ (@fig:ifr-michelson (a)). BS is a glass plate with a thin layer of metal on one face. The layer reflects about half of the amplitude and passes the rest, so BS splits the wave by amplitude division, as a film does. One beam goes to the mirror M1 and back, the other to the mirror M2 and back. At BS each returning beam splits again, and half of each goes on to the screen, where the two beams meet. This instrument is the **Michelson interferometer**.

::: figure fig:ifr-michelson {fig=e3-07-michelson width=1}
The Michelson interferometer, seen from above, not to scale. (a) The beam splitter BS sends half of the light from S to the mirror M1 and half to the mirror M2. The compensator C is a plate of the same glass as BS. The screen receives the two returning beams. (b) Seen from the screen, M2 lies at its image M2′ in BS. The two beams reflect as if from M1 and M2′, which form a film of air of thickness $d$.
:::

The beam to M1 crosses the glass of BS three times, and the beam to M2 only once. So a second plate C of the same glass and thickness, the compensator, sits in the arm of M2 without any metal layer. With it, both beams pass through the same glass, and only the lengths of the arms differ. For light of one colour the plate is not needed, since a fixed extra path moves all the fringes alike. For white light it matters, as the end of this section shows.

The beam splitter is a mirror, so the screen sees M2 at its image M2′ (@fig:ifr-michelson (b)). The two beams then behave as if they reflected from M1 and from M2′, one behind the other. Let $d$ be the distance between M1 and M2′. The two mirrors act like the two faces of a film of air of thickness $d$. This film has no glass, and a screw sets its thickness. A ray at the angle $\theta$ to the axis of the arms sees the extra path of a film of index 1 (@eq:ifr-film-path):
$$ \Delta L_\mathrm{opt} = 2d\cos\theta . $$ {#eq:ifr-michelson-path}

The two beams meet BS in different ways, and its reflections can add a fixed phase. This phase moves the whole pattern but does not change the spacing of the fringes, so we leave it out here.

## Circular fringes

Light from a broad source, or from a laser spread out by a short lens, reaches the screen at many angles. Each angle $\theta$ has the path difference $2d\cos\theta$, so all rays at one angle to the axis make the same fringe. The bright places form rings round the axis, where
$$ 2d\cos\theta = m\lambda , \qquad m = 0, 1, 2, \ldots $$ {#eq:ifr-rings}
These are fringes of equal inclination, with the highest order $m$ at the centre, where $\cos\theta = 1$ (@fig:ifr-rings).

::: figure fig:ifr-rings {fig=e3-07-rings width=1}
Circular fringes of light of \qty{632.8}{nm}, computed from @eq:ifr-michelson-path and @eq:ifr-two-beam for two equal beams. (a) The rings on the screen for $d = \qty{0.10}{mm}$ and (b) for $d = \qty{0.05}{mm}$, over the same field of view. With the smaller distance the rings are fewer and wider. (c) The irradiance from the centre out in (a) and (b), against the angle $\theta$.
:::

How large are the rings? Let the centre be bright, with the order $m_0 = 2d/\lambda$. The $p$-th bright ring from the centre has the order $m_0 - p$. For small angles $\cos\theta \approx 1 - \theta^2/2$, and @eq:ifr-rings gives $d\theta^2 = p\lambda$, so the ring lies at the angle
$$ \theta_p = \sqrt{\frac{p\lambda}{d}} , \qquad p = 1, 2, 3, \ldots $$ {#eq:ifr-ring-angle}
Take $d$ close to \qty{0.10}{mm}, with a bright centre, in red light of \qty{632.8}{nm}. The first ring then lies at $\theta_1 = 0.080$ rad, or $4.6^\circ$. The rings crowd together farther out, like Newton's rings. As $d$ shrinks, they grow wider and fewer. At $d = 0$ the whole field has one shade, because every ray then has the same path in both arms.

## The count of fringes

Let M2′ lie behind M1, as seen from the screen in @fig:ifr-michelson (b). Now move M2 away from BS by the small distance $x$. The film between M1 and M2′ grows thicker by $x$, and the path of that beam grows by $2x$, once out and once back. At the centre of the rings, each step of one wavelength in the path brings the next order to the middle. So the centre goes from bright to dark and back to bright once for each move of $\lambda/2$. A ring grows out of the centre each time the film grows thicker, and a ring sinks into the centre each time it grows thinner. If $N$ fringes pass the centre, the mirror has moved
$$ x = N\,\frac{\lambda}{2} . $$ {#eq:ifr-count}
A count of fringes thus measures a length in half wavelengths (@fig:ifr-count). It also works the other way: a known move of the mirror and a count give the wavelength.

::: figure fig:ifr-count {fig=e3-07-count width=1 interactive=ifr-michelson}
The count of fringes, for light of \qty{632.8}{nm}. (a) The rings when M2 has moved by 0, $\lambda/8$, $\lambda/4$ and $3\lambda/8$. The bright centre opens out into a new ring, and the centre turns dark. (b) The irradiance at the centre against the move $x$ of M2 from 0 to \qty{2}{\micro m}. Each peak is \qty{316.4}{nm} from the next. In the moving figure, drag the mirror and watch the rings run. The counter gives the move in half wavelengths.
:::

::: example ex:ifr-michelson-count (A move of 10 µm)
A Michelson interferometer is lit by a helium-neon laser of \qty{632.8}{nm}. How many fringes pass the centre when M2 moves by \qty{10.0}{\micro m}? And how well does a count fix the move?

*Estimate.* Half a wavelength is about \qty{0.3}{\micro m}, and \qty{10}{\micro m} holds about 30 such steps.

*Solution.* @eq:ifr-count gives
$$ N = \frac{2x}{\lambda} = \frac{2 \times \qty{10.0e-6}{m}}{\qty{632.8e-9}{m}} = 31.6 . $$
So 31 whole fringes pass the centre, and the centre ends 0.6 of the way to the next one. If we count only whole fringes, each count fixes the move to within half a fringe, or \qty{0.16}{\micro m}.

*Check.* The move is a fiftieth of the width of a hair, and the count is small enough to make by eye. A move of \qty{1}{mm} gives 3161 fringes, so long moves need a light sensor and a counter.
:::

The count gives whole half wavelengths, but the instrument can do far better. A light sensor at the centre reads the irradiance between bright and dark, and by @eq:ifr-two-beam this gives the phase $\delta$ within the fringe. A reading of the phase to a hundredth of a fringe fixes the move to \qty{3}{nm}, a few tens of atoms. Machine tools and the stages that make computer chips measure their moves in this way.

The largest Michelson interferometers are the detectors of gravitational waves. Each arm of LIGO is \qty{4}{km} long, and light runs up and down each arm many times, as Chapter 9 explains. In 2015 a wave from two merging black holes stretched one arm and squeezed the other [@abbott2016]. The difference of the two arms changed by about one part in $10^{21}$ of their length. This is \qty{4e-18}{m}, less than a hundredth of the width of a proton. The detector works on the principle of @fig:ifr-michelson, with mirrors that hang from fine fibres.

## White-light fringes

How does one find the place where the two arms are equal? Light of one colour gives the same rings for any $d$ within its coherence length, so it cannot tell. White light can. Its coherence length is only about a micrometre (@sec:ifr-two-beams), so it makes fringes only where $d$ is within about a micrometre of zero. There the fringes are coloured, with one dark or bright fringe in the middle where the paths are equal for every colour.

Here the compensator matters. Glass has a different index for each colour, so a path through glass is a different optical path for each colour. Without C the two arms would be equal for only one colour at a time, and the white-light fringes would smear out. With C, both beams cross the same glass, and one setting of M2 makes the paths equal for all colours.

Michelson and Morley set up their apparatus in this way in 1887 [@michelson1887]. They first found the fringes in the yellow light of sodium. Then they moved one mirror with a fine screw until the coloured fringes of white light appeared. Michelson later used the same method to measure the standard metre in wavelengths. In 1892 and 1893 he found that it holds $1\,553\,163.5$ wavelengths of the red light of cadmium, in air at \qty{15}{°C} [@michelson1903].

::: check chk:ifr-michelson
1. In a Michelson lit by light of \qty{589}{nm}, 200 fringes pass the centre as M2 moves. How far did M2 move?
2. Find the angle of the first ring from the bright centre for $d = \qty{0.20}{mm}$ and $\lambda = \qty{632.8}{nm}$.
3. As you turn the screw, the rings sink into the centre. Is the film between M1 and M2′ growing thicker or thinner?
4. Why does a Michelson that works with a laser need a compensator plate before it can show white-light fringes?
:::
