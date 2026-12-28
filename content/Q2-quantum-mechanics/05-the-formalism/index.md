---
title: The formalism
---

::: figure fig:brk-opening {fig=q2-05-opening width=1}
Strips of polarizing film on a bright window. The short lines show the axis of each strip. (a) Two films with their axes at a right angle. Where they overlap, no light comes through. (b) A third film between them, turned by $45°$. Where it covers the dark square, light comes back. The greys are computed for ideal films.
:::

Hold two pieces of polarizing film against a bright window, one behind the other. Now turn one of them slowly. The square where they overlap gets darker, and at a right angle it is black. The films are crossed. Then push a third film between the two, turned by $45°$. Where it covers the black square, light comes back, @fig:brk-opening.

This is odd. There is no lamp in a film. It can only take light away. How can one more film let more light through?

For a wave the answer is short, and E1 leaves it to you as an exercise (@exr:emw-three-polarizers). But light arrives in photons, and a photon cannot be cut. It passes a film, or it does not. So the middle film must do something to single photons that lets them pass where they were stopped before.

The way to the answer is worth more than the answer. It needs no wavelength and no integral. Two numbers are enough. And yet all rules of quantum mechanics can be seen in it. In the first chapters each system had a wave function, and each question had its own calculation. Now we find what these calculations have in common. A state is an arrow. The chance of a result is the square of a shadow. A quantity that you can measure is a matrix, and the possible results are its eigenvalues.

Section 1 follows one photon through three films (@sec:brk-three-films). Section 2 gives its state a name that does not depend on the angle of the films. It also finds that a wave function is an arrow (@sec:brk-kets). Section 3 asks how much of one state is in another (@sec:brk-inner-product). Section 4 puts numbers on the results, and packs a whole measurement into a small table (@sec:brk-observables).

Section 5 asks what a measurement leaves behind, and collects all rules on one page (@sec:brk-measurement). Section 6 changes the basis, and solves the ammonia molecule with four numbers (@sec:brk-basis). Section 7 goes from photons back to particles: places and momenta are bases too (@sec:brk-continuous). Section 8 sets the state in motion (@sec:brk-time). Then you do the opening with your own hands (@sec:brk-films-lab), and the last section looks at seven wrong ideas (@sec:brk-misconceptions).

## Goals

After this chapter you can:

- describe the polarization of one photon by two amplitudes, and compute the light behind any row of films;
- write a state as a ket, and find its components in two different bases;
- compute the inner product of two states with complex components, and turn it into a probability;
- say what an observable is, and find its possible values and their probabilities from a matrix;
- show why the eigenvalues of a Hermitian matrix are real, and why its eigenvectors stand at right angles;
- follow a state through one or more measurements;
- change from one basis to another, also from positions to momenta;
- find how a state with two components moves in time;
- say what the rules of quantum mechanics state, and name an experiment behind each of them.

## Prerequisites

From E1 you need the polarization of light and Malus's law (@eq:emw-malus), and from Q1 the photon and the Born rule (@law:dbw-born-rule). From Chapter 1 you need the mean value (@eq:wfn-mean), and from Chapter 2 the sums of states (@eq:sst-sum) and the overlap (@eq:sst-overlap). You should be able to add and multiply complex numbers. If you know vectors in a plane, you know half of the chapter already. Matrices are explained where they come in. The full mathematics is in math3:A1 and math3:A2.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. Two films are crossed, and a third one stands between them at $45°$. Which part of the light behind the first film comes through all three?
2. You turn the middle film to $20°$. Does more light come through than at $45°$, or less? What do you see when it stands at $0°$?
3. A single photon meets a film whose axis stands at $45°$ to its direction. What comes out: a photon with half the energy, a whole photon, or nothing?
4. You put ten films between the crossed ones, each turned a little more than the one before. Does more light come through than with one film?
5. You describe a photon by two numbers. A friend with other films uses two other numbers. Must one of you be wrong?
6. A meter can show only the values $+1$ and $-1$. Can its mean value be 0.6?
7. A photon has passed a film at $0°$ and then one at $45°$. Does it now pass a second film at $0°$ for sure?
8. A particle is in one of three cells. A detector at the first cell stays silent. Has the state of the particle changed?
9. Can there be a machine that makes two equal photons out of one, whatever its direction is?
