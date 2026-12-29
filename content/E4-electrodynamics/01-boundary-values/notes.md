---
title: Notes
---

## History

::: note {for=history}
George Green, a miller in Nottingham with little schooling, printed his essay on electricity in 1828 for about fifty subscribers [@green1828]. It named the potential function and proved the identities between integrals over a volume and over its surface that the proof of @der:bnd-uniqueness uses. Almost nobody read it. William Thomson found a copy in 1845, soon after he left Cambridge, and had it printed again in a German journal a few years later.
:::

::: note {for=history}
In the same year Thomson, then twenty-one, wrote to Liouville about a charge near a conducting sphere [@thomson1845]. Its field is that of the charge and of a second one inside, at the point that inversion in the sphere gives. He later called it the method of electric images. The uniqueness of the answer, which Thomson took from Green's work, is what makes the method more than a guess.
:::

::: note {for=history}
Faraday lowered a charged brass ball on a silk thread into a pewter ice pail that stood on an insulator [@faraday1843]. A gold-leaf electroscope read the charge on the outside of the pail. The reading rose as the ball went in. Once the ball was well inside, the reading stayed the same wherever the ball hung, and also when the ball touched the bottom. The second uniqueness theorem gives the reason, and the mouth of the pail is why the reading changes near the rim.
:::

::: note {for=history}
Samuel Earnshaw read his paper in 1839 and printed it in 1842 [@earnshaw1842]. He was then a private teacher of mathematics in Cambridge, and later a clergyman in Sheffield. He was asking what forces hold the particles of the luminiferous ether in place. He found that particles held by forces that fall as the inverse square of the distance cannot be in stable balance. He concluded that the forces of the ether must be of another kind. The result outlived the ether. It is one reason why classical physics cannot explain the stability of matter.
:::

::: note {for=history}
Wolfgang Paul and his students in Bonn built a mass filter of four rods with an alternating voltage in the early 1950s. Then they built traps that hold ions in three dimensions [@paul1990]. Paul shared the Nobel Prize in physics of 1989 with Norman Ramsey and Hans Dehmelt. Dehmelt had held single electrons in a Penning trap and measured their magnetic moment. Today single ions in Paul traps are among the best clocks and are used to store quantum bits.
:::

::: note {for=history}
The *Carnegie* was a yacht of the Carnegie Institution of Washington built with almost no iron, so that it could measure the magnetic field of the Earth at sea. From 1915 its cruises also measured the electric field over the oceans. The field rose and fell at the same universal time wherever the ship was, and Whipple tied this daily curve to the thunderstorms over the continents in 1929 [@harrison2020]. The ship burned in the harbour of Apia, Samoa, in November 1929, during cruise VII. The hourly values of that cruise were printed in 1946 and are still the reference for the global circuit.
:::

## Where it goes

Uniqueness comes back in every chapter of E4 that solves a static problem. Chapter 2 expands the potential far from a set of charges in multipoles, and finds again the $1/d^5$ pull of a neutral sphere as the force on an induced dipole. Chapter 3 puts dielectric bodies in the field. Chapter 5 finds the force on a conductor from the stress of the field on its surface, the check of @ex:bnd-sphere done in general. Chapter 7 starts from the pipe of @sec:bnd-slots and finds the modes and the cut-off of a waveguide. The grid of @sec:bnd-relaxation grows into the numerical methods of F5. Ion traps return in the quantum volumes, where the trapped ion is a clock and a quantum bit.

## Data

The constants come from `constants.yaml` (CODATA 2022). The mass of $^{40}\mathrm{Ca}^+$ is \qty{39.96}{u}, or \qty{6.64e-26}{kg}; $^{171}\mathrm{Yb}^+$ is \qty{170.94}{u}. The power line is a typical design for \qty{400}{kV}, not a particular line. Its three phases hang \qty{8}{m} apart at \qty{12}{m} in the middle of a span, each a bundle of four cables with the equivalent radius \qty{0.21}{m}. Real lines hang higher at the towers, and the field at the ground is largest at mid-span. The reference level of \qty{5}{kV/m} for the public at \qty{50}{Hz} is that of the guidelines of 2010 [@icnirp2010]. Soil conducts between about \qty{1e-3}{S/m} when dry and \qty{1e-2}{S/m} when moist, with a relative permittivity near 10. Air at sea level breaks down near \qty{3}{MV/m} between flat electrodes far apart. It needs about twice that at the surface of a wire of \qty{1}{mm} radius, and more over gaps under a millimetre [@peek1929]. A microwave oven runs at \qty{2.45}{GHz}, a wavelength of \qty{12.2}{cm}. The curves of the *Carnegie* are the harmonic fits of Table 2 of Harrison [@harrison2020], with four harmonics each, in the data set `carnegie-curve`; the hourly values are those fits at the half hours. The potential of the upper air and the fair-weather current are from the review of Rycroft and coworkers [@rycroft2000]. The conductivity of tap water, \qty{0.05}{S/m}, and the capacitance of the double layer, \qty{0.1}{F/m^2}, are typical values; both change with the water and with the state of the metal.

## Other books

Griffiths [@griffiths2017, Chapter 3] gives the uniqueness theorems with proofs in a few pages. He also gives the images of a plane and a sphere and separation in a box and round a sphere, with many problems at this level. Purcell and Morin [@purcell2013, Chapter 3] have the same ideas with more on capacitors and the energy of conductors. Jackson [@jackson1999, Chapters 1 to 3] states the boundary conditions with Green's functions and has the images of the sphere and the insulated sphere. He solves the box, the wedge and the pipe with the full special functions. His later chapters use Gaussian units. The theory of harmonic functions, the maximum principle and the Dirichlet problem are in math3:N9.

Feynman [@feynman1964, Chapter 9] tells the story of the global circuit, the Carnegie curve and the thunderstorms. Landau and Lifshitz [@landau1984, §4] solve the conducting ellipsoid in a uniform field and give the factors $n$ for all shapes. Press and coworkers [@press2007, §20.5] treat relaxation and the choice of $\omega$ for over-relaxation.
