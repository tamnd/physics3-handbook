---
title: Notes
---

## History

James Clerk Maxwell read Faraday's *Experimental Researches* in the 1850s and set out to put Faraday's lines of force into mathematics. In 1861 and 1862 he published a mechanical model of the field: the space was full of small spinning cells, with small particles between them like idle wheels in a machine. A magnetic field was the spin of the cells, and a current was a flow of the particles. To make the model work in an insulator, he let the particles shift a little when an electric field acted on them. A change of this shift was a current, the displacement current, and it made a magnetic field as any current does. He found that a wave in this medium would move at a speed fixed by the ratio of units that Weber and Kohlrausch had measured in 1856 (@sec:mxw-weber-kohlrausch). And this speed was close to the speed of light.

In 1865 Maxwell published "A dynamical theory of the electromagnetic field" [@maxwell1865]. He dropped the cells and the wheels and kept the equations, twenty of them in twenty unknowns, written component by component. The displacement current stayed, and so did its name. The paper predicted waves of the electric and the magnetic field that move at the speed $1/\sqrt{\mu_0\varepsilon_0}$ in modern terms, and Maxwell concluded that light is such a wave.

Few physicists of the time accepted the theory. In the 1880s Oliver Heaviside in England and Heinrich Hertz in Germany each rewrote it in terms of the fields, without the mechanical model, and gave the four equations of this chapter, written with vectors. In 1888 Hertz made electromagnetic waves with a spark gap, measured their wavelength, and showed that they reflect and refract like light (Chapter 13). After that the theory was accepted.

A direct measurement of the magnetic field of the displacement current came only in 1985. Bartlett and Corle charged a thin round capacitor with an alternating voltage and measured the field inside the gap with a small coil. The field grew in proportion to the distance from the axis, as @eq:mxw-b-inside says [@bartlett1985].

## Uses today

Every circuit simulator and every antenna design program solves the equations of this chapter. A common method, from 1966, puts $\mathbf{E}$ and $\mathbf{B}$ on two grids shifted by half a cell, and steps the two curl equations forward in time. This is the scheme that @sec:mxw-conservation names when it counts the equations, and the divergence equations stay true by themselves. Engineers use it to design the antennas of phones, to check that a circuit board does not radiate, and to compute the heating of the body by a phone. The capacitor in the power supply of a computer passes an alternating current, as in @exr:mxw-mains-capacitor, because the displacement current carries the current across its gap.

## Other books

Purcell and Morin introduce the displacement current with the charging capacitor and go on to the waves [@purcell2013, Chapter 9]. Griffiths derives the displacement current from the continuity equation, as in @sec:mxw-conservation, and gives the four equations with their forms in matter [@griffiths2017, Section 7.3]. The Feynman lectures give the equations a chapter of their own, with a strong account of what each term means [@feynman1964, Chapter 18]. Assis tells the story of the measurement of Weber and Kohlrausch and prints an English translation of their paper of 1856 [@assis2003].

## Talk about it

- The displacement current makes a magnetic field, but no charge moves. Is it right to call it a current? Would a different name help a reader, or confuse the history?
- @ex:mxw-leaking-sphere has a current and no magnetic field. Is the magnetic field "made" by the current, or by the sum of the current and the displacement current? Does the question have an answer?
- Since 1983 the speed of light has an exact value. Is @lab:mxw-speed-of-light still a measurement? If so, what does it measure?
- Maxwell reached his term through a model that he later dropped. Is a wrong model a good way to find a right law? Give another example from physics.

## Where it goes

Chapter 13 takes the equations without charges and derives a wave equation, with waves that move at $1/\sqrt{\mu_0\varepsilon_0}$, and checks it against the speed of light. Special relativity (R1) shows that the equations of Maxwell have the same form for every observer in uniform motion, and that $\mathbf{E}$ and $\mathbf{B}$ are parts of one field. Chapter 13 also uses the speed $c/\sqrt{\kappa\mu_\mathrm{r}}$ of @sec:mxw-matter for light in glass and water. E4, Electrodynamics, writes the equations with potentials and solves them for the field of moving charges. It also follows $\kappa$ as it changes with the frequency, which makes the colours of a prism. In quantum electrodynamics the equations describe the field of a large number of photons.
