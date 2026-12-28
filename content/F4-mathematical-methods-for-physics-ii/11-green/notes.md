---
title: Notes
---

## History

::: note {for=history}
George Green was a miller of Nottingham who taught himself mathematics. In 1828 he printed, for some fifty subscribers, an essay on electricity and magnetism [@green1828]. It named the potential function, proved the identity that carries his name, and used the potential of a point charge in front of a grounded conductor, the function that vanishes on the conductor. That is the Green's function of @sec:grn-poisson. Green went to Cambridge as an undergraduate at the age of forty and died in 1841, and the essay was almost unknown.
:::

::: note {for=history}
William Thomson found a copy of the essay in 1845, as he finished his degree at Cambridge, and took it to Paris, where he showed it to Liouville and Sturm. In the same year he wrote to Liouville with the method of images: the field of a charge near a grounded sphere or plane is that of the charge and of a second charge placed behind the surface [@thomson1845]. He then had Green's essay reprinted in Crelle's journal, and it reached the mathematicians of the continent.
:::

::: note {for=history}
Maxwell found reciprocity in the frames of engineers. In 1864 he gave a way to work out the forces in the bars of a frame from the stretch of each bar, and noted that a load at one joint moves a second joint as much as the same load at the second joint moves the first [@maxwell1864]. Betti made the rule general for elastic bodies in 1872, and Rayleigh carried it to sound and to the oscillations of any linear system.
:::

## Where it goes

In electrodynamics the retarded Green's function @eq:grn-retarded gives the retarded potentials, which are the fields of moving charges, and the radiation of an antenna. In quantum mechanics the Green's function of the Schrödinger equation is the propagator, and the scattering of a particle is a sum over its point interactions. Engineers meet the same idea as the influence line of a bridge, the shape that a moving load makes at one point, and as the impulse response of a filter.

## Data

The elastic cord of the opening is a round elastic cord, as sold for sewing, about \qty{3}{mm} thick and with \qty{6.0}{g} on each metre. Its own weight sags it by \qty{1.8}{mm} at the middle, which the lab reads away. The tension of \qty{6.0}{N} stretches such a cord by some tens of centimetres, so a stiffness of about \qty{30}{N/m} is a fair guess; measure your own. The power line of @ex:grn-power-line uses the conductor of steel and aluminium known as Drake, with \qty{1.628}{kg/m}, a common size for lines of high voltage; its tension is taken as about a fifth of its breaking strength. The wire of @ex:grn-wire uses the conductivity of copper, \qty{400}{W/(m K)}. The loss to still air, $h = \qty{20}{W/(m^2 K)}$, is a modest value: a thin wire loses heat to the air faster than a wide plate, and radiation adds a little. The car corner of @ex:grn-car has the body bounce near \qty{1.2}{Hz} and the damping of $0.3$ of the critical value, both in the usual range for cars [@gillespie1992]. The copper rod of @ex:grn-iron uses $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ and $c_p = \qty{385}{J/(kg.K)}$ near room temperature [@haynes2016]. A short touch of a soldering iron puts a few joules to a few tens of joules into a thick wire. The speed of sound, \qty{343}{m/s}, is the one of dry air at \qty{20}{°C}. Toner of \qty{8}{\micro m} with \qty{20}{\micro C/g} is typical of a printer that uses dry toner; real specks have a range of sizes and charges [@schein1992].

## Other books

Boas [@boas2006, Chapters 8 and 13] builds Green's functions for ordinary equations from the jump and uses them for the Poisson equation. Riley, Hobson and Bence [@riley2006, Chapters 15 and 21] give the construction from two solutions and the Green's functions of the main equations of physics. Arfken, Weber and Harris [@arfken2013, Chapter 10] treat Green's functions in one and three dimensions, with their symmetry. Jackson [@jackson1999, Chapters 1 and 2] uses Green's theorem and the method of images for the potential near conductors, and [@jackson1999, Chapter 6] builds the retarded Green's function of the wave equation. Pierce [@pierce2019] treats the sound of a point source and its echoes from the walls of a room. math3:N4 and math3:N9 give the proofs.
