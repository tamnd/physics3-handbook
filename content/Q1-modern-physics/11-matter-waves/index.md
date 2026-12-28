---
title: Matter waves
---

::: figure fig:dbw-opening {fig=q1-11-opening width=1 alt="Five square panels in a row, labelled a to e, with the number of electrons under each. Panel a, 10 electrons: 10 black dots scattered with no order. Panel b, 100 electrons: dots still with no clear order. Panel c, 3000 electrons: a dense field of dots in which faint vertical bands begin to show. Panels d and e, 20 000 and 70 000 electrons: the counts drawn as vertical strips of grey, which form five vertical bands, darkest in the middle, with nearly white strips between them. The word simulated stands above the middle panel."}
An interference pattern built up from single electrons, simulated in the style of the experiment of Tonomura and co-workers [@tonomura1989]. The panels hold (a) 10, (b) 100, (c) 3000, (d) 20 000 and (e) 70 000 electrons. In (a) to (c) each dot is the place where one electron hit the detector. In (d) and (e) the counts in narrow strips are drawn as shades of grey. The places are drawn at random from the pattern of two waves that interfere.
:::

In 1989 a group at Hitachi in Tokyo sent electrons through an electron microscope one at a time, about a thousand each second [@tonomura1989]. A detector marked where each one landed. At first the dots fell at random. After twenty minutes they had formed bright and dark stripes, @fig:dbw-opening, the fringes of two waves that overlap. Yet each electron arrived whole, at one point, like a particle.

This chapter asks in what sense an electron is a wave. It also asks what is waving.

In 1924 Louis de Broglie proposed that every particle has a wavelength, the Planck constant divided by its momentum. Three years later two experiments saw it. Electrons that bounced off a crystal of nickel came back strongest at certain angles, as X-rays do. Fast electrons that passed through thin metal foils made rings like those of X-rays through a powder. The single electrons of 1989 then showed that the wave belongs to each electron. It does not come from many electrons that act together.

Section 1 states de Broglie's relation and computes the wavelengths of electrons, of a neutron and of a ball (@sec:dbw-de-broglie). Section 2 rebuilds the experiment of Davisson and Germer and finds the angle of their peak from the rows of atoms on the surface (@sec:dbw-davisson-germer). Section 3 fits the rings of G. P. Thomson and checks that their size follows the wavelength (@sec:dbw-thomson). Section 4 sends electrons through two slits one at a time and states Born's rule for the probability (@sec:dbw-one-at-a-time). Section 5 follows the waves to neutrons, atoms and molecules of C60 (@sec:dbw-neutrons-molecules). Section 6 fits a wave on Bohr's orbits and shows where that picture fails (@sec:dbw-standing-waves). Section 7 explains why electrons see atoms that light cannot (@sec:dbw-microscopes). In the lab of Section 8 a laser pointer measures a hair and a tea strainer (@sec:dbw-diffraction-lab), and Section 9 lists six wrong ideas (@sec:dbw-misconceptions).

## Goals

- State de Broglie's relations $\lambda = h/p$ and $\nu = E/h$, and compute the wavelength of an electron, a neutron and a ball.
- Compute the wavelength of an electron from the voltage that accelerates it, with and without the correction of relativity.
- Find the phase and group velocities of a matter wave, and say which one the particle moves with.
- Describe the apparatus of Davisson and Germer.
- Explain the peak at $\qty{54}{eV}$ from the grating condition of the rows on the surface, and compare the predicted $50.9^\circ$ with the measured $50^\circ$.
- Explain why the beam appears only near certain energies, and estimate how much faster an electron moves inside the metal.
- Fit Thomson's ring diameters against $1/\sqrt{V}$, and find the size of the unit cell of aluminium.
- Describe the build-up of an interference pattern one electron at a time.
- State Born's rule, and add probability amplitudes for two paths.
- Explain why a measurement of the path destroys the pattern.
- Find the Bragg angle of a neutron monochromator, and the wavelength of atoms and molecules from a gas.
- Find the speed of C60 molecules from the side peaks of their pattern.
- Derive Bohr's condition from a wave that fits the orbit, and list where that picture fails.
- Compare the resolution limits of light microscopes and electron microscopes.
- Measure the width of a hair and the pitch of a mesh from their patterns, with the errors added in quadrature.

## Prerequisites

You need from M2 the interference of two sources and of a grating (@sec:itf-two-sources; @sec:itf-many-sources) and the phase and group velocities (@sec:dsp-phase-group). From E3 you need the fringes of Young's slits (@sec:ifr-young). From Chapter 2 you need the momentum of a fast particle and the electronvolt (@sec:fst-energy-momentum; @sec:fst-units). From Chapter 5 you need Bragg's condition for X-rays (@sec:xry-bragg), from Chapter 4 the momentum of a photon (@eq:pho-momentum), and from Chapter 8 Bohr's model of hydrogen (@sec:bhr-bohr-model). The limit of a light microscope comes from E3 (@sec:opi-resolution), and the pattern of one slit from F4 (@sec:ftr-diffraction). The mathematics is the probability density (math3:P1, Chapter 6) and the straight-line fit (math3:P2, Chapter 10).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A photon of green light has a wavelength of about $\qty{500}{nm}$. An electron has the same momentum. Is its wavelength longer, shorter or the same?
2. You double the voltage that accelerates an electron. What happens to its wavelength?
3. Electrons arrive at a screen behind two slits one at a time, many seconds apart. Will a pattern of fringes form?
4. A lamp beside the slits shows which slit each electron passed. What happens to the fringes?
5. Can a light microscope show single atoms if its lenses are perfect? Can an electron microscope?
