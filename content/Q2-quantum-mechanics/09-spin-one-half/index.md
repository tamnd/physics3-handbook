---
title: Spin one half
---

::: figure fig:spn-opening {fig=q2-09-opening width=1}
A neutron on two paths. (a) A crystal splits each neutron wave into two parts, and a magnet turns the spin on one of them. Then the parts meet again. (b) The count of the first detector minus the count of the second one, against the field of the magnet, as measured in 1975 [@werner1975]. The dashed lines show the calculated fields that turn the neutron once ($360°$) and twice ($720°$).
:::

Take this book and turn it around once, by $360°$. It is back as it was. If your friend has looked away for a moment, nothing tells them that you have turned the book. It seems that this must be true for everything in the world.

In 1975 two groups asked neutrons about it [@rauch1975; @werner1975]. A neutron is a small magnet, and a magnetic field turns it. The turn cannot be seen on the neutron itself, so they used a trick. A crystal split the wave of each neutron into two parts, @fig:spn-opening (a). One part went through a field and was turned. The other part was not. Then the two parts met again, and behind them stood two detectors.

@fig:spn-opening (b) shows by how much the first detector was ahead of the second one. Without a field its lead was as small as it can be. Now let the field grow until it has turned the neutron once. If the neutron were a book, the lead would be small again. It is at its largest. Only when the neutron has turned about twice, by $720°$, do the old counts return.

So one full turn does something to a neutron, and a second full turn undoes it. What kind of thing needs two turns to come back? It cannot be a ball, and no picture of an arrow will do. This chapter builds the thing step by step. In the end the two turns come out by themselves.

The start is small. A spin one half gives two answers in a magnet, so its state is a list of two numbers. Section 1 finds the lists for the three directions of space, and there the number $i$ must come in (@sec:spn-two-numbers). Section 2 finds the three tables that belong to the three components. They are the best known matrices of physics (@sec:spn-pauli). Section 3 turns the axis into any direction, and half of the angle appears (@sec:spn-directions). In Section 4 you send atoms through rows of filters, and you join beams that a magnet has split (@sec:spn-filters).

Then the spin begins to move. Section 5 puts it into a magnetic field. The direction runs around the field, and you can turn a spin wherever you want it (@sec:spn-field). In Section 6 one part of a neutron wave makes a full turn, and the minus sign can be counted (@sec:spn-full-turn). Section 7 puts two spins together. There is a state in which the pair is certain and each of the two is open (@sec:spn-two-spins). Section 8 writes the spin and the place into one state, and asks when a magnet has measured something (@sec:spn-space-and-spin). In the lab you undo two twists of a belt, and you fail with one (@sec:spn-belt-lab). The last section collects common errors (@sec:spn-misconceptions).

## Goals

After this chapter you can:

- describe a spin one half with two amplitudes, in a basis of your choice;
- say why the amplitudes must be complex numbers;
- find the Pauli matrices from the results of a magnet, and calculate with them;
- find the state of a spin that points in a given direction, and the direction that belongs to a given state;
- explain why half of the angle stands in the state;
- calculate what comes out of any row of filters;
- say when two beams give back the old state, and when they do not;
- follow a spin in a magnetic field, and choose a field that turns it by a given angle;
- explain how the sign after a full turn was measured;
- write down the four states of two spins, and predict what two filters show for each angle;
- describe an atom with two wave functions, and say what a magnet does with them.

## Prerequisites

You need the experiments with magnets in a row from Q1 (@sec:stg-filters), and the spin of the electron with its two values (@eq:stg-sz). From Chapter 5 you need kets, brackets and the Born rule (@eq:brk-born), matrices and their eigenvalues (@sec:brk-observables), and the six rules (@law:brk-rules). The steps up and down the ladder come from Chapter 7 (@eq:agm-roots). For the later sections you need the energy of a magnet in a field (@eq:mag-dipole-energy) and the motion of a state with two energies (@eq:brk-evolution). You should be at home with complex numbers and with matrices of two rows (math3:A1, Chapter 3).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. Atoms leave a filter with their spin along $+z$. The next filter is tilted by $60°$. How many of 100 atoms pass?
2. A spin points along $+z$ for sure. How large is its component along $x$: zero, or something else?
3. How many real numbers do you need to describe the spin of one electron completely?
4. Is there a spin state that gives an open answer in every direction?
5. A filter for $+z$ is followed by a filter for $-z$, and no atom comes through. You put some more filters in between. What is the largest part of the atoms that you can bring through?
6. Atoms with the spin along $+z$ enter a magnet that splits them into $+x$ and $-x$. A second magnet joins the two beams again, and nobody looks. How many of 100 atoms then have the spin along $-z$?
7. You turn a spin by $360°$. Is its state the same as before?
8. A compass needle turns until it points along the field. An electron has its spin across a magnetic field. Does it do the same?
9. The total spin of two particles is zero for sure. You measure one of them along $x$. What do you know about the result before, and what do you know about the other particle afterwards?
10. You twist a belt two full times. Its ends may move, but they may not turn. Can you make the belt flat again?
