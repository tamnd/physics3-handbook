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
