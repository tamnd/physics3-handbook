---
title: Exercises
---

## Two beams

::: exercise exr:ifr-visibility {level=1 kind=computation}
Two beams from one source meet with $I_2 = I_1/9$. (a) Find the visibility of their fringes and the ratio $I_\mathrm{max}/I_\mathrm{min}$. (b) Which ratio $I_2/I_1$ gives fringes with $\mathcal{V} = 0.5$?
:::

::: exercise exr:ifr-max-visibility {level=2 kind=derivation}
(a) Show from @eq:ifr-visibility that $\mathcal{V} \le 1$ for any two beams, with $\mathcal{V} = 1$ only if $I_1 = I_2$. (b) Show that the mean of @eq:ifr-two-beam over one full turn of $\delta$ is $I_1 + I_2$. Explain why this means that a dark fringe destroys no light.
:::

::: exercise exr:ifr-crossed {level=2 kind=derivation}
The fields of two beams of one frequency lie along two lines at the angle $\psi$ to each other. (a) The irradiance is proportional to the mean of $\lvert\mathbf{E}_1 + \mathbf{E}_2\rvert^2$. Show that $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\psi\cos\delta$. (b) Show that crossed fields, with $\psi = 90^\circ$, give no fringes. (c) Find the visibility for two equal beams with $\psi = 60^\circ$.
:::

::: exercise exr:ifr-coherence {level=2 kind=computation}
(a) A filter passes the light of a lamp from 545 to \qty{555}{nm}. Use @eq:ifr-coherence-length to find the coherence length. (b) About how many fringes of Young's slits can you see in this light, and how many in white light? (c) Suppose that a laser of \qty{632.8}{nm} has a spread of wavelengths of only \qty{0.002}{nm}. Find its coherence length.
:::

## Slits and mirrors

::: exercise exr:ifr-young-measure {level=1 kind=computation}
A student shines a laser pointer on two slits \qty{0.70}{mm} apart. On a wall \qty{3.00}{m} away she marks the centres of 11 bright fringes in a row. The first and the last marks are \qty{27.0}{mm} apart. Find the wavelength of the laser.
:::

::: exercise exr:ifr-young-shift {level=2 kind=context}
Take the slits and the laser of @ex:ifr-young-slits. (a) The whole apparatus is put into water with $n = 1.333$. Find the new spacing of the fringes, and explain the change. (b) Back in air, a glass sheet \qty{10}{\micro m} thick with $n = 1.52$ covers one slit. Find by how many fringes the pattern moves, and in which direction. Is the light still coherent enough? Use the coherence length of a laser from @sec:ifr-two-beams.
:::

::: exercise exr:ifr-cliff {level=3 kind=context}
A radio telescope stands on a cliff $h = \qty{80}{m}$ above a calm sea (@fig:ifr-exr-cliff). It receives waves of $\lambda = \qty{1.50}{m}$ from a source that rises above the horizon. Each wave reaches the dish directly and also by a reflection from the sea, where $r = -1$ near grazing incidence. (a) Show that the path difference is $2h\sin\theta$ for a far source at the elevation $\theta$. (b) Find the signal at the horizon, and the elevation of the first maximum. (c) Find the change of elevation from one maximum to the next. Compare the cliff with Lloyd's mirror.

::: figure fig:ifr-exr-cliff {fig=e3-07-exr-cliff width=0.75}
A radio dish on a cliff of height $h$ above the sea. The waves from a far source at the elevation $\theta$ reach it directly and after a reflection from the sea.
:::
:::

## Thin films

::: exercise exr:ifr-soap-400 {level=1 kind=computation}
A soap film with $n = 1.333$ is \qty{400}{nm} thick, and white light falls on it along the normal. (a) Which visible wavelengths does it reflect most strongly? (b) Which visible wavelength does it not reflect at all? (c) Say what colour the film looks, and compare it with @ex:ifr-soap-300.
:::

::: exercise exr:ifr-oil {level=2 kind=computation}
A layer of oil with $n = 1.47$ lies on water. Seen along the normal, a spot of the layer reflects 630 and \qty{450}{nm} strongly, and no wavelength between them. (a) Find the thickness of the layer at the spot. (b) You now look at the same spot at $30^\circ$ from the normal. Find the two strongly reflected wavelengths, and say how the colours change as you tilt your head.
:::

