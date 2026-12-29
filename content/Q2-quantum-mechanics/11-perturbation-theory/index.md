---
title: Time-independent perturbation theory
---

::: figure fig:ptb-opening {fig=q2-11-opening width=1}
The red line of hydrogen, calculated for a lamp at room temperature. (a) Seen with a simple spectrometer. (b) Seen with an instrument that is a hundred times sharper. The dashed line shows where the theory of Chapter 8 puts it.
:::

Look at a hydrogen lamp through a grating, and you see a red line. Look again with a good instrument, and it is two lines, close together, @fig:ptb-opening. They lie only $\qty{0.014}{nm}$ apart, which is one part in 46 000 of the wavelength. In 1887 Albert Michelson and Edward Morley noticed that the red light of hydrogen cannot be a single wave [@michelson1887b].

Chapter 8 solved the hydrogen atom exactly. The solution gives one line here and not two. It also puts this line at the wrong place, by about one part in 100 000. In the lab of Chapter 8 you found the same fault in the levels (@lab:hyd-levels). In Q1 it was left over at the end of the milestone (@tbl:bhr-milestone). A calculation without a mistake gives a wrong answer. So the equation that we solved must have left something out.

The missing piece is small. It is a term in the energy that we did not write down, about a hundred-thousandth of the others. With it the equation has no neat solution any more. Do you have to start again from the beginning, with a new and harder equation?

You do not. A small term changes the answer by a small amount, and you can calculate this amount from the old answer. The method is called perturbation theory. Nearly everything that physicists calculate about real atoms, molecules and crystals uses it in some form. For only a handful of problems can the exact solution be written down. All others are neighbours of these few.

Section 1 takes a problem where you can have both, the exact answer and the quick guess, and compares them (@sec:ptb-small). Section 2 turns the guess into a rule. The first change of a level is the mean value of the small term (@sec:ptb-first). Section 3 goes one step further. Levels push each other apart, and an atom in an electric field becomes a small dipole (@sec:ptb-second). Section 4 asks how far you can trust the method, and finds a surprise. With more and more terms the answer can get worse (@sec:ptb-test).

The rule breaks down where several states share one level. Then you must first find the right states, and a grain of sand on a drum shows how (@sec:ptb-degenerate). Hydrogen has such levels, so an electric field splits them in a special way (@sec:ptb-stark). At last you can put in what was missing: the high speed of the electron and the magnetism of its spin (@sec:ptb-fine). Magnetic fields split the levels once more (@sec:ptb-zeeman). In the lab you compare the Balmer lines with the measured ones, step by step (@lab:ptb-balmer). This is the milestone of the volume.

## Goals

After this chapter you can:

- find the change of a level to first order, as the mean value of the small term;
- find the change of a state, and say which other states it takes in;
- find the shift of a level to second order, and say why the lowest level always goes down in this order;
- compare the method with an exact result, and tell when it fails;
- choose the right states when several states share a level;
- calculate how an electric field splits the level $n = 2$ of hydrogen;
- calculate the fine structure of hydrogen to first order;
- compare the corrected Balmer lines with measured ones.

## Prerequisites

You need the box and its states (@eq:sst-box), and the sum over states with its overlap integrals (@eq:sst-overlap). From Chapter 4 you need the ladder of the oscillator (@eq:qho-neighbours) and the mean of $x^4$ (@eq:qho-x4). Chapter 5 gave you brackets, tables and their eigenvalues (@eq:brk-elements, @eq:brk-det). From Chapter 7 you need the values of an angular momentum (@eq:agm-values). From Chapter 8 you need the levels of hydrogen and the mean values of $1/r$ and $1/r^2$ (@eq:hyd-levels, @eq:hyd-one-over-square). For the last sections you need the spin (@eq:spn-larmor, @eq:spn-scalar). Power series are treated in math3:N1, and the eigenvalues of a block matrix in math3:A1.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. An electron sits in a box. You put a small bump on the floor, right in the middle. Which level does the bump lift most: the first, the second or the third? Which one hardly notices it?
2. A small step lifts the floor in the right half of the box. On which side is the electron found more often afterwards, if it is in the lowest state?
3. Two levels lie close together, and a small new term connects their states. Do the levels come closer together or move apart?
4. You calculate a small correction, then a correction to the correction, and so on. Does the answer get better with each step?
5. A hydrogen atom in its ground state stands in an electric field. Does its energy go up, go down or stay the same?
6. A square drum has two different patterns with the same pitch. A grain of sand sticks to the skin. What happens to the two tones?
7. The electron in hydrogen moves at about one hundredth of the speed of light. Does this lift its levels or lower them?
8. The states 2s and 2p of hydrogen have the same energy in Chapter 8. Do they still have it when you look closely?
