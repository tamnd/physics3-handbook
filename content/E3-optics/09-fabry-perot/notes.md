---
title: Notes
---

## History

::: note {for=history}
George Airy worked out the sum of the many beams in a plate in the 1830s, while he studied the rings of thin plates. The function that bears his name came long before any mirror could make its peaks sharp. Charles Fabry and Alfred Pérot, in Marseille, silvered two plates and held them parallel with a spacer. Their paper of 1899 gives the theory and many uses of the new instrument [@fabry1899]. With it they measured the wavelengths of many lines more precisely than the gratings of their time could.
:::

::: note {for=history}
Multilayer filters and mirrors came in the 1940s, when films could be laid down in a vacuum with a known thickness. The ruby laser of 1960 had silvered ends. The helium-neon laser of the same year already used dielectric mirrors. The best stacks today absorb only parts in a million, and they make the mirrors of LIGO.
:::

::: note {for=history}
In 1958 Arthur Schawlow and Charles Townes proposed a maser for light built between two parallel mirrors. It was a Fabry-Pérot interferometer with the gain inside, and its modes became the lines of the laser. In 1972 Rainer Weiss worked out the design of a laser interferometer for gravitational waves. The arms of LIGO later became cavities that store the light. Advanced LIGO caught its first wave on 14 September 2015, a few days before its first run of observations was due to begin [@abbott2016].
:::

## Where it goes

Chapter 12 measures spectra with gratings. Their many slits add many beams as an etalon does, with the resolving power $mN$ instead of $m\mathcal{F}$. Chapter 13 explains the index of a material (@sec:lim-lorentz), which sets the contrast of a stack. A quarter-wave stack is the simplest photonic crystal, a material whose index repeats with a period near the wavelength. Q6 treats the laser and its modes with photons.

## Data

The indices of titanium dioxide, 2.35, and of silica, 1.46, are typical values near \qty{550}{nm} for films. Real films vary with the way they are made. The curves of @fig:fpi-stack, @fig:fpi-mirror, @fig:fpi-filter and @fig:fpi-opening are computed with the matrix of each film. The films have no loss, and the light comes along the normal or at the angle given. The model beetle of @fig:fpi-beetle uses the indices 1.7 and 1.5, a simple model of the layers in a shell [@seago2009]. It is not a measurement of one species. The splitting of the red line of cadmium, \qty{14.0}{GHz} for each tesla, follows from the charge and the mass of the electron in CODATA 2022. The rings of @fig:fpi-rings are computed from @eq:fpi-airy. The numbers of LIGO come from the design paper of Advanced LIGO [@aasi2015]. They are the arms of \qty{3994.5}{m} with the finesse 450 and the input mirror of 1.4 percent. They also include \qty{5.2}{kW} at the beam splitter, \qty{750}{kW} in each arm, and the input mode cleaner. The storage time of \qty{1.91}{ms} is computed from the finesse and the length. The finesse $2\pi/T = 449$ and the power of \qty{740}{kW} are computed from the transmission, against the stated 450 and \qty{750}{kW}. The width of \qty{1.5}{GHz} of the gain of a helium-neon laser and the expansion of borosilicate glass are typical values. The readings of the lab are simulated from @eq:fpi-plate-rings, as @sec:fpi-plate-lab states.

## Other books

Hecht [@hecht2017, Chapter 9] treats the Fabry-Pérot interferometer and multilayer films with the same Airy function. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapters 8 and 22] give the etalon and the matrix method for films. Saleh and Teich [@saleh2019, Chapters 7 and 11] treat stacks as photonic crystals and the etalon as a resonator. Hariharan [@hariharan2007] describes many interferometers of many beams as they are used in the lab. The review of Seago and his coworkers [@seago2009] shows the layers of many beetles under the electron microscope, with their colours.
