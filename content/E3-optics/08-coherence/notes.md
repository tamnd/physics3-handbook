---
title: Notes
---

## History

::: note {for=history}
Michelson built his interferometer to find the motion of the Earth, and soon turned it to the study of light itself. In 1891 and 1892 he watched the fringes of a line as he moved one mirror, and judged their visibility by eye [@michelson1892]. From these visibility curves he inferred the shapes of the lines. He found that the red line of hydrogen is a close pair, and that the green line of mercury is a group of lines. The red line of cadmium gave a smooth curve, and he later measured the standard metre in its wavelengths [@michelson1903].
:::

::: note {for=history}
For half a century after Michelson, nobody could turn a whole interferogram into a spectrum, since the transform needed too much arithmetic. Infrared spectrometers of this kind spread in the 1960s and 1970s, with small computers and the fast Fourier transform. In 1963 Magyar and Mandel recorded fringes from two independent ruby lasers, with an image tube and short pulses [@magyar1963]. Their fringes moved from pulse to pulse, as @sec:coh-wave-trains says.
:::

::: note {for=history}
Fizeau proposed in 1868 to measure stars with two openings over a telescope. Michelson tried the idea on the moons of Jupiter in 1891. In 1920 he and Pease mounted a steel beam with four mirrors on the 100-inch telescope at Mount Wilson. On 13 December 1920 the fringes of Betelgeuse vanished with the outer mirrors 121 inches apart [@michelson1921]. It was the first measurement of the size of a star other than the Sun. The method waited half a century for its return, with separate telescopes joined by delay lines.
:::

## Where it goes

Chapter 9 makes fringes from many beams, which give far sharper lines than two beams do. Chapter 10 treats the diffraction of light by holes and edges, and its simulation `fraunhofer` draws speckle. Chapter 11 treats the Fourier transform of an aperture. The sinc of a strip and the Bessel curve of a disc are two cases of one rule, the theorem of van Cittert and Zernike. It says that the visibility behind two pinholes is the transform of the shape of the source. Chapter 12 measures spectra with gratings, a second way to spread light into its colours. Q1 explains the width of a spectral line from the lifetime of the excited state, and from the motion and the collisions of the atoms. Q6 explains how a laser works and what coherence means for photons. F4 treats the Fourier transform and the rule that a short signal has a wide band.

## Data

The wavelengths of the sodium doublet in air, \qty{588.995}{nm} and \qty{589.592}{nm}, come from the NIST Atomic Spectra Database [@kramida2026]. So does the lifetime of the excited state of sodium, \qty{16.2}{ns}. The lifetime is the inverse of the rate of decay in the database, $\qty{6.16e7}{s^{-1}}$. The yellow lines of mercury come from the same source. The widths of the LEDs, the lasers and the filter in @tbl:coh-sources are typical values from data sheets, rounded, not measurements of one device. The phase jumps of @fig:coh-wave-train, the fade of @fig:coh-fade, the fringes of two sources in @fig:coh-two-sources and the interferogram of @fig:coh-interferogram are simulated. The fringes of the sodium doublet in @fig:coh-doublet are computed from the two wavelengths for two equal lines. The visibility curves of Michelson are not reproduced as data here. The angles of @tbl:coh-widths are computed from the sizes and distances given there. The angle of Betelgeuse and the details of the stellar interferometer come from the paper of Michelson and Pease [@michelson1921]. The distance of \qty{168}{pc} and the radius of 764 solar radii come from modern models of the star [@joyce2020]. The speckle of @fig:coh-speckle and the readings of the lab in @tbl:coh-lab-led and @tbl:coh-lab-laser are simulated.

## Other books

Hecht [@hecht2017, Chapter 12] treats coherence with the same wave trains and the degree of coherence. Pedrotti, Pedrotti and Pedrotti [@pedrotti2017, Chapter 9] give the coherence time and length of real sources. Michelson describes his visibility curves and the metre in his own lectures, which are free to read [@michelson1903]. The paper of Michelson and Pease on Betelgeuse is short and free to read, with a drawing of the interferometer [@michelson1921].
