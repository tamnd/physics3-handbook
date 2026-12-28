---
title: One electron at a time
---

A crystal sends a beam of many electrons into a few directions. That fact does not say what one electron does. Perhaps the wave belongs to the crowd, as a wave on water belongs to many molecules. The experiments of this section sent electrons through two openings and recorded them one by one. The answer they gave is the basis of quantum mechanics.

## Two slits for electrons

Young's experiment with light needs two slits and a screen far away (@sec:ifr-young). For electrons of tens of kilovolts the wavelength is a few picometres. The slits must then be narrow and close, and the fringes must be magnified. In 1961 Claus Jönsson in Tübingen cut up to five slits into a thin metal film [@jonsson1961]. They were well under a micrometre wide and about a micrometre apart. Fast electrons passed them, many at once, and he photographed fringes like those of Young.

A second way to split the wave is the electron biprism. A fine wire, about a micrometre thick, is stretched between two earthed plates and held at a small positive voltage. Electrons that pass on one side of the wire are bent a little towards it, and so are those on the other side. Behind the wire the two parts overlap as if they came from two sources, @fig:dbw-biprism. It plays the part of the Fresnel biprism in optics.

::: figure fig:dbw-biprism {fig=q1-11-biprism width=1 alt="A schematic, not to scale, seen from above. A source at the left sends electron paths to the right. A small dot in the middle of the beam, labelled wire, has two horizontal lines above and below it labelled earthed plates. Paths above the wire bend down and paths below bend up, so that they cross in a shaded region on the right. Dashed lines traced back from the bent paths meet at two points above and below the source, labelled virtual sources. At the right, a screen shows short dark fringes in the shaded region."}
An electron biprism, not to scale. The charged wire bends the two halves of the wave towards each other. Behind it they overlap as if they came from two virtual sources, and fringes form where they overlap.
:::

## The pattern built from dots

In 1976 Pier Giorgio Merli, Gian Franco Missiroli and Giulio Pozzi put a biprism into an electron microscope [@merli1976]. A detector joined to a television camera showed each electron as a flash on a monitor. At a low current the flashes came one by one, at random places, and the fringes grew as the flashes piled up.

::: experiment xp:dbw-tonomura (The build-up of Tonomura and co-workers, 1989)
Akira Tonomura and co-workers at Hitachi sent electrons of $\qty{50}{kV}$ from a field-emission tip through a biprism [@tonomura1989]. The fringes, $\qty{700}{nm}$ apart, were magnified 2000 times onto a detector that counts single electrons with an efficiency near 100 percent. About 1000 electrons per second arrived, and the source was $\qty{1.5}{m}$ from the detector. The images after 10, 100, 3000, 20 000 and 70 000 electrons show single dots at random places, and then fringes. The full pattern took 20 minutes.
:::

@fig:dbw-opening at the start of the chapter shows the same build-up in a simulation. At first the dots look scattered at random. After some thousands, they bunch into stripes, and after 70 000 the stripes are the fringes of a two-slit pattern.

::: example ex:dbw-electron-gap (How far apart are the electrons?)
In Tonomura's experiment, 1000 electrons of $\qty{50}{keV}$ arrive each second. How far apart are they on the way?

From @eq:fst-energy, $\gamma = 1 + K/(m_\mathrm{e}c^2) = 1 + 50/511.0 = 1.0978$. Then $v/c = \sqrt{1 - 1/\gamma^2} = 0.4127$, so $v = \qty{1.237e8}{m/s}$. One electron leaves each millisecond, so neighbours are $v \times \qty{1}{ms} = \qty{124}{km}$ apart on average. The apparatus is $\qty{1.5}{m}$ long. Almost always, one electron is in it, or none.
:::

So the fringes do not come from electrons that meet on the way. Each electron passes the biprism with no other electron near it and lands at one point, and yet many single landings make the fringes. Bach and co-workers repeated the test in 2013 with a real double slit and a mask that could close either slit [@bach2013]. Their electrons of $\qty{600}{eV}$ arrived at about one per second. With both slits open the dots built the two-slit fringes; with one slit closed they built the broad pattern of a single slit.

## Born's rule

In 1926 Max Born proposed how to read the wave [@born1926]. The wave does not carry the electron spread out like a cloud of charge, and the electron is never found in pieces. The wave gives the chance of where the electron is found.

The wave of a particle is a complex number $\psi(x, y, z)$ at each point, the **probability amplitude**. The **Born rule** turns it into a probability.

