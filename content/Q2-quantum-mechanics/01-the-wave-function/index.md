---
title: The wave function and its meaning
---

::: figure fig:wfn-opening {fig=q2-01-opening width=1}
One pair of slits, three runs, seen from above: a scheme, not to scale. Electrons come from below. A mask behind the slits slides sideways and leaves open (a) slit 1 only, (b) both slits, or (c) slit 2 only. The curve at the top of each panel shows where the electrons land, computed for the slits of Bach and others [@bach2013]. Each curve is drawn to its own top, as in their paper, so the panels do not tell you how the heights compare.
:::

In the 1960s Richard Feynman described an experiment to his students at Caltech. Send electrons at a wall with two holes, and count where they land behind it. Then close one hole and count again. He warned the students not to try to set it up, because the apparatus would have to be impossibly small [@feynman1965, Chapter 1].

Half a century later it was small enough. In 2013 Roger Bach, Damian Pope, Sy-Hwang Liou and Herman Batelaan published the whole experiment [@bach2013]. With a beam of ions they had cut two slits into a membrane $\qty{100}{nm}$ thick. Each slit was $\qty{62}{nm}$ wide, and their centres were $\qty{272}{nm}$ apart. Others had sent electrons through small slits before. The new part was a mask that slid behind the slits, @fig:wfn-opening. It could cover slit 1, cover slit 2, or leave both open, on the same pair and in the same beam.

With one slit open the electrons spread into one broad hump. With both open they made stripes. Between the bright stripes lay dark ones, where hardly any electron landed. These dark stripes are in the middle of the hump. When only one of the slits was open, either of them sent many electrons there.

That is the question of this chapter. How can one more way to reach a place make the place harder to reach?

Q1 gave the short answer in Chapter 11: add the amplitudes of the two ways, then square. It wrote down the equation that the amplitudes obey in Chapter 13. This chapter takes the rule apart and puts it to work. Section 1 computes the three curves of the experiment and finds the term that makes a place dark (@sec:wfn-two-slits). Section 2 goes from the wave to counts of electrons, with their scatter, and asks how many electrons you need to see a stripe (@sec:wfn-density). Section 3 fixes the size of a wave function by the demand that the particle is somewhere (@sec:wfn-normalization). Section 4 asks how we know that the rule is a square, and tests it with three slits (@sec:wfn-three-slits).

The other sections put the wave to work. Section 5 finds the mean of many measurements and their scatter (@sec:wfn-expectation). Section 6 follows the probability as it flows from place to place (@sec:wfn-current), and Section 7 reads the momentum from the wave (@sec:wfn-momentum). Section 8 asks when an electron moves like a ball (@sec:wfn-newton). Section 9 asks what the wave function is, and says what is known and what is not (@sec:wfn-meaning). In the lab you close one slit, then the other, with a laser on your own wall (@sec:wfn-two-slits-lab).

## Goals

After this chapter you can:

- compute the counts behind two slits from the amplitudes of the two ways, and say why the counts do not add;
- draw amplitudes as arrows, and tell a phase that matters from a phase that does not;
- turn a wave function into the expected number of counts in an interval, with its scatter;
- estimate how many particles an experiment needs to show an effect;
- normalize a wave function, and say what a wave that cannot be normalized is good for;
- explain how three slits test the square in Born's rule, and read a result that has a small bias;
- find the mean and the standard deviation of a position and of a momentum from a wave function;
- say where probability flows and how fast, and why a wave function stays normalized;
- tell when the centre of a packet moves like a ball, and when it does not;
- say what all physicists agree on about the wave function, and which questions are open.

## Prerequisites

From M2 you need the interference of two waves (@sec:itf-two-sources) and complex amplitudes (@sec:sho-complex). From Q1 you need the counting of random events (@sec:dcy-poisson), the matter waves and Born's rule of Chapter 11, and the wave function of Chapter 13. The mathematics is the absolute value of a complex number, partial derivatives, integration by parts, and integrals up to a double integral in polar coordinates (math3:N2). Section 7 uses one result about Fourier integrals (math3:N8) and says in words what it means.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. With one slit open, 100 electrons a minute land in a narrow strip at the centre of the screen. How many land there in a minute with both slits open?
2. With both slits open, how many electrons land on the whole screen, compared with one slit?
3. The first seven electrons have landed. Can you tell from the seven dots whether one slit was open or both?
4. Suppose you have measured the pattern of every single slit and of every pair of slits. Can the pattern of three slits still surprise you?
5. Directly behind two open slits the mean position of the electron is halfway between them, in the wall. How often will you find an electron there?
