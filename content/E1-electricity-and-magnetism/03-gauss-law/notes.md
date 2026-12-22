---
title: Notes
---

## History

::: note {for=history}
The law carries the name of Carl Friedrich Gauss, who proved the theorem on the flux of an inverse square force. He did this in his work on the attraction of bodies and on magnetism, in the first half of the nineteenth century. Faraday found the same physics by experiment: in his ice pail experiment of 1843 the charge that a closed metal can shows does not depend on where the charged ball hangs inside it. Maxwell made the law one of his equations of the field. Feynman, Leighton and Sands tell the physics of the law in their Chapter 4 [@feynman1964].
:::

Faraday built his large cube in 1836. It had sides of 12 feet, a frame of wood covered with copper wire, paper and strips of tin foil, and it stood on insulators. He went into it with electroscopes and candles while a machine charged it until sparks jumped from its outside. In the cube he found no effect of the charge. In 1843 he described the ice pail in a short letter [@faraday1843].

The divergence theorem has several fathers. Lagrange and Gauss used special cases of it for the attraction of bodies, and Ostrogradsky gave a general proof to the Academy of Sciences in Paris in 1826. Green used it in 1828 in his essay on electricity and magnetism. Maxwell used the word "convergence" for the divergence with a minus sign. Clifford named the divergence in 1878, and the symbol $\nabla\cdot$ came with the vector notation of Gibbs and Heaviside at the end of the nineteenth century.

The Carnegie data come from the last cruise of the ship Carnegie, 1928 to 1929, which measured the field over the oceans, far from the dust and smoke of land. The cruise ended when the ship burned in the harbour of Apia, Samoa, in November 1929. Harrison [@harrison2013] found the original hourly tables, checked them, and fitted them again; the files `data/E1/carnegie-curve/` give the source and the checks of the values in @fig:gau-carnegie. Feynman, Leighton and Sands give a clear account of the electricity of the atmosphere in their Chapter 9 [@feynman1964].

## Where it goes

Chapter 4 adds the potential. It uses the field of a sphere and a plane from this chapter. It also shows that the potential falls along a field line. @sec:gau-conductors uses this fact to show that an empty hole in a conductor has no field. With the potential, $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ becomes the equation of Poisson. Chapter 5 uses $E = \sigma/\varepsilon_0$ at the surface of a conductor to explain the lightning rod and to find the field between the plates of a capacitor. Chapter 8 states the same law for the magnetic field, where the flux through every closed surface is zero, and Chapter 12 makes Gauss's law, in its differential form, the first of Maxwell's equations. Chapter 13 uses a grid of metal wires again, as a polarizer for waves. In gravity, the same law gives the field inside the Earth that seismology measures [@dziewonski1981].

## Other books

Purcell and Morin [@purcell2013] derive Gauss's law in their Chapter 1 and the differential form in their Chapter 2, with many examples at the level of this volume. Griffiths [@griffiths2017] treats the law and its use with symmetry in his Chapter 2, at a level a little above this one. Feynman, Leighton and Sands [@feynman1964] explain flux with the flow of a fluid, as @sec:gau-flux does.

Chapman, Hewett and Trefethen [@chapman2015] compute the shielding of a cage of wires in two dimensions, as @fig:gau-faraday-cage does, and compare it with the claims of textbooks. They find that the field that gets in falls only in proportion to the spacing of the wires, and not exponentially, as some textbooks state.
