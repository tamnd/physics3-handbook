---
title: "Lab: shells in a table of numbers"
---

The periodic table hangs on the wall of every classroom, and its rows look like a matter of taste. They are not. Suppose that somebody gives you only one number for each element and no word about chemistry. Can you find the shells? And can you see which steps the simple picture explains, and where it fails?

::: lab lab:idp-ionization (Shells and breaks) {kind=data data=nist-ionization}
*Goal.* Find the ends of the shells and the breaks inside a row. Measure how much of the nucleus the last electron sees. Then test the explanation of the second break in four rows.

*Where the numbers come from.* NIST collects the ionization energies of all elements from many laboratories [@kramida2026]. @tbl:idp-ionization has the elements in which an s or a p level is being filled. The columns are rows of the periodic table. The line "before p" gives the last element before the p level begins.

| Place | Row 2 | Row 3 | Row 4 | Row 5 |
| --- | --- | --- | --- | --- |
| first, $\mathrm{s}^1$ | Li 5.392 | Na 5.139 | K 4.341 | Rb 4.177 |
| second, $\mathrm{s}^2$ | Be 9.323 | Mg 7.646 | Ca 6.113 | Sr 5.695 |
| before p | Be 9.323 | Mg 7.646 | Zn 9.394 | Cd 8.994 |
| $\mathrm{p}^1$ | B 8.298 | Al 5.986 | Ga 5.999 | In 5.786 |
| $\mathrm{p}^2$ | C 11.260 | Si 8.152 | Ge 7.899 | Sn 7.344 |
| $\mathrm{p}^3$ | N 14.534 | P 10.487 | As 9.789 | Sb 8.608 |
| $\mathrm{p}^4$ | O 13.618 | S 10.360 | Se 9.752 | Te 9.010 |
| $\mathrm{p}^5$ | F 17.423 | Cl 12.968 | Br 11.814 | I 10.451 |
| $\mathrm{p}^6$ | Ne 21.565 | Ar 15.760 | Kr 14.000 | Xe 12.130 |

: Ionization energies in electronvolts. Caesium, the first element of row 6, has 3.894. {#tbl:idp-ionization}

*Steps of the work.* You need a calculator and a sheet of squared paper.

1. *The ends.* Divide the energy of each noble gas by that of the next element. For neon this is $21.565/5.139$. Which other step down in the table is the largest, and what is its factor?
2. *The alkali metals.* Calculate $Z_\mathrm{eff} = n\sqrt{E/\qty{13.606}{eV}}$ for lithium, sodium, potassium, rubidium and caesium, with $n = 2$ to 6. Then divide $n$ by $Z_\mathrm{eff}$.
3. *The first break.* Compare "before p" with $\mathrm{p}^1$. How large is the step down in each row?
4. *The second break.* Compare $\mathrm{p}^3$ with $\mathrm{p}^4$ in each row. In which rows does the energy fall?
5. *A better question.* The energy should climb with each proton. So ask how far $\mathrm{p}^4$ lies below the place where it should be. Plot $\mathrm{p}^1$, $\mathrm{p}^2$ and $\mathrm{p}^3$ of one row against the number of p electrons. Draw a straight line from the first to the third point, and extend it to the fourth place. Read the gap between the line and $\mathrm{p}^4$.
6. Do this for all four rows. How does the gap change from row to row? Give a reason.
7. The second half of the p level has three points as well. Is it a straight line too?
:::

Try it before you read on. It takes about an hour, and most of it is reading and drawing.

## What you should see

*The ends.* The factors are 4.2 for neon, 3.6 for argon, 3.4 for krypton and 3.1 for xenon. The next largest step down is the first break, from zinc to gallium and from cadmium to indium, with a factor of 1.6. So the ends of the shells stand out without any chemistry.

*The alkali metals.* The charge seen grows slowly while $Z$ grows from 3 to 55:

| | Li | Na | K | Rb | Cs |
| --- | --- | --- | --- | --- | --- |
| $Z$ | 3 | 11 | 19 | 37 | 55 |
| $n$ | 2 | 3 | 4 | 5 | 6 |
| $Z_\mathrm{eff}$ | 1.26 | 1.84 | 2.26 | 2.77 | 3.21 |
| $n/Z_\mathrm{eff}$ | 1.59 | 1.63 | 1.77 | 1.80 | 1.87 |

: The last electron of the alkali metals. {#tbl:idp-alkali}

The last line is the interesting one. It hardly changes. The number $n$ counts how many shells we have built, but the last electron does not care about our counting. In all five atoms it lives like an electron of hydrogen with an $n$ of a little less than 2.

*The first break.* The energy falls by 1.0, 1.7, 3.4 and $\qty{3.2}{eV}$. It does so in every row, as screening says. In the rows 4 and 5 the step is larger, because ten d elements lie between. Ten protons were added there, and the ten d electrons cover them badly for an s electron and well for a p electron.

*The second break.* From $\mathrm{p}^3$ to $\mathrm{p}^4$ the energy falls by 0.92, 0.13 and $\qty{0.04}{eV}$ in the rows 2, 3 and 4. In row 5 it *rises* by $\qty{0.40}{eV}$. If you stopped here, you would say that the explanation fails for tellurium.

*The better question.* Now take the gap under the straight line, @fig:idp-lab-gaps. In row 2 the line leads to $\qty{17.65}{eV}$, and oxygen has 13.62. The gap is $\qty{4.0}{eV}$. In the other rows it is 2.4, 1.9 and $\qty{1.0}{eV}$. So the break is there in all four rows. In row 5 the climb is strong enough to hide it.

::: figure fig:idp-lab-gaps {fig=q2-10-lab-gaps width=1}
The ionization energies in the four rows while a p level is being filled. The dashed lines are drawn through the first and the third point. The red lines are the gaps at the fourth element.
:::

Why does the gap get smaller? It is the extra repulsion of two electrons that share one function. In a large cloud two electrons are farther apart on average, and so the repulsion is smaller. The p clouds grow from row to row, and the gap shrinks. The second half of the p level is a nearly straight line again, moved down by the gap.

## Where the picture ends

Go one row further, and something new comes in. In row 6 thallium, lead and bismuth have 6.108, 7.417 and $\qty{7.286}{eV}$. The energy falls already at the *third* p electron, and nothing in this chapter explains it. In atoms with such a strong nucleus the electrons are fast, and each spin is tied to the motion of its electron. Then the p level itself falls apart into two levels, one with two places and one with four. Bismuth has to begin the second one. Chapter 11 shows where this splitting comes from.

::: check chk:idp-lab
1. A friend finds the gap of row 2 by another way. The friend draws the line through nitrogen and carbon only, and gets $\qty{4.2}{eV}$. Is this a contradiction?
2. Why can you not use the ionization energies of the d elements to find the ends of the shells?
3. How would the table look if the electrons had no spin? Which of the two breaks would be left?
:::
