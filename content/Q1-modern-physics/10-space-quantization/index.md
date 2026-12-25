---
title: Space quantization
---

::: figure fig:stg-opening {fig=q1-10-opening width=1 alt="Two panels drawn to one scale, with a scale bar of 0.1 mm. Panel a, classical expectation: one band in the shape of a lens, 1.1 mm long and widest at its middle, filled with grey that is darkest along its centre line. Panel b, Gerlach and Stern, 1922: two thin dark bands that touch at their ends and bow apart at the middle like a pair of lips, with a clear gap between them. The band nearer the top bows further out than the lower band and has a small bulge at its middle. Arrows mark the field direction, upwards, in both panels."}
The trace of a beam of silver atoms after it crossed a magnet, sketched to scale from the numbers of Gerlach and Stern [@gerlach1922]. (a) What classical physics expects: the atoms spread into one band, densest at its middle. (b) What the glass plate showed in February 1922: two bands with no atoms between them, $\qty{0.20}{mm}$ apart at the middle. The upper band is the one pulled towards the knife edge of the magnet.
:::

On 8 February 1922 Walther Gerlach sent Niels Bohr a postcard from Frankfurt. On its back were two small photographs of a silver deposit, one made without a magnetic field and one with it [@toennies2011]. In the second the thin line of silver had split into two bands, @fig:stg-opening. Gerlach wrote that he and Otto Stern congratulated Bohr on the confirmation of his theory.

This chapter asks why a beam of silver atoms splits into exactly two beams in a magnet. It also asks what that tells us about the atom.

Each silver atom is a small magnet, and a magnet in a field that changes from place to place feels a force. If the atoms pointed every which way, the force would spread the beam into one wide band. Instead each atom went one of two ways. The direction of an atom's magnet is quantized, as its energy is in Chapter 8. Gerlach and Stern read their result through the orbits of Bohr. Three years later it turned out to show something else: the electron carries an angular momentum and a magnet of its own, its spin.

Section 1 shows why an electron that circles a nucleus is a magnet, and finds the natural unit of atomic magnets (@sec:stg-atomic-magnets). Section 2 finds the force on a small magnet in a field that is not uniform, and what a classical beam should look like (@sec:stg-gradient). Section 3 rebuilds the experiment of 1922 from its numbers and checks the size of the splitting (@sec:stg-experiment). Section 4 explains why silver gives two spots and not an odd number (@sec:stg-spin). Section 5 puts filters in a row and finds the fractions that pass (@sec:stg-filters). Section 6 reads the same quantization from the splitting of spectral lines and measures fields on the Sun (@sec:stg-zeeman). In the lab of Section 7 a kitchen scale weighs the force of a gradient on a magnet (@lab:stg-magnet-gradient). Section 8 collects six wrong ideas (@sec:stg-misconceptions).

## Goals

- Derive the magnetic moment of an orbiting charge from its angular momentum.
- Compute the Bohr magneton in joules per tesla and in electronvolts per tesla.
- Compare the energy of an atomic magnet in a field with the thermal energy, and find the rate at which the moment precesses.
- Find the force on a magnetic moment in a field gradient, and explain why a uniform field gives none.
- Predict the trace of a classical beam of randomly oriented atoms.
- Describe the apparatus of Gerlach and Stern.
- Compute the splitting at the plate from the field gradient, the length of the magnet and the temperature of the oven.
- Find the moment of silver from the 1922 trace, and say which unknowns limit the result.
- Explain space quantization with the magnetic quantum number, and why it predicts an odd number of spots for an orbital moment.
- Explain the two spots of silver with the spin of the electron and its g-factor.
- Use Stern-Gerlach filters in a row to predict the fractions that pass, as a first look at quantum states.
- Compute the normal Zeeman splitting, and use it to find $e/m$ and the field of a sunspot.
- Measure the moment of a magnet from the force in a field gradient, and find the moment of one of its atoms.

## Prerequisites

You need from E1 the magnetic moment of a current loop, with its torque and its energy in a field (@sec:mag-torque). From M1 you need angular momentum (@sec:angular-momentum-of-a-particle) and precession (@sec:precession). From Chapter 8 you need the orbits of Bohr and the quantized angular momentum (@sec:bhr-bohr-model), and from Chapter 2 the electronvolt (@sec:fst-units). The mathematics is the gradient and the projection of a vector on an axis (math3:N2; math3:A1, Chapter 1).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A small compass needle sits in a uniform magnetic field. Does the field push the needle along, or only turn it?
2. Silver atoms fly through a magnet with their moments pointing in random directions. What does the trace on the plate look like?
3. Can a moment line up with the field if each atom flies through the magnet in less than a ten-thousandth of a second?
4. If the direction of an orbit can take only $2l + 1$ settings, how many spots can a beam give? Can it give two?
