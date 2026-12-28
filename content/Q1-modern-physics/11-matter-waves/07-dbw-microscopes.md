---
title: Electron microscopes
---

A microscope that uses light cannot show detail much finer than half the wavelength of the light. Electrons of a few hundred kilovolts have wavelengths more than $10^5$ times shorter. This section shows how magnetic lenses form images with them, what limits the detail, and how frozen proteins are now seen atom by atom.

## The limit of light

In 1873 Ernst Abbe showed that the finest detail an objective can show depends only on the wavelength and on the cone of light that the objective accepts [@abbe1873]. E3 gives the limit in the form of Rayleigh (@sec:opi-resolution). Two points that shine independently are seen apart when they are at least
$$
d_\mathrm{min} = \frac{0.61\,\lambda}{\mathrm{NA}}
$$
apart (@eq:opi-microscope-limit). Here $\mathrm{NA} = n\sin\alpha$ is the numerical aperture, with $\alpha$ the half-angle of the cone and $n$ the refractive index in front of the objective (@eq:opi-na). The rule holds for an objective free of aberrations. Its factor 0.61 comes from the Rayleigh criterion, which says when two blurred spots count as apart.

For green light, $\lambda = \qty{550}{nm}$, and the best oil objective, $\mathrm{NA} = 1.4$, the limit is $d_\mathrm{min} = \qty{0.24}{\micro m}$. A virus is about $\qty{0.1}{\micro m}$ across, a protein a few nanometres, and atoms in a crystal are 0.1 to $\qty{0.3}{nm}$ apart. More magnification only enlarges the blur. A finer limit needs a shorter wavelength. Ultraviolet light gains a factor of two, and X-rays have no good lenses.

## Lenses for electrons

A magnetic field bends a moving electron. A short coil wrapped in iron, with a narrow gap on the inside, makes a field that turns the paths of electrons towards the axis. It focuses a beam as a glass lens focuses light, and its focal length changes with the current in the coil. In 1932 Max Knoll and Ernst Ruska in Berlin described the first microscope built from such lenses [@knoll1932]. This was the first **electron microscope**. Ruska received a share of the Nobel Prize in Physics of 1986 for it.

In a transmission microscope the beam passes through the specimen, @fig:dbw-tem. A gun at the top accelerates electrons through 100 to $\qty{300}{kV}$. A condenser lens makes the beam fall parallel on the specimen. The objective lens forms the first enlarged image, and a projector lens enlarges it again onto a screen or a camera. Electrons are stopped by air, so the whole column is kept in vacuum. They are also stopped by thick matter, so the specimen must be thinner than about $\qty{100}{nm}$.

::: figure fig:dbw-tem {fig=q1-11-tem width=0.9 alt="A schematic, not to scale, of a vertical column. At the top, a box labelled electron gun. Below it, three pairs of small boxes on both sides of the column are labelled condenser lens, objective lens and projector lens. Rays from the gun spread, are made parallel by the condenser lens and pass a thin horizontal line labelled specimen. The objective lens brings them to a crossing, and they spread again through the projector lens onto a wide horizontal bar at the bottom labelled screen or camera. Two dashed lines from the middle of the specimen go to the edges of the objective lens. One of them makes an angle labelled alpha with a short dashed vertical line below the specimen."}
A transmission electron microscope, not to scale. Each magnetic lens is drawn as the cross-section of its coil. The objective accepts the electrons from one point of the specimen within the half-angle $\alpha$.
:::

At $\qty{300}{kV}$ the wavelength is $\qty{1.969}{pm}$, with the correction of relativity (@ex:dbw-300kv). @fig:dbw-tem-wavelength shows how the wavelength falls with the voltage. Without the correction, the simple rule $\lambda \propto 1/\sqrt{V}$ is 5 percent too long at $\qty{100}{kV}$ and 14 percent at $\qty{300}{kV}$.

::: figure fig:dbw-tem-wavelength {fig=q1-11-tem-wavelength width=1 alt="A graph on logarithmic axes of the electron wavelength in picometres, from 0.1 to 100, against the accelerating voltage in volts, from 10 to the 3 to 10 to the 6. A solid line falls from 39 pm at 1 kV to 0.87 pm at 1 MV, bending a little downwards at the right. A dashed line, labelled without relativity, starts on the solid line and lies above it at high voltages, reaching 1.23 pm at 1 MV. Three dots on the solid line mark 100, 200 and 300 kV, at 3.70, 2.51 and 1.97 pm."}
The wavelength of electrons against the accelerating voltage, from @eq:dbw-relativistic (solid) and without the correction of relativity (dashed). The dots mark 100, 200 and $\qty{300}{kV}$, the usual voltages of transmission microscopes.
:::

::: example ex:dbw-tem-limit (The limit of a microscope at 300 kV)
The objective of a microscope at $\qty{300}{kV}$ accepts electrons within $\alpha = \qty{10}{mrad}$. Find the limit of @eq:opi-microscope-limit and compare it with the oil objective at $\qty{550}{nm}$.

In vacuum $n = 1$, and for a small angle $\sin\alpha \approx \alpha$, so $\mathrm{NA} = 0.010$. Then
$$
d_\mathrm{min} = \frac{0.61 \times \qty{1.969}{pm}}{0.010} = \qty{0.120}{nm}.
$$
That is the spacing of atoms. The light microscope reaches $\qty{0.24}{\micro m}$, 2000 times more. The rule assumes points that shine independently. The atoms of a specimen scatter one wave of electrons, so the result gives the order of size, not an exact limit.
:::

Why is the angle so small, when glass objectives take cones up to $70^\circ$? A magnetic lens focuses rays far from the axis more strongly than rays near it. This is spherical aberration, and in magnetic lenses it cannot be cancelled by combining round lenses. A small aperture keeps only the rays near the axis, at the cost of more diffraction. The best balance lies near $\qty{10}{mrad}$. Since the late 1990s, correctors made of several lenses that are not round have cancelled the aberration. With one of them, Rolf Erni and co-workers saw columns of atoms in germanium only $\qty{47}{pm}$ apart [@erni2009].

## Frozen proteins

A protein is made of light atoms, and the beam damages it. It also dries out in the vacuum. Cryo-electron microscopy solves both problems. A thin layer of the solution is frozen so fast that the water turns into a glass, not into crystals of ice. The molecules sit in it in all orientations. Each image uses so few electrons that it is faint and noisy. A computer finds the orientation of each molecule and combines many thousands of images into a map in three dimensions. Jacques Dubochet, Joachim Frank and Richard Henderson shared the Nobel Prize in Chemistry of 2017 for the method.

Cameras that count single electrons arrived around 2012 and sharpened the maps from about one nanometre to a few tenths of a nanometre [@kuhlbrandt2014]. In 2020 Takanori Nakane and co-workers reached $\qty{0.122}{nm}$ for the protein apoferritin, from 363 126 images of single molecules [@nakane2020]. A second group reached the same level at the same time [@yip2020]. In such maps single hydrogen atoms show. Each image is built from single electrons, each landing at one point, as in the fringes of Tonomura (@sec:dbw-one-at-a-time).

::: check chk:dbw-microscopes
1. Why can no microscope that uses visible light show the atoms of a crystal?
2. How many times shorter than green light at $\qty{550}{nm}$ is the wavelength of electrons of $\qty{300}{kV}$?
3. Why does an electron microscope need a vacuum and a thin specimen?
:::