::: law law:dbw-born-rule (Born's rule) {evidence=xp:dbw-tonomura lean="none: a postulate of quantum mechanics, tested by counting; Q2 states it for a general state"}
The probability of finding the particle in a small volume $\mathrm{d}V$ around a point is
$$
\mathrm{d}P = |\psi|^2\,\mathrm{d}V,
$$ {#eq:dbw-born}
where $\psi$ is the probability amplitude at that point. The amplitude is normalized so that the probabilities over all space add up to 1.
:::

On a screen, @eq:dbw-born says that the number of dots in a strip is proportional to $|\psi|^2$ there, once there are many dots. One dot shows only where one electron landed. This is how probability density works in general. A single draw gives one value, and the histogram of many draws follows the density (math3:P1, Chapter 6).

## Amplitudes add

Behind two slits the amplitude is a sum. Let $\psi_1$ be the amplitude at a point of the screen with only slit 1 open, and $\psi_2$ with only slit 2 open. With both open, $\psi = \psi_1 + \psi_2$, and
$$
|\psi_1 + \psi_2|^2 = |\psi_1|^2 + |\psi_2|^2 + 2\,\mathrm{Re}\,(\psi_1^*\psi_2).
$$ {#eq:dbw-two-slit}
The last term is the interference term. Where the two waves arrive in step it is positive, and where they arrive half a wavelength apart it is negative. So the density with both slits open is not the sum of the two densities with one slit open, @fig:dbw-two-slit. At the dark fringes, opening the second slit lowers the number of electrons that arrive.

::: figure fig:dbw-two-slit {fig=q1-11-two-slit width=1 interactive=electron-buildup alt="Three panels of the probability density against the position on the screen, with the same axes. Panel a, one slit at a time: two broad humps, one for each slit, side by side and overlapping, drawn as dashed curves. Panel b, both slits: a curve with many narrow peaks under a broad envelope, falling nearly to zero between the peaks near the middle. Panel c, both slits with a which-path detector: one smooth broad curve, the sum of the two humps of panel a, with no fringes."}
The density of electrons on the screen behind two slits. (a) With one slit open at a time: $|\psi_1|^2$ and $|\psi_2|^2$. (b) With both open: $|\psi_1 + \psi_2|^2$, with fringes $\lambda L/d$ apart. (c) With a detector that records which slit each electron passes: $|\psi_1|^2 + |\psi_2|^2$, with no fringes.
:::

The fringes are those of light, with the de Broglie wavelength in place of the wavelength of light. Far from the slits the bright fringes are $\lambda L/d$ apart (@eq:ifr-spacing). Here $d$ is the distance between the slits and $L$ the distance to the screen.

::: example ex:dbw-bach (The fringes of Bach and co-workers)
Electrons of $\qty{600}{eV}$ pass two slits $\qty{272}{nm}$ apart [@bach2013]. What is the angle between neighbouring bright fringes?

By @eq:dbw-electron-wavelength, $\lambda = \qty{1.2264}{nm}/\sqrt{600} = \qty{50.07}{pm}$; the correction of relativity changes it by 0.03 percent. The angle between fringes is
$$
\frac{\lambda}{d} = \frac{\qty{50.07e-12}{m}}{\qty{272e-9}{m}} = \qty{1.84e-4}{rad},
$$
or $\qty{0.18}{mm}$ on a screen $\qty{1}{m}$ away. That is why the pattern had to be magnified before it was recorded.
:::

## Which path?

Suppose a detector beside the slits records which slit each electron passes, without stopping it. Then each electron has a known path, and its amplitude is $\psi_1$ or $\psi_2$, not their sum. The density on the screen becomes $|\psi_1|^2 + |\psi_2|^2$, and the fringes vanish, @fig:dbw-two-slit (c). Feynman discussed this with light scattered off the electron near the slits [@feynman1965]. Light that can tell the slits apart must have a wavelength shorter than $d$. Its photons then carry a momentum larger than $h/d$ and kick the electron enough to wash out the fringes.

The two descriptions answer two questions. An electron is detected as a particle, at one point, with its whole charge. Where it is likely to be detected follows a wave, with interference. The name for this double nature is **wave-particle duality**. It does not mean that the electron is sometimes a ball and sometimes a wave. It means that the wave gives the probabilities of the places where the particle is found.

::: check chk:dbw-one-at-a-time
1. What does one dot on Tonomura's detector tell you, and what does it not tell you?
2. At a point where $\psi_1 = -\psi_2$, how many electrons arrive with both slits open?
3. Why could the pattern of 70 000 electrons not come from electrons that push each other on the way?
:::
