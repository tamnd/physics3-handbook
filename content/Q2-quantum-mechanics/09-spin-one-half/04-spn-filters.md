---
title: Rows of filters
---

Block one beam behind a magnet, and you have a filter. It lets through all atoms with one answer and stops the others. With the formula of the last section you can now calculate every row of filters. Then we do something that is harder to do in a laboratory. We take the block away and bring the two beams together again.

## A filter is a projection

A filter for the direction $\mathbf{n}$ keeps the part of the state along $\lvert{+\mathbf{n}}\rangle$. In Chapter 5 this was the projection $\lvert{+\mathbf{n}}\rangle\langle{+\mathbf{n}}\rvert$ (@eq:brk-projection). For a spin it has a short form. $\hat{\sigma}_{\mathbf{n}}$ gives $+1$ for the beam that you want and $-1$ for the other one. Add 1 and take half, and you get 1 and 0:
$$ \hat{P}_{\mathbf{n}} = \tfrac12\bigl(1 + \hat{\sigma}_{\mathbf{n}}\bigr) . $$ {#eq:spn-projection}

Behind the filter every atom has the state $\lvert{+\mathbf{n}}\rangle$, whatever it was before. So the next filter only cares about the angle between the two. For a row of filters you multiply the shares of all steps. Each step has the share $\cos^2\frac{\vartheta}{2}$, where $\vartheta$ is the angle from one filter to the next. @fig:spn-rows shows four rows. The atoms behind the first filter count as 100 percent.

::: figure fig:spn-rows {fig=q2-09-rows width=1 interactive=spn-filters}
Four rows of filters. The arrow in each box shows the direction that passes, and the bars show how many of the atoms behind the first filter are left. In the moving figure you turn up to four filters and send single atoms through them.
:::

::: example ex:spn-row (One more filter, more atoms)
A first filter passes atoms along $z$. A last filter is tilted by $90°$. (a) Which share of these atoms passes the last filter? (b) Now a filter at $45°$ stands in between. Which share passes both?

*(a)* $\cos^2 45° = 0.50$.

*(b)* There are two steps of $45°$. Each one has the share $\cos^2 22.5° = 0.854$. Together this is $0.854^2 = 0.729$.

*Read it.* The filter in between stops atoms, and still more of them arrive. It does so because it gives them a new state, which lies closer to the last filter.
:::

Take this further. The last filter stands at $180°$, so without help nothing arrives. Put $N - 1$ filters in between, in equal steps. Each step is $180°/N$, and half of it is $90°/N$. So the share is
$$ P = \Bigl(\cos^2\frac{90°}{N}\Bigr)^N . $$ {#eq:spn-many}
With one filter in between it is $\frac14$. With 5 it is 0.66, and with 17 it is 0.87. With 179 filters, one for each degree, 98.6 percent of the atoms arrive, and their spin has turned upside down, @fig:spn-many. No force has turned them. They only had to answer many easy questions.

::: figure fig:spn-many {fig=q2-09-many width=0.8}
The share of atoms that come from $+z$ to $-z$ through a row of equal steps, against the number of steps. With one step it is zero.
:::

## Two beams come together again

Atoms with $\lvert{+z}\rangle$ enter a magnet along $x$, and it splits them into two beams. Now a second magnet, the other way round, bends the two beams back until they are one again. Then comes a last magnet along $z$. We compare three experiments, @fig:spn-joined. In the first one the beam $-x$ is blocked. In the second one both beams are open. In the third one both are open, and a detector beside one beam notes each atom without stopping it.

::: figure fig:spn-joined {fig=q2-09-joined width=1}
Atoms with $\lvert{+z}\rangle$ between two magnets along $x$, and a last magnet along $z$. (a) One beam is blocked. (b) Both beams are open, and nobody can know which one the atom has taken. (c) Both beams are open, and a detector notes the way. The bars show how many of 100 atoms leave the last magnet along $+z$ and along $-z$.
:::

*One beam blocked.* Half of the atoms get through, and they have the state $\lvert{+x}\rangle$. The last magnet sends half of them up and half of them down. So of 100 atoms 25 end in $+z$ and 25 in $-z$.

*Both beams open.* You may expect that the second beam does the same. Then the last magnet would get 50 atoms in each beam. But the rules of Chapter 5 say something else. If nothing marks the way, add the amplitudes.

::: derivation der:spn-joined (Two ways to $-z$)
*Through $+x$.* The amplitude from $\lvert{+z}\rangle$ to $\lvert{+x}\rangle$ is $1/\sqrt2$, and the one from $\lvert{+x}\rangle$ to $\lvert{-z}\rangle$ is $1/\sqrt2$. The product is $\frac12$.

*Through $-x$.* From $\lvert{+z}\rangle$ to $\lvert{-x}\rangle$ it is again $1/\sqrt2$. From $\lvert{-x}\rangle$ to $\lvert{-z}\rangle$ it is $-1/\sqrt2$, by @eq:spn-x. The product is $-\frac12$.

*Sum.* For $-z$ the sum is $\frac12 - \frac12 = 0$. For $+z$ both products are $+\frac12$, and the sum is 1.
:::

So all 100 atoms end in $+z$, and none in $-z$. In the language of operators this is one line. The two beams together are $\hat{P}_{+x} + \hat{P}_{-x} = 1$, and 1 changes nothing. The magnets have not measured anything. They have split the wave and joined it, and the old state is back.

*A detector beside the beam.* Now there is a trace of the way. The atom is in one beam or in the other one, so you add the probabilities: $\frac14 + \frac14 = \frac12$ for each end. You get 50 and 50, and it does not matter whether anybody reads the detector.

| Experiment | $+z$ | $-z$ | Rule |
| --- | --- | --- | --- |
| beam $-x$ blocked | 25 | 25 | one way only |
| both beams open, no trace | 100 | 0 | add the amplitudes |
| both beams open, with a trace | 50 | 50 | add the probabilities |

: What the last magnet shows for 100 atoms with $\lvert{+z}\rangle$. {#tbl:spn-joined}

Look at the first two lines. When you open the second beam, more atoms can pass, and yet the 25 atoms in $-z$ disappear. It is the double slit with two beams in the place of two slits (@sec:wfn-two-slits). And it answers a question that Q1 has left open. Is it the magnet that destroys the old answer along $z$? No. The magnet only sorts. The old answer is lost when something keeps a trace of the way.

So be careful with the sentence "the magnet along $x$ measures $S_x$". The magnet prepares a measurement. It is done when a block, a plate or a detector has taken note of the beam.

To join two beams of atoms sounds easy, and it is not. For the old state to return, the two ways must be equal to a small part of a wavelength. The two parts must also arrive with the same speed. A small fault in a magnet is enough to spoil it. A complete experiment of this kind, with atoms and uneven magnetic fields, was reported only in 2021. A group in Israel split a cloud of cold rubidium atoms and joined it again [@margalit2021]. For neutrons a crystal splits and joins the beams, and there it has been possible since 1974 [@rauch1974].

::: check chk:spn-filters
1. A row of filters stands at $0°$, $60°$ and $120°$. Which share of the atoms behind the first filter passes the other two?
2. Atoms with $\lvert{+x}\rangle$ enter a pair of magnets along $x$ that splits and joins the beams. One beam is blocked. What can come out?
3. In experiment (b) someone puts a detector beside one beam and never looks at it. What does the last magnet show?
:::