::: exercise exr:ifr-hair {level=2 kind=computation}
Two microscope slides \qty{75.0}{mm} long touch at one end, and a hair lies between them at the other end (@fig:ifr-exr-hair). In the yellow light of a sodium lamp, \qty{589}{nm}, you count 41 dark fringes along the slides. The first and the last are \qty{10.0}{mm} apart. (a) Find the angle of the wedge. (b) Find the thickness of the hair. (c) How does the pattern change if water fills the wedge?

::: figure fig:ifr-exr-hair {fig=e3-07-exr-hair width=0.75}
A wedge of air between two microscope slides, held apart by a hair at one end. Seen from above in sodium light, the wedge shows straight dark fringes.
:::
:::

::: exercise exr:ifr-newton-water {level=2 kind=context}
In his tenth observation Newton let water creep in between his glasses. He found that the diameters of the rings fell in the ratio of about seven to eight [@newton1704]. The thickness of the gap at each ring fell in the ratio of about three to four. (a) Show that a liquid of index $n$ in the gap gives dark rings at $r_m = \sqrt{m\lambda R/n}$. (b) Find the two ratios for water with $n = 1.333$, and compare them with Newton's. (c) Find the radius of the tenth dark ring of @ex:ifr-newton with water in the gap.
:::

::: exercise exr:ifr-coating-design {level=3 kind=derivation}
A layer of index $n_\mathrm{c}$ lies on glass of index $n_\mathrm{g}$. With all the bounces inside the layer, the reflected field at normal incidence is $r = (r_1 + r_2e^{-iD})/(1 + r_1r_2e^{-iD})$, where $D = 4\pi n_\mathrm{c}d/\lambda$. (a) Show that a quarter-wave layer gives @eq:ifr-coating-r. (b) Keep only the two beams of @fig:ifr-film-rays (c), so that $r \approx r_1 - r_2$ for a quarter-wave layer. Find $R$ for MgF₂ on N-BK7 at \qty{550}{nm}, and compare it with @ex:ifr-coating. (c) Which glass would a single layer of MgF₂ suit best?
:::

## The Michelson interferometer

::: exercise exr:ifr-michelson-count {level=1 kind=computation}
(a) A Michelson is lit by a green laser of \qty{532}{nm}. Find how far M2 moves while 250 fringes pass the centre. (b) With another laser, a move of \qty{50.0}{\micro m} makes 158 fringes pass. Find the wavelength of this laser.
:::

::: exercise exr:ifr-gas-cell {level=2 kind=computation}
A glass cell \qty{5.00}{cm} long, with flat windows, sits in one arm of a Michelson lit at \qty{632.8}{nm} (@fig:ifr-exr-gas-cell). The cell is full of air at first. As a pump slowly empties it, 43 fringes pass the centre. (a) Explain why the optical path of the arm changes by $2(n - 1)L$, where $L$ is the length of the cell. (b) Find the index $n$ of the air. (c) How many fringes would pass in the yellow light of sodium, \qty{589}{nm}? Take the same index.

::: figure fig:ifr-exr-gas-cell {fig=e3-07-exr-gas-cell width=0.75}
A Michelson with a glass cell of length $L$ in the arm of M2. A pump empties the cell while a light sensor counts the fringes at the centre.
:::
:::

::: exercise exr:ifr-tilt {level=2 kind=derivation}
A Michelson is lit by light of \qty{632.8}{nm}, and its arms are equal. But M1 is tilted by the small angle $\varepsilon$ from the position parallel to M2′ (@fig:ifr-exr-tilt). (a) Show that the screen shows straight fringes, which lie $\lambda/(2\varepsilon)$ apart at the mirror. (b) The fringes at the mirror are \qty{2.0}{mm} apart. Find $\varepsilon$. (c) Describe what the fringes do when M2 moves by $\lambda/2$.

::: figure fig:ifr-exr-tilt {fig=e3-07-exr-tilt width=0.75}
The mirror M1 tilted by the angle $\varepsilon$ to the image M2′, not to scale. The two mirrors form a wedge of air, and the screen shows straight fringes.
:::
:::

::: exercise exr:ifr-compensator {level=2 kind=computation}
A cover slip of glass \qty{0.150}{mm} thick, with $n = 1.52$, is put into one arm of a Michelson along the normal (@fig:ifr-exr-compensator). The light is a laser of \qty{632.8}{nm}. (a) Find the extra optical path that the slip adds, and the number of fringes that this is. (b) The white-light fringes have vanished. Find how far, and in which direction, M2 must move to bring them back. Take the index to be the same for all colours. (c) In fact the index of glass changes with colour. Explain why a second slip in the other arm gives better white-light fringes than the move of M2.

