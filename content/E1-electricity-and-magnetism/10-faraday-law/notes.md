---
title: Notes
---

## History

::: note {for=history}
Faraday looked for induction for years before he found it in 1831. He expected a steady current to make a steady current in a wire near it, and it did not. What he found was a short pulse when the current started or stopped [@faraday1832]. He read his paper to the Royal Society in November 1831. Joseph Henry, a teacher in Albany, New York, had seen the same effect with his large electromagnets, but he published only in 1832, after the news of Faraday's work had reached him. Henry went on to find self-induction, the subject of Chapter 11, and the unit of inductance is named after him.
:::

Faraday did not write his law as an equation. He described it with his lines of force: an emf acts in a wire while the wire cuts the lines, or while lines move across it. Lenz gave the rule for the direction in 1834, in Saint Petersburg [@lenz1834]. Franz Neumann, in Königsberg, gave the law a mathematical form in 1845, and James Clerk Maxwell wrote it as a law for the electric field in the 1860s, in the form of @eq:far-curl. Maxwell's form is the one that holds in empty space, with no wire.

Rolf Wideröe found the 2:1 rule of the betatron in his thesis of 1927, but his tube did not hold the electrons. Donald Kerst made the first betatron that worked at the University of Illinois in 1940 [@kerst1941]. The electrons must also be held in the vertical direction, or they drift into the walls of the tube. A field that weakens slowly with the radius does this, and Kerst and Robert Serber worked out the theory of these small motions in 1941.

In 1824 François Arago found that a copper disc that turns under a compass needle drags the needle round, and that a needle that swings over a copper plate stops sooner. Nobody could explain this "magnetism of rotation" until Faraday's law: the disc carries eddy currents. In 1855 Léon Foucault showed that a copper disc turned between the poles of an electromagnet gets hot, and that the work needed to turn it grows when the magnet is on. In French, eddy currents are still called Foucault currents.

## Uses today

Almost all of the electrical energy in the world comes from generators: large coils and magnets that a turbine turns at 50 or 60 turns per second, driven by steam, water or wind. Solar cells are the main exception. The same law works in the other direction in small sensors. The pickup of an electric guitar is a coil round a magnet, and a steel string that moves near it changes the flux and makes an emf at the frequency of the note. A dynamic microphone is a coil on a moving membrane in the field of a magnet. A metal detector makes a changing field in the ground and senses the field of the currents that it induces in pieces of metal. A bank card that you hold on a reader and a phone on a charging pad take their energy from a changing field through a flat coil. The later sections of this chapter add the eddy currents of induction cooktops and magnetic brakes, and the transformers of the power grid. Eddy current brakes slow trains, trucks and the cars of roller coasters without wear, since nothing touches. They cannot hold a vehicle at rest, because the force falls to zero with the speed, so a friction brake does the last part. Factories sort aluminium cans out of waste with a fast spinning magnet under a belt, which throws pieces of good conductors off the belt.

## Other books

Purcell and Morin treat induction in their Chapter 7, with a careful discussion of the flux rule for moving loops [@purcell2013, Chapter 7]. Griffiths gives the emf, Faraday's law and the induced electric field in his Chapter 7, with more use of the vector potential [@griffiths2017, Chapter 7]. Feynman treats induced currents in his Chapter 16 of Volume II. In his Chapter 17 he shows two cases in which the flux rule fails and the force $q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ must be used, and he explains the betatron [@feynman1964, Chapters 16 and 17].

## Talk about it

- Faraday's law has one equation for two different causes: a loop that moves through a field, and a field that changes through a loop at rest. In the first the magnetic force does the work; in the second an electric field does. Is this a coincidence? What would a person who moves with the magnet say?
- A transformer, a generator and a guitar pickup all need a changing flux. Could any device get energy out of a steady magnetic field, with nothing that moves?
- The induced electric field has no potential. What, then, does a voltmeter read when its leads touch two points of a circuit near a changing field? Does it matter where the leads go?

## Where it goes

The later sections of this chapter apply the law to solid pieces of metal, where it makes eddy currents, and to two coils on one iron core, the transformer. A lab then times a magnet as it falls through copper and aluminium pipes. Chapter 11 applies Faraday's law to a coil and the field of its own current. This is self-inductance, and it gives the energy stored in the magnetic field and the AC circuits that the generator of @sec:far-motional feeds. Chapter 12 adds a second law of the same shape, a changing electric field that makes a magnetic field, and with @eq:far-curl writes Maxwell's equations. Chapter 13 shows that the two laws together let a change of the fields move through empty space as a wave, and that light is such a wave.
