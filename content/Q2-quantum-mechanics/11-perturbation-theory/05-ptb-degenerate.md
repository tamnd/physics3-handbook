---
title: States that share a level
---

The formula for the second order divides by the distance of two levels. What if this distance is zero? The states 2s and 2p of hydrogen have the same energy, and many states of a square box come in pairs. Then @eq:ptb-second asks you to divide by nothing. The formula is not only inexact there, it is meaningless. Something in the reasoning must have gone wrong before.

## Two tones of a square drum

Take a square drum. In M2 you saw that its patterns (2, 1) and (1, 2) have the same frequency (@sec:wsp-square). So every mixture of the two is a pattern with this frequency too, @fig:ptb-drum. The drum has no favourite among them.

::: figure fig:ptb-drum {fig=q2-11-drum width=1}
A square drum. (a) and (b) The patterns (2, 1) and (1, 2), with the node lines in red. (c) and (d) Two mixtures of them. All four have the same frequency. The black dot is a grain that sticks to the skin. In (d) the grain sits on the node line, and in (c) it moves as much as it can.
:::

Now stick a small grain to the skin, away from the middle. It has to move with the skin, and its mass makes the drum slower. How much slower depends on how much the skin moves at this place. For a pattern $u(x, y)$ the change of the frequency is
$$ \frac{\Delta f}{f} = -\frac12\,\frac{m}{M}\,u^2 , $$ {#eq:ptb-grain}
where $m$ is the mass of the grain, $M$ is the mass of the skin and $u$ is taken at the grain. The pattern is measured in such units that the mean of $u^2$ over the skin is 1.

Which $u$ must you put in? The pattern (2, 1) gives one answer and the pattern (1, 2) another one. The mixtures give all values in between and more. But the drum with the grain has two sharp tones, and they cannot depend on how you like to write the patterns.

Ask the drum itself. One mixture has its node line exactly at the grain. For this pattern the grain is not there at all, and the tone stays as it was. The other pattern is the one that moves most at the grain. It gets the whole effect. These two patterns swing with the grain in place, and any other mixture falls apart into them. So even a tiny grain decides at once which two patterns are right.

::: example ex:ptb-grain (A sticker on a drum)
A square drum with sides of $\qty{40}{cm}$ has a skin of $\qty{56}{g}$. Its patterns (2, 1) and (1, 2) sound at $\qty{211}{Hz}$. A sticker of $\qty{0.50}{g}$ sits at $x = 0.2\,L$ and $y = 0.4\,L$. What do you hear?

*At the grain.* The patterns are $u_{21} = 2\sin2\pi x\,\sin\pi y$ and $u_{12} = 2\sin\pi x\,\sin2\pi y$, with $x$ and $y$ in units of $L$. At the sticker $u_{21} = 1.81$ and $u_{12} = 0.69$.

*The right patterns.* The mixture $1.81\,u_{12} - 0.69\,u_{21}$ is zero at the sticker. It keeps its $\qty{211}{Hz}$. The mixture $1.81\,u_{21} + 0.69\,u_{12}$, divided by its norm, has the value $\sqrt{1.81^2 + 0.69^2} = 1.94$ at the sticker.

*The shift.* $\Delta f = -\frac12 \times \frac{0.50}{56} \times 3.75 \times \qty{211}{Hz} = -\qty{3.5}{Hz}$. You hear two tones at once, and they beat three or four times per second.

*The wrong way.* With $u_{21}$ and $u_{12}$ as they stand you would get $-3.1$ and $-\qty{0.5}{Hz}$. Both are wrong, though their sum is right.
:::

## The small table

In quantum mechanics it is the same. Let $g$ states $\lvert1\rangle$, $\lvert2\rangle$ and so on share the level $E^{(0)}$. Any mixture of them is a state with this energy too. When the small term is turned down to zero, the true state does not have to become $\lvert1\rangle$. It becomes *some* mixture, and we do not know which one. This was the hidden mistake. The series @eq:ptb-state-series must start from the right state.

::: derivation der:ptb-table (How to find the right states)
Start from an unknown mixture $c_1\lvert1\rangle + c_2\lvert2\rangle$. @eq:ptb-order-one becomes
$$ \hat{H}_0\,\lvert\chi\rangle + \hat{H}'\,\bigl(c_1\lvert1\rangle + c_2\lvert2\rangle\bigr) = E^{(0)}\,\lvert\chi\rangle + E^{(1)}\,\bigl(c_1\lvert1\rangle + c_2\lvert2\rangle\bigr) , $$
where $\lvert\chi\rangle$ is the unknown change of the state. Multiply with $\langle1\rvert$. The terms with $\lvert\chi\rangle$ cancel, because $\lvert1\rangle$ has the energy $E^{(0)}$. The same works with $\langle2\rvert$. With the short form $H'_{jk} = \langle j\rvert\hat{H}'\lvert k\rangle$ the two lines are
$$ H'_{11}\,c_1 + H'_{12}\,c_2 = E^{(1)}c_1 , \qquad H'_{21}\,c_1 + H'_{22}\,c_2 = E^{(1)}c_2 . $$
This is the eigenvalue problem of a table with two rows (@eq:brk-det).
:::

So here is the rule. Write the table of the small term for the states that share the level, and only for them. Its eigenvalues are the shifts of first order. Its eigenvectors are the right states:
$$ \begin{pmatrix} H'_{11} & H'_{12} \\ H'_{21} & H'_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E^{(1)}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} . $$ {#eq:ptb-table}
For $g$ states the table has $g$ rows, and there are $g$ shifts.

::: figure fig:ptb-block {fig=q2-11-block width=1}
The full table of $\hat{H}_0 + \hat{H}'$ for four states. The two in the middle share a level, and in their red block only the small term is written. (a) For any two states of this level the block must be solved exactly. (b) In the right states the block has numbers on the diagonal only. The grey entries outside the block connect different levels. They are divided by a distance and matter in second order.
:::

What about the connections to all other levels? They have a denominator that is not zero, and they come in with the second order as before, @fig:ptb-block.

The method has a side that you will like. The table is small, often with two or four rows, and you solve it exactly. The change of the states inside the level is not small at all. For the drum in the example it was a turn by $21°$ from the patterns (2, 1) and (1, 2), however small the grain is.

## Let a symmetry do the work

Often you can see the right states without any table. If $H'_{12} = 0$, the states $\lvert1\rangle$ and $\lvert2\rangle$ are already the right ones, and the first order is again the simple mean value. When does this happen?

Look for a quantity $\hat{A}$ that commutes with $\hat{H}_0$ and with $\hat{H}'$, and choose states with sharp and different values $a_1$ and $a_2$ of it. Then
$$ 0 = \langle1\rvert\,\bigl(\hat{A}\hat{H}' - \hat{H}'\hat{A}\bigr)\,\lvert2\rangle = (a_1 - a_2)\,H'_{12} . $$ {#eq:ptb-symmetry}
Since $a_1 \ne a_2$, the entry $H'_{12}$ must be zero. So label the states of a shared level by something that the small term respects. Then the table is ready before you have calculated a single integral.

If the grain sits on the diagonal of the drum, the mirror along the diagonal is such a quantity. The right patterns are the sum and the difference of (2, 1) and (1, 2). The sum moves at the grain, and the difference has a node line on the diagonal. For hydrogen in a field along $z$ the quantity is $\hat{L}_z$. For the magnetism of the spin it will be the total angular momentum. You will use both in the next two sections.

::: check chk:ptb-degenerate
1. Two states share a level. The small term has $H'_{11} = H'_{22} = 0$ and $H'_{12} = \qty{3}{meV}$. Find the shifts and the right states.
2. The grain sits exactly in the middle of the drum. What happens to the two tones?
3. A small term has the same value on the diagonal for all states of a shared level, and zeros elsewhere. Does it split the level?
:::
