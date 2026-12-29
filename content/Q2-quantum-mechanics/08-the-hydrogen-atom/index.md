---
title: The hydrogen atom
---

::: figure fig:hyd-opening {fig=q2-08-opening width=1}
A hydrogen atom in its lowest state, seen from one side. Each dot is one place where a measurement can find the electron, each time in a new atom. The red circle is Bohr's smallest orbit of 1913. It has a radius of $\qty{53}{pm}$.
:::

In 1913 Niels Bohr let the electron of hydrogen run in circles around the proton. He allowed only those circles whose angular momentum is a whole number times $\hbar$. Out came the energies of @eq:bhr-energy, and they fitted every line that people had measured. No theory of the atom had ever done that.

Now look at the smallest circle. Its angular momentum is $1\hbar$. But a real hydrogen atom in its lowest state has no angular momentum from any motion around the proton. A beam of such atoms shows it. If $l$ were 1, a magnet would split the beam into three by the values of $m_l$, even without the spin (@sec:stg-spin). The experiment finds two beams, and the spin makes them [@phipps1927]. So the electron does not go around the proton at all. And without any motion around it, what keeps the electron from falling in?

@fig:hyd-opening shows the answer of quantum mechanics. There is no path. There is a round cloud of places, dense in the middle and thin at the outside. Bohr's circle lies in it like a ring that somebody has drawn on a photograph. Yet the circle is no random size. If you ask for the distance at which the electron is found most often, you get exactly the radius that Bohr had calculated.

That is the riddle of this chapter. The picture of 1913 is wrong, and its numbers are right. Is this luck? Bohr had to put his whole numbers in by hand. In January 1926 Erwin Schrödinger sent off a paper that got the same energies in another way [@schrodinger1926]. He asked for nothing but a wave that stays finite. The whole numbers came out by themselves, as they do for a string that is fixed at its ends.

You can now do what he did. Chapter 7 gave you the angles, so only the distance is left. Section 1 turns two particles into one and takes all units out of the equation (@sec:hyd-one-particle). Section 2 looks at the wave close to the proton and far away from it. Join the two ends, and you have the ground state (@sec:hyd-ends). Section 3 finds all other states with a series, and there the whole number $n$ appears (@sec:hyd-series). Section 4 counts the states of each level. It asks why the levels of hydrogen are shared by so many, and those of sodium are not (@sec:hyd-counting). Section 5 asks how far from the proton the electron is, and gives four answers to this one question (@sec:hyd-radial).

Then you put the atom to use. Section 6 draws the states in three ways and says what each picture hides (@sec:hyd-orbitals). Section 7 shows how the energy is divided between attraction and motion (@sec:hyd-means). Section 8 meets the relatives of hydrogen, from an atom with a muon to an atom as large as a bacterium (@sec:hyd-relatives). Section 9 asks for the momentum of the electron and compares the answer with an experiment (@sec:hyd-momentum). In Section 10 you test the levels on measured lines, and you find a small rest that this chapter cannot explain (@sec:hyd-levels-lab).

## Goals

After this chapter you can:

- turn the problem of an electron and a proton into the problem of one particle;
- write the equation for the distance without units, and say what one unit of length and of energy is;
- explain why the electron does not fall into the proton;
- find the levels $-\qty{13.6}{eV}/n^2$ with a series that must end;
- show that a wave with a wrong energy runs away;
- count the states of a level, and find $n^2$;
- say what is special about a force that goes as $1/r^2$, and why sodium differs from hydrogen;
- sketch the first six functions of the distance, and count their nodes;
- tell the density at a point from the probability in a shell, and find the share inside a sphere;
- read $n$ and $l$ from a picture of an orbital, and say what the picture hides;
- use the balance of kinetic and potential energy;
- find the size and the energies of any atom with two particles;
- calculate the momenta in the ground state, and say how they are measured;
- find levels from measured lines, and judge a small rest.

## Prerequisites

Most of all you need the equation for the distance (@eq:agm-radial) and the numbers $l$ and $m_l$ from Chapter 7 (@thm:agm-values). From Chapter 2 you need the curvature of a wave (@sec:sst-shape) and the box (@eq:sst-box). The probability in a volume is @eq:agm-density. From Q1 you need Bohr's levels (@eq:bhr-energy) and his radius (@eq:bhr-radius). The energy of an electron and a proton at rest is the Coulomb energy of E1. From mechanics you need the reduced mass (@eq:reduced-mass) and the effective potential (@eq:effective-potential). Power series are in math3:N1, Chapter 15.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. Think of a ball around the proton with the radius of Bohr's first circle. In how many of 100 measurements is the electron inside it: about 5, 30, 60 or 95?
2. The electron is attracted by the proton with a force that gets larger and larger close by. Why does it not end up in the proton?
3. At which place is the density of the cloud largest: at the centre, on Bohr's circle, or far outside?
4. The atom goes from the level $n = 1$ to the level $n = 2$. Does the energy of the electron go up or down? Does its distance from the proton grow twofold, fourfold, or in some other way?
5. In the level $n = 3$ the angular momentum number $l$ can be 0, 1 or 2. Which of these states has the lowest energy?
6. How many different states have the energy of the level $n = 3$, if you do not count the spin?
7. In a sodium atom one electron moves outside a small core of ten. Does the state 3s lie higher than 3p, lower, or at the same energy?
8. You measure the momentum of the electron in many hydrogen atoms, all in the ground state. Which result comes most often for each of the three components: zero, or the momentum on Bohr's circle?
9. A state with $n = 2$ and $l = 0$ has a distance at which the electron is never found. How does the electron get from one side to the other?