::: figure fig:ifr-exr-compensator {fig=e3-07-exr-compensator width=0.75}
A cover slip of thickness $t$ and index $n$ in the arm of M1. The light crosses it twice, once on the way out and once on the way back.
:::
:::

::: exercise exr:ifr-ligo {level=3 kind=context}
Each arm of LIGO is $L = \qty{4.0}{km}$ long, and its laser has the wavelength \qty{1064}{nm} (@fig:ifr-exr-ligo). A gravitational wave of strain $h = 1.0 \times 10^{-21}$ lengthens one arm by $hL/2$ and shortens the other by $hL/2$. (a) Find the change $\Delta L$ of the difference of the arms. Then find the change of the phase difference $\delta$ in a plain Michelson with these arms. (b) In LIGO the light makes about 300 round trips in each arm before it returns to the beam splitter. Find the change of $\delta$ now. (c) Two equal beams give $I = 2I_1(1 + \cos\delta)$. Suppose that the detector sits halfway between bright and dark, at $\delta = \pi/2$. Find the relative change $\Delta I/I$ of the irradiance that the wave makes.

::: figure fig:ifr-exr-ligo {fig=e3-07-exr-ligo width=0.75}
A detector of gravitational waves, seen from above, not to scale. Two arms of length $L$ at a right angle, with a mirror at each end. A passing wave stretches one arm and squeezes the other.
:::
:::

## Michelson and Morley

::: exercise exr:ifr-mm-modern {level=1 kind=computation}
An interferometer has arms folded to $L = \qty{30}{m}$ and is lit by a laser of \qty{633}{nm}. (a) Find the shift of @eq:ifr-mm-shift for $v = \qty{30}{km/s}$. (b) A light sensor can read a swing of the fringes with the amplitude 0.001 fringe. Find the speed through the ether that gives this amplitude.
:::

::: exercise exr:ifr-mm-times {level=2 kind=derivation}
(a) In the frame of the ether, the mirror of the arm across the motion moves on. So the light runs along a slant line to the mirror and back. Use the theorem of Pythagoras to find $t_\perp$ of @der:ifr-mm-times. (b) Show that the exact path difference is $c(t_\parallel - t_\perp) = L\beta^2(1 + \tfrac54\beta^2 + \ldots)$. Find by how much it differs from $L\beta^2$ for $L = \qty{11}{m}$ and $\beta = 10^{-4}$. (c) Suppose that the arm along the motion shrinks by the factor $\sqrt{1 - \beta^2}$. Show that the two times are then equal.
:::

::: exercise exr:ifr-mm-speed {level=2 kind=computation}
Use the means of @tbl:ifr-mm-fits. (a) Take $A + 2\sigma$ as the largest amplitude that the noon readings allow, where $\sigma$ is the error of $A$. Find the largest speed through the ether that this allows, for an expected amplitude of 0.20 fringe at \qty{29.8}{km/s}. (b) Do the same for the evening readings. (c) Michelson and Morley wrote that the shift was less than a twentieth of 0.4 fringe, and probably less than a fortieth. Show that these give speeds of about a fourth and a sixth of the orbital speed.
:::

## The lab

::: exercise exr:ifr-lab-metals {level=2 kind=computation}
Use the lab of @sec:ifr-michelson-lab, with $\lambda = \qty{652}{nm}$ and a rod of length $L = \qty{100}{mm}$. (a) A steel rod with $\alpha = \qty{12e-6}{K^{-1}}$ cools from 60 to \qty{25}{°C}. Find the number of fringes that pass. (b) A copper rod gives 127 fringes as it cools by \qty{25}{K}. Find $\alpha$ for copper.
:::

::: exercise exr:ifr-lab-air {level=2 kind=context}
The index of air follows from @exr:ifr-gas-cell: $n - 1 = 2.72 \times 10^{-4}$ at \qty{20}{°C}. At a steady pressure, $n - 1$ is proportional to the density of the air, and so to $1/T$. (a) Show that $n$ falls by about $0.93 \times 10^{-6}$ for each kelvin near room temperature. (b) In the lab, the warm rod heats \qty{10}{cm} of air in the arm by \qty{5}{K}. Find how many fringes this moves, with $\lambda = \qty{652}{nm}$. (c) Compare this with the 7 fringes for each kelvin of the rod, and say whether the warm air matters.
:::
