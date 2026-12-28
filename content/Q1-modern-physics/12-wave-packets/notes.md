---
title: Notes
---

## History

::: note {for=history}
Werner Heisenberg wrote his paper on the uncertainty relation in Copenhagen in the early months of 1927. Niels Bohr was away on a skiing holiday at the time [@heisenberg1927]. When Bohr came back he found a mistake in the account of the microscope. The limit comes from the aperture of the lens, not only from the kick of the photon. Heisenberg added a note in proof that thanks Bohr. He received the Nobel Prize in Physics for 1932 for the creation of quantum mechanics.
:::

Heisenberg's German words meant inexactness and indeterminacy. The English word uncertainty came later, and it suggests a lack of knowledge more than the original words do. Heisenberg's widths were loose, and his relation read $\Delta x\,\Delta p \sim h$.

Earle Hesse Kennard, an American physicist at Cornell University, gave the exact form in the same year [@kennard1927]. He defined the widths as standard deviations, proved $\Delta x\,\Delta p_x \geq \hbar/2$, and showed that the Gaussian reaches the bound. In the same paper he worked out how a free Gaussian packet spreads, the result of @thm:wpk-spreading. Howard Percy Robertson extended the proof in 1929 to any two quantities whose order of measurement matters [@robertson1929].

The mathematics was older than the physics. A function and its Fourier transform cannot both be narrow. Engineers of radio knew the trade between the length of a signal and its band. Dennis Gabor wrote it as an uncertainty relation for signals in 1946, and he pointed to the quantum relation as its model [@gabor1946]. Gabor later received the Nobel Prize in Physics for 1971, for the invention of holography.

Clifford Shull had used neutrons to find the places of atoms in crystals since the late 1940s, first at Oak Ridge with Ernest Wollan [@shull1995]. At the Massachusetts Institute of Technology he turned to the neutron itself, and the single slit of 1969 was one of those tests [@shull1969]. He shared the Nobel Prize in Physics for 1994 with Bertram Brockhouse, for the scattering of neutrons.

## Uses today

Lasers now make pulses of light a few femtoseconds long. By the time-frequency relation such a pulse must hold a wide band of colours. A pulse of 5 fs at 800 nm has a band about 90 THz wide, from about 720 to 910 nm at half height (@eq:ftr-fwhm-product). Pulses of attoseconds, which follow electrons in atoms, received the Nobel Prize in Physics for 2023. Their makers must keep every colour in step, because glass and air bend $\omega(k)$ and spread the pulse, as @sec:wpk-spreading describes.

Clouds of atoms cooled to a few millionths of a kelvin are released from a trap and photographed as they fly apart. The size of the cloud after a known time gives the spread of its momenta, as in @eq:wpk-late. This method of time of flight is the standard way to see a Bose-Einstein condensate.

The detectors of gravitational waves measure the motion of mirrors of $\qty{40}{kg}$ to $10^{-19}$ m. At that level the uncertainty relation of the light that measures the mirrors limits the noise. Since 2019 the detectors have used squeezed light, which moves part of the spread from one quantity of the light into another, less harmful one.

## Other books

Krane treats wave packets and the uncertainty relation at the level of this volume [@krane2019]. Eisberg and Resnick give more on the microscope and on the meaning of the widths [@eisberg1985]. The second chapter of Feynman, Leighton and Sands uses the single slit and the size of the atom to show what the relation means. It is free online [@feynman1965]. Griffiths and Schroeter work out the free Gaussian packet in full and prove the general relation of Robertson [@griffiths2018].

## Talk about it

- A tone that lasts forever has one frequency. A tone that lasts a second does not. Is the spread of frequencies of a short beep a fact about the beep, or about our ears and instruments?
- The relation is often explained by the kick of a photon in a microscope. What does that picture get right, and what does it leave out?
- A detector finds each position of an electron to $\qty{0.001}{nm}$. Why can the spread of the results still be $\qty{0.1}{nm}$?
- Two phase velocities, $v/2$ and $c^2/v$, describe the same electron. Why does nobody worry that they disagree?
- An electron packet of the size of an atom doubles in a third of a femtosecond. Why do the electrons in atoms not spread away?
- A grain of dust would spread in about a year in empty space. Is the classical world of fixed places a result of size, of collisions, or of both?
- Kennard's form with standard deviations has the constant $\hbar/2$, and the slit gives $h$. Are these two different laws?
- The natural width of a line is often explained by saying that a level of short life may borrow energy for a while. What is wrong with that picture?

## Where it goes

A particle that is somewhere is a packet of waves. Its widths in position and in wave number trade against each other, and for a matter wave the trade is $\Delta x\,\Delta p_x \geq \hbar/2$. The widths are spreads of a state, which a microscope or a slit shows in its own way. A free packet moves at the speed of the particle and spreads, fast for an electron and slowly for a grain of dust. Section 5 uses the relation to estimate the size and the energy of hydrogen. Section 6 compares it with the neutrons of Shull, and the lab of Section 7 measures the trade with sound and light. Chapter 13 writes the equation that moves the packets, the Schrödinger equation.
