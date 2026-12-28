---
title: A ladder with two ends
---

For the oscillator we found all levels without solving an equation (@sec:qho-ladder). An operator led from each state to the next one, by a step that was always the same. The ladder had a lowest rung, and from it we read the energies. The angular momentum has such a ladder too. This one ends at the bottom and also at the top, because one component of an arrow can never be longer than the whole arrow. With two ends we learn more than with one.

## A step up and a step down

Take the common states of $\hat{L}^2$ and $\hat{L}_z$. Write their values as pure numbers times $\hbar^2$ and $\hbar$:
$$ \hat{L}^2\,\lvert\lambda, m\rangle = \lambda\hbar^2\,\lvert\lambda, m\rangle , \qquad \hat{L}_z\,\lvert\lambda, m\rangle = m\hbar\,\lvert\lambda, m\rangle . $$ {#eq:agm-names}
We do not know which numbers $\lambda$ and $m$ are possible. That is the question.

In the last section the function $x$ was made of $x + iy$ and $x - iy$, and these two were sharp. Do the same with the operators:
$$ \hat{L}_+ = \hat{L}_x + i\hat{L}_y , \qquad \hat{L}_- = \hat{L}_x - i\hat{L}_y . $$ {#eq:agm-ladder}
They are not Hermitian, so they are not quantities that you can measure. They are tools. Their commutator with $\hat{L}_z$ comes straight from @eq:agm-algebra:
$$ [\hat{L}_z, \hat{L}_\pm] = i\hbar\,\hat{L}_y \pm i\,(-i\hbar\,\hat{L}_x) = \pm\hbar\,\hat{L}_\pm . $$ {#eq:agm-ladder-commutator}

::: derivation der:agm-step (What $\hat{L}_+$ does to a state)
Let $\hat{L}_z$ act on $\hat{L}_+\lvert\lambda, m\rangle$. By @eq:agm-ladder-commutator you may exchange the two operators if you add $\hbar\hat{L}_+$:
$$ \hat{L}_z\,\hat{L}_+\,\lvert\lambda, m\rangle = \bigl(\hat{L}_+\hat{L}_z + \hbar\hat{L}_+\bigr)\,\lvert\lambda, m\rangle = (m + 1)\hbar\;\hat{L}_+\,\lvert\lambda, m\rangle . $$
So the new state has a sharp $L_z$ again, and its value is larger by $\hbar$. $\hat{L}^2$ commutes with both parts of $\hat{L}_+$, so $\lambda$ stays the same. With $\hat{L}_-$ the sign changes, and the step goes down.
:::

The length of the arrow stays, and its component along $z$ changes in steps of $\hbar$.

## The two ends

Can you climb for ever? No. In every state the mean values of $L_x^2$ and $L_y^2$ are not negative, because they are means of squares. In the state $\lvert\lambda, m\rangle$ their sum is $\lambda\hbar^2 - m^2\hbar^2$. So
$$ m^2 \le \lambda . $$ {#eq:agm-bound}
The ladder must stop above and below. As for the oscillator, it can stop in one way only: on the last rung the next step gives zero.

::: derivation der:agm-values (Both ends at once)
We need the product of the two steps. Multiply out, and keep the order:
$$ \hat{L}_-\hat{L}_+ = \hat{L}_x^2 + \hat{L}_y^2 + i\,(\hat{L}_x\hat{L}_y - \hat{L}_y\hat{L}_x) = \hat{L}^2 - \hat{L}_z^2 - \hbar\,\hat{L}_z . $$ {#eq:agm-down-up}

*The top.* Call the largest number $l$. There $\hat{L}_+$ gives zero, so $\hat{L}_-\hat{L}_+$ gives zero too:
$$ 0 = \lambda - l^2 - l , \qquad \text{so} \qquad \lambda = l\,(l + 1) . $$ {#eq:agm-top-rung}

*The bottom.* Call the smallest number $l'$. In the other order the last sign changes, $\hat{L}_+\hat{L}_- = \hat{L}^2 - \hat{L}_z^2 + \hbar\,\hat{L}_z$. There $\hat{L}_-$ gives zero, so $\lambda = l'(l' - 1)$.

*Together.* Both expressions are the same $\lambda$, and $l(l + 1) = l'(l' - 1)$ has two solutions. One is $l' = l + 1$. It lies above the top, so it is out. The other one is $l' = -l$.

*The steps.* From $-l$ you reach $l$ in steps of 1. So the distance $2l$ is a whole number, 0 or larger.
:::

::: theorem thm:agm-values (The values of an angular momentum) {lean="none: the proof by a ladder in a space with a finite basis is planned as a box of this handbook"}
If three operators satisfy @eq:agm-algebra, the common states of $\hat{L}^2$ and $\hat{L}_z$ have the values
$$ L^2 = l\,(l + 1)\,\hbar^2 , \qquad L_z = m_l\,\hbar , \qquad m_l = -l,\, -l + 1,\, \dots,\, l , $$ {#eq:agm-values}
where $l$ is one of the numbers $0, \frac12, 1, \frac32, 2, \dots$ To each $l$ belong $2l + 1$ values of $m_l$.
:::

The number $l$ is the **orbital quantum number**. It fixes the length of the arrow. The other one is the magnetic quantum number $m_l$ of @eq:stg-lz, and it fixes the component along $z$. The state now has the name $\lvert l, m_l\rangle$.

::: figure fig:agm-ladder {fig=q2-07-ladder width=1}
The ladders of the angular momentum. Each column belongs to one $l$, and each rung is a possible value of $L_z$. The dashed curves are $\pm\sqrt{l(l+1)}$, the length of the arrow. The rungs always stay inside. The columns with half numbers are drawn in grey.
:::

This is all, @fig:agm-ladder. Three commutators have produced the whole list, with no wave function and no equation for one. The list even has columns that we did not ask for, those with half numbers. For a particle that moves in space they do not occur, and Section 4 shows why. But nature uses them. The spin of the electron is the column with $l = \frac12$.

## Why $l(l+1)$ and not $l^2$

Look at the top rung. The component along $z$ is $l\hbar$, and the square of the length is $l^2\hbar^2 + l\hbar^2$. The length is larger than the component. So even in this state the arrow does not point along $z$. Something is left for the other two components:
$$ \langle L_x^2\rangle + \langle L_y^2\rangle = l\,\hbar^2 . $$

Must this be so? Suppose the arrow points exactly along $z$. Then $L_x$ and $L_y$ would both be zero for sure, and $L_z$ would be sharp as well. We saw that all three are sharp only if there is no angular momentum at all. So a part must be left over. The uncertainty relation even tells us how much. Turning the state about $z$ changes nothing, so $L_x$ and $L_y$ share the rest equally:
$$ \Delta L_x = \Delta L_y = \hbar\,\sqrt{l/2} , \qquad \Delta L_x\,\Delta L_y = \tfrac12\,l\,\hbar^2 . $$ {#eq:agm-top-spreads}
The limit of @eq:agm-spreads is $\frac{\hbar}{2} \cdot l\hbar$, which is the same. The top rung is as sharp as the relation allows. The extra $l$ in $l(l+1)$ is the smallest price.

::: figure fig:agm-tilt {fig=q2-07-tilt width=1 interactive=agm-cone}
The arrow in the state with the largest $L_z$, for three values of $l$, all drawn with the same length. The angle with the axis is $45°$ for $l = 1$, $35.3°$ for $l = 2$ and $17.5°$ for $l = 10$. The dashed ellipse says that the other two components have no value. The arrow does not run around it. In the moving figure, choose $l$ and $m_l$, and measure the component along $x$ many times.
:::

You can express this as an angle. The cosine of the angle between the arrow and the axis is $m_l/\sqrt{l(l+1)}$, and at the top it is $\sqrt{l/(l+1)}$. For $l = 1$ the angle is $45°$, @fig:agm-tilt. It shrinks when $l$ grows, about as $1/\sqrt{l}$. A wheel with $\qty{1}{J.s}$ has $l \approx 10^{34}$. Its arrow can point along the axis up to an angle of $10^{-17}$ in radians. At the distance of the sun this is less than two thousandths of a millimetre. No wonder that nobody has noticed it on wheels.

Now back to the telescope. The energy of a turning molecule with the moment of inertia $I$ is $L^2/2I$. The ladder gives
$$ E_l = \frac{\hbar^2}{2I}\,l\,(l + 1) , $$ {#eq:agm-turning}
and these are the numbers 0, 2, 6, 12, 20 of @fig:agm-two-ladders. The molecule with $l = 2$ has three times the energy of the one with $l = 1$. The lines have the ratios 1 to 2 to 3 to 4. You see the uncertainty relation in the sky.

## The sideways components

The state $\lvert l, l\rangle$ has a sharp $L_z$. What happens if someone measures $L_x$? We need the size of the steps.

::: derivation der:agm-roots (The factors of the steps)
$\hat{L}_+\lvert l, m_l\rangle$ is a number times $\lvert l, m_l + 1\rangle$. The square of this number is the length squared of the new ket. When $\hat{L}_+$ moves over to the other side of the bracket, it becomes $\hat{L}_-$. So by @eq:agm-down-up
$$ \langle l, m_l\rvert\,\hat{L}_-\hat{L}_+\,\lvert l, m_l\rangle = \hbar^2\,\bigl(l(l + 1) - m_l^2 - m_l\bigr) . $$
:::

The root of this, and the same for the way down, gives
$$ \hat{L}_\pm\,\lvert l, m_l\rangle = \hbar\,\sqrt{l(l + 1) - m_l(m_l \pm 1)}\;\lvert l, m_l \pm 1\rangle . $$ {#eq:agm-roots}
At the top the root is zero, as it must be.

::: example ex:agm-l-one (Three states with $l = 1$)
Find the table of $\hat{L}_x$ for $l = 1$, and the chances for $L_x$ in the state $\lvert 1, 1\rangle$.

*Steps.* For $l = 1$ all roots are $\sqrt2$. $\hat{L}_+$ leads from $-1$ to $0$ and from $0$ to $1$, and $\hat{L}_-$ leads back.

*Table.* From @eq:agm-ladder $\hat{L}_x = \frac12(\hat{L}_+ + \hat{L}_-)$. With the states in the order $m_l = 1, 0, -1$
$$ \hat{L}_x = \frac{\hbar}{\sqrt2}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$ {#eq:agm-lx-table}

*Values.* You know this table. Up to a factor it is the energy of three wells in a row (@ex:cmt-three-wells). The list $(1, \sqrt2, 1)/2$ belongs to $L_x = +\hbar$, the list $(1, 0, -1)/\sqrt2$ to 0, and $(1, -\sqrt2, 1)/2$ to $-\hbar$. So $L_x$ has the same three values as $L_z$. It must be so, because space has no special axis.

*Chances.* The state $\lvert 1, 1\rangle$ is the list $(1, 0, 0)$. Its brackets with the three states are $\frac12$, $\frac{1}{\sqrt2}$ and $\frac12$. The squares are $\frac14$, $\frac12$ and $\frac14$.

*Check.* The mean of $L_x$ is zero. The mean of $L_x^2$ is $(\frac14 + \frac14)\hbar^2 = \frac12\hbar^2$, as in @eq:agm-top-spreads.
:::

@fig:agm-sideways shows the same for larger $l$. All the values from $-l\hbar$ to $l\hbar$ are possible, but the large ones become rare. The bars make a hill of the width $\hbar\sqrt{l/2}$. In units of the whole length $l\hbar$ this hill gets narrower and narrower. For a wheel nothing is left of it, and $L_x$ is zero as in mechanics.

::: figure fig:agm-sideways {fig=q2-07-sideways width=1}
A measurement of $L_x$ in the state with the largest $L_z$. Each bar is the chance for one value. (a) $l = 1$. (b) $l = 4$. (c) $l = 20$. Across, the values are divided by the largest one, $l\hbar$.
:::

::: check chk:agm-ladder
1. An angular momentum has $l = 3$. Write down all values of $L_z$, and the length of the arrow in units of $\hbar$.
2. In an experiment a component of an angular momentum has exactly four possible values. What is $l$?
3. In the state $\lvert 2, 0\rangle$ the component along $z$ is zero for sure. Is the angular momentum zero? How large is $\langle L_x^2\rangle$?
:::
