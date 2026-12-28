---
title: Commutators and uncertainty
---

::: figure fig:cmt-opening {fig=q2-06-opening width=1}
A beam of large molecules behind a slit. Each dot is the measured width of the beam at the detector for one width of the slit [@nairz2002]. Both scales go up in equal factors. The dotted curve is the shadow that small balls would make. The solid curve is calculated for waves. Its smallest value belongs to a slit of about $\qty{1.7}{\micro m}$.
:::

How do you make a thin beam? Take a wide one and put a slit in its way. The narrower the slit, the thinner the beam. That works for the light of a lamp in a dusty room, and for peas that roll through a gap.

In 2001 a group in Vienna tried it with C70, a hollow cage of 70 carbon atoms. An oven at $\qty{900}{K}$ sends the molecules out, some of them at $\qty{200}{m/s}$. They pass one fixed slit and then a second one, and the width of the second one can be changed, @fig:cmt-setup. The widths of the beam are measured $\qty{1.33}{m}$ further on.

At first everything goes as expected. A slit of $\qty{18.6}{\micro m}$ gives a beam of $\qty{40}{\micro m}$. A slit of $\qty{7.6}{\micro m}$ gives $\qty{20}{\micro m}$. Then the beam stops getting thinner. Close the slit further, to a fifteenth of a micrometre, and the beam is $\qty{42}{\micro m}$ wide, @fig:cmt-opening. The narrowest slit gives the widest beam.

::: figure fig:cmt-setup {fig=q2-06-setup width=1}
The path of the molecules, seen from above and not to scale. The first slit is $\qty{10}{\micro m}$ wide. The width $a$ of the second slit can be changed. A laser beam moves across the path of the molecules and counts them. (a) A wide second slit. (b) A narrow one.
:::

Q1 has a short answer for this. The slit fixes the place of a molecule, and a sharp place has a wide spread of momenta (@thm:wpk-heisenberg). You know the relation, $\Delta x\,\Delta p \ge \hbar/2$. There it came from waves and their Fourier transform. This chapter finds a deeper root, and it is surprisingly small. It is the question whether two instructions may be exchanged. Turn a book, then tilt it. Or tilt it, then turn it. The book ends up in two different positions. In the same way "multiply by $x$" and "take the momentum" give two different results in the two orders. All of the uncertainty relation is in this difference.

The new way gives more than the old one. It works for any two quantities, not only for place and momentum. It tells you which quantities can be sharp together, and gives you names for states. And it comes with a proof in five short steps.

Section 1 looks at instructions in two orders, and gives their difference a name (@sec:cmt-order). Section 2 finds the difference for place and momentum, the most important line of this chapter (@sec:cmt-xp). Section 3 takes the good case, where the order does not matter, and two quantities are sharp at once (@sec:cmt-compatible). Section 4 takes the other case and proves the limit for any two quantities (@sec:cmt-robertson). Section 5 asks which states are as sharp as the limit allows, and how thin the beam of molecules can get (@sec:cmt-least). Section 6 lets the time run and finds what stays constant (@sec:cmt-conserved). Section 7 explains what the relation for energy and time means, and what it does not (@sec:cmt-energy-time). In Section 8 you find Planck's constant in the measured widths of the beam (@sec:cmt-molecules-lab), and Section 9 clears up seven wrong sentences (@sec:cmt-misconceptions).

## Goals

After this chapter you can:

- work out a commutator, by letting it act on a function or by its rules;
- tell from the commutator which two quantities can both be sharp, and find states where they are;
- use the values of several quantities as the name of a state;
- prove the uncertainty relation for any two observables, step by step;
- say when the limit is a fixed number, and when it depends on the state;
- find the states that reach the limit, and explain what a squeezed state is;
- compare the relation with the measured beam of molecules behind a slit;
- find out from a commutator which quantities stay constant in time;
- say what the relation for energy and time means, and what it does not.

## Prerequisites

From Chapter 5 you need kets, the inner product (@eq:brk-inner), the mean value (@eq:brk-mean) and the eigenvalues of a matrix (@eq:brk-eigen). From Chapter 1 you need the momentum operator (@eq:wfn-p-operator) and the spread (@eq:wfn-spread). The product rule for derivatives is used in every section. The mathematics behind Section 4 is in math3:A1, Chapter 10, and in math3:A2, Chapter 8.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. The second slit is $\qty{1.4}{\micro m}$ wide, and you make it twice as wide. Does the beam at the detector shrink or grow? What happens if you double a slit of $\qty{0.07}{\micro m}$?
2. A book lies on the table. You give it a quarter turn on the table, and then you lift its far edge towards you until it stands. In the other order, does it end up in the same position? Try it.
3. A photon with the direction $0°$ meets a film at $0°$ and a film at $45°$. Which order lets more photons through?
4. Take any wave function. Multiply it by $x$, and then take the derivative. Now do it in the other order, and subtract the second result from the first. What is left?
5. Can the energy and the momentum of an electron both be sharp? Think of an electron in empty space, and of one in a box.
6. Two matrices give different products in the two orders. Can there still be a state in which both quantities have a sure value?
7. Is the lower limit for the product of two spreads always the same number?
8. The lowest state of a box is not a Gaussian. Is its product $\Delta x\,\Delta p$ much larger than $\hbar/2$, or only a little?
9. The slit of the opening could be replaced by any lens you like. Could the beam then be thin at the lens and thin at the detector?
10. A packet swings to and fro on a spring. Which of these stay constant: its mean place, its energy, the overlap with its mirror image?
11. "For a short time a particle can borrow some energy." Is this right?
